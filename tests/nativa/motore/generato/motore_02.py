"""Automazioni e script del package, tradotti in Python (parte 2 di 11).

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
    k0078, k0079, k0080, k0081, k0082, k0083, k0084, k0085, k0086, k0087,
    k0088, k0089, k0090, k0092, k0094, k0095, k0100, k0101, k0102, k0103,
    k0104, k0106, k0107, k0108, k0109, k0110, k0111, k0112, k0113, k0114,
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
    k0257, k0260, k0263, k0271, k0274, k0276, k0278, k0280, k0282, k0284,
    k0292, k0294, k0297, k0298, k0299, k0300, k0301, k0302, k0307, k0308,
    k0309, k0312, k0314, k0315, k0317, k0319, k0325, k0326, k0328, k0329,
    k0330, k0334, k0338, k0340, k0341, k0342, k0345, k0346, k0350, k0376,
    k0377, k0378, k0380, k0381, k0382, k0383, k0384, k0385, k0386, k0387,
    k0388, k0389, k0390, k0391, k0392, k0398, k0399, k0404, k0406, k0407,
    k0409, k0415, k0419, k0420, k0424, k0425, k0426, k0427, k0429, k0430,
    k0431, k0432, k0434, k0435, k0436, k0437, k0439, k0440, k0441, k0442,
    k0444, k0445, k0446, k0447, k0449, k0450, k0451, k0452, k0454, k0455,
    k0456, k0457, k0458, k0459, k0460, k0461, k0462, k0506, k0525, k0565,
    k0574, k0576, k0578, k0580, k0582, k0584, k0587, k0632, k0653, k0656,
    k0659, k0660, k0663, k0666, k0667, k0668, k0669, k0670, k0671, k0672,
    k0673, k0674, k0675, k0676, k0677, k0678, k0679, k0680, k0681, k0682,
    k0683, k0684, k0685, k0686, k0687, k0688, k0689, k0690, k0691, k0692,
    k0693, k0694, k0695, k0696, k0697, k0698, k0701, k0702, k0703, k0704,
    k0705, k0706, k0707, k0708, k0709, k0736, k0738, k0739, k0765, k0766,
    k0775, k0781, k0782, k0783, k0784, k0785, k0786, k0788, k0836,
)
from .motore_03 import (
    s0303, s0304, s0305, s0306, s0307, s0315, s0323, s0331, s0342, s0350,
    s0352, s0360, s0368, s0376, s0384, s0413, s0421, s0429, s0437, s0438,
    s0446, s0451, s0459, s0464, s0471, s0478, s0485, s0492, s0502, s0512,
    s0522, s0532, s0540, s0547, s0554, s0557, s0566, s0567, s0571, s0610,
    s0611, s0612,
)
from .motore_04 import (
    s0615, s0625, s0626, s0636, s0637, s0647, s0648, s0658, s0659, s0669,
    s0670, s0680, s0681, s0708, s0709, s0714, s0719, s0732, s0737, s0738,
    s0745, s0746, s0753, s0754, s0761, s0762, s0769, s0770, s0777, s0778,
    s0785, s0786, s0793, s0794, s0801, s0802, s0809, s0810, s0817, s0818,
    s0825, s0826, s0833, s0834, s0841, s0842, s0849, s0850, s0851, s0852,
    s0853, s0854, s0933,
)
from .motore_05 import (
    s1009, s1112, s1123, s1125, s1127, s1129, s1131, s1133, s1152,
)
from .motore_06 import (
    s1238, s1307, s1310, s1315, s1320, s1331, s1342, s1343, s1344, s1345,
    s1346, s1347, s1348, s1349, s1350, s1351, s1353, s1354, s1355, s1356,
    s1357, s1358, s1359, s1360, s1361, s1362, s1363, s1364, s1365, s1366,
    s1367, s1368, s1369, s1370, s1371, s1372, s1373, s1374, s1375, s1376,
    s1430, s1434,
)
from .motore_07 import (
    s1478, s1487, s1496, s1502, s1508, s1514, s1520, s1526, s1532, s1579,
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
    r.verifica()
    if r.prova((k0058, )):
        await r.sotto(s0062)
    elif r.prova((k0059, )):
        await r.sotto(s0063)
    elif r.prova((k0060, )):
        await r.sotto(s0064)
    elif r.prova((k0061, )):
        await r.sotto(s0065)
    r.variabili({'memoria_dell_ultima_scelta': Modello(M.m0374), 'memorie_da_spegnere': Modello(M.m0375)}, alias="Lim. Δ Punto di Rugiada in corso (o nell'attesa della sua fine, senza Inquinanti in corso) o Δ Temp. in corso: la memoria dell'allerta per l'ultima scelta, se la lettura della velocità dell'allerta (Velocità 0 del Lim. Δ PdR, Velocità 1 del Δ Temp.) è presa per l'arrivo di un tasto della finestra Telecomando di quella velocità mandato prima dell'ultima scelta, con la VMC letta prima alla velocità dell'ultima scelta, un'altra velocità scelta dopo l'ultima memoria dell'allerta e non ancora memorizzata (con la Velocità 0 del Δ Temp. anche le spie della ripresa in Free Cool./Heat., come per il Lim. Δ PdR)")
    r.verifica()
    if r.prova((k0062, )):
        await r.sotto(s0066)
    r.verifica()
    if r.prova((k0063, )):
        await r.sotto(s0067)
    r.verifica()
    if r.prova((k0064, )):
        await r.sotto(s0068)


async def s0060(r):
    # automazione VMC Master - Registro Comandi e Scelte > 0 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0359)}, {'entity_id': [c.N('input_text.vmc_master_ultime_letture_velocita')]})
    await r.servizio('input_text.set_value', {'value': Modello(M.m0360)}, {'entity_id': [c.N('input_text.vmc_master_comandi_in_viaggio')]})


async def s0061(r):
    # automazione VMC Master - Registro Comandi e Scelte > 1 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0362)}, {'entity_id': [c.N('input_text.vmc_master_scelta_di_prima')]})


async def s0062(r):
    # automazione VMC Master - Registro Comandi e Scelte > 2 choose 0
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0364)}, {'entity_id': [c.N('input_text.vmc_master_scelta_di_prima')]})
    await r.servizio('input_text.set_value', {'value': Modello(M.m0365)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0063(r):
    # automazione VMC Master - Registro Comandi e Scelte > 2 choose 1
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0367)}, {'entity_id': [c.N('input_text.vmc_master_ultimi_comandi_automazione')]})


async def s0064(r):
    # automazione VMC Master - Registro Comandi e Scelte > 2 choose 2
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0369)}, {'entity_id': [c.N('input_text.vmc_master_scelta_di_prima')]})
    await r.servizio('input_text.set_value', {'value': Modello(M.m0370)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0065(r):
    # automazione VMC Master - Registro Comandi e Scelte > 2 choose 3
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0372)}, {'entity_id': [c.N('input_text.vmc_master_scelta_di_prima')]})


async def s0066(r):
    # automazione VMC Master - Registro Comandi e Scelte > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0376)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0377)})


async def s0067(r):
    # automazione VMC Master - Registro Comandi e Scelte > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0379)}, {'entity_id': [c.N('input_text.vmc_master_ultime_letture_velocita')]})


async def s0068(r):
    # automazione VMC Master - Registro Comandi e Scelte > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0381)}, {'entity_id': [c.N('input_text.vmc_master_comandi_in_viaggio')]})


async def s0069(r):
    # automazione VMC Master - Rimando della Scelta
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0070, (k0069, ))
    r.verifica()
    if r.prova((k0070, )):
        await r.sotto(s0075)
    r.variabili({'qc1_zero_all_inizio': Modello(M.m0415)}, alias="Velocità 0 scelta con il tasto della finestra Telecomando nello stesso decimo di secondo in cui inizia il Congelamento (vale come scelta durante l'allerta), con il Rimando partito subito prima dell'inizio: la regola della Velocità 0 scelta durante il Congelamento vista 1 secondo dopo, per il tasto premuto prima (nei 12 secondi prima dell'inizio e mai letto prima dell'inizio: è la velocità in uso, anche la Velocità 0)")
    r.verifica()
    if r.prova((k0071, )):
        await r.sotto(s0076)
    r.variabili({'zero_in_uso_all_avvio': Modello(M.m0419), 'zero_vista_dalla_ripresa_free': Modello(M.m0420), 'in_viaggio': Modello(M.m0421), 'zero_vista': Modello(M.m0422), 'pari_alla_scelta': Modello(M.m0423), 'invio_in_viaggio': Modello(M.m0424), 'invio_tasto_di_prima': Modello(M.m0425)}, alias="Comandi in viaggio al momento della scelta (calcolati di nuovo dopo l'attesa se all'avvio non ce n'erano); la Velocità 0 che è la velocità in uso all'avvio degli Inquinanti o dell'Umidità partiti da Velocità 0 (letta dall'App Air Guard o dal telecomando della VMC allo scadere dell'attesa d'avvio, o tasto della finestra Telecomando premuto prima dell'avvio, con la VMC già a Velocità 0) non è cancellata dal loro comando d'avvio dello stesso decimo di secondo: l'avvio l'ha vista e la VMC resta alla velocità dell'allerta fino alla fine (niente rimando né riavvio) [Foglio Logiche A27 N.B., E7, G7]; lo stesso per la Velocità 0 scelta con la Free Cool./Heat. sospesa e letta allo scadere dell'attesa della ripresa: il comando della ripresa in Free Cool./Heat. dello stesso decimo di secondo l'ha vista e non è in viaggio, la Velocità 0 non si rimanda e la VMC resta in Free Cool./Heat. [Foglio Logiche A29]")
    if not r.passo_condizione(k0072, "Nessun comando dell'automazione con un'altra velocità in viaggio al momento della scelta, né il tasto della finestra Telecomando di prima ancora in viaggio, né un evento deciso allo scadere di un'attesa prima della scelta e non ancora partito (QC5) -> niente da rimandare"):
        return
    if not r.passo_condizione(k0073, "Velocità dell'allerta (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada senza Inquinanti in corso: con gli Inquinanti vale per loro [Foglio Logiche F6, A27], velocità di avvio dell'Umidità partita da Velocità 0) scelta nell'attesa della fine allerta -> niente da rimandare: la scelta non cambia nulla e decide il ripristino di fine allerta, che tiene la velocità scelta durante l'allerta (per l'Umidità anche già memorizzata) [Foglio Logiche A21, D6, E6, F6]; non se il ripristino di fine allerta parte nello stesso decimo di secondo del tasto della finestra Telecomando (memoria del Δ Temp. o del Lim. Δ Punto di Rugiada spenta nello stesso decimo): il tasto vale come premuto subito dopo il ripristino, che lo cancella, e si rimanda (vale l'ultimo tasto premuto, come con il Congelamento, gli Inquinanti e l'Umidità) [Foglio Logiche A27 N.B.]; la velocità scelta con l'App o con il telecomando della VMC e letta nello stesso decimo è quella letta allo scadere dell'attesa, prima del comando di ripristino: è scelta nell'attesa e non cambia nulla (per l'Umidità si guarda la velocità di avvio come era all'istante della scelta, anche se questo passo, 1 secondo dopo, vede l'Umidità già finita; lo stesso per il tasto premuto prima della fine) [Foglio Logiche A21, A27 N.B. «CONTA DAL MOMENTO IN CUI E' SCELTA»]; non con il tasto della finestra Telecomando premuto dopo lo scadere dell'attesa della fine, prima che parta il ripristino (QC5, proposta A): conta dopo il ripristino e si rimanda [Foglio Logiche A27 N.B.]; non con la velocità di avvio dell'Umidità premuta dopo lo scadere di una memoria dell'Umidità di un'altra velocità non ancora decisa: la copia della memoria arriva dopo il tasto e lo cancella, e il tasto si rimanda quando è arrivata [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA: QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»]; non con la velocità di avvio dell'Umidità scelta con un comando dell'automazione con un'altra velocità ancora in viaggio (la copia della memoria o il rimando di una scelta di prima): arriva dopo la scelta e la cancella, e la scelta si rimanda quando è arrivato [Foglio Logiche A27 N.B.], se il rimando parte prima della fine dell'Umidità (l'attesa dell'arrivo, 8 secondi dall'ultimo invio dei comandi in viaggio, e questo passo, che viene dopo la scelta, finiscono almeno 1 secondo prima della fine dell'Umidità, che arriva il suo TIMING dopo il rientro); altrimenti, anche con il ripristino di fine Umidità in viaggio, niente da rimandare: decide il ripristino, che tiene la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO; ANCHE DOPO CHE UN'ALTRA VELOCITA' E' STATA MEMORIZZATA: A FINE UMIDITA' RESTA LA VELOCITA' MEMORIZZATA»]"):
        return
    r.verifica()
    await r.ripeti_finche(s0077, (k0074, ))
    r.variabili({'nuovi_in_viaggio': Modello(M.m0439)}, alias="Comandi in viaggio mandati di nuovo dopo la scelta che alla fine dell'attesa sono una decisione nuova dell'automazione: lo restano anche se poi il loro ciclo di conferma li ripete con la VMC già alla loro velocità")
    r.verifica()
    await r.ripeti_mentre(s0078, (k0075, ))
    r.variabili({'nuovi': Modello(M.m0441), 'comandi_alla_decisione': Modello(M.m0442), 'attesi': Modello(M.m0443), 'ultimo': Modello(M.m0444), 'chiave': Modello(M.m0445), 'allerta_ora': Modello(M.m0446), 'memoria_ora': Modello(M.m0447), 'segna_subito': Modello(M.m0448), 'interruttore_spento_dopo_la_scelta': Modello(M.m0449), 'fine_con_la_scelta': Modello(M.m0450)})
    if not r.passo_condizione(k0076, "Comando in viaggio arrivato e nessuna velocità nuova mandata dall'automazione dopo la scelta; o velocità nuova di un'allerta che impone la velocità, in corso, che non ha memorizzato la scelta (la scelta si segna per l'allerta, senza rileggere la VMC); o velocità nuova arrivata, senza allerte in corso, dopo un'allerta con una velocità memorizzata da ripristinare al momento della scelta (il ripristino di fine allerta: la scelta, non memorizzata, si rimanda) [Foglio Logiche A27 N.B., C6, D6, F6], ma non se il Δ Temp. o il Lim. Δ Punto di Rugiada sono nell'attesa della fine (sensore rientrato, allerta non ancora finita) con la velocità scelta già memorizzata: la velocità nuova era il ritorno alla velocità dell'allerta, e la scelta la manda il ripristino di fine allerta, dopo la sua attesa, se non ci sono Inquinanti in corso [Foglio Logiche D6, F6]"):
        return
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura della velocità')
    await r.attendi(M.m0452, timeout=timedelta(days=0, seconds=2, microseconds=0))
    if not r.passo_condizione(k0077, "La VMC è tornata alla velocità del comando in viaggio o nuovo (la scelta è stata cancellata), o la scelta si segna per l'allerta iniziata dopo la scelta; la VMC è ON-Line e senza Black-Out; nessun interruttore di una funzione che comandava la VMC al momento della scelta (Lim. Δ Punto di Rugiada, Umidità, Inquinanti, Free Cool./Heat., Calendario) spento più di 0,1 secondi dopo la scelta, anche se poi riacceso: la disattivazione porta la VMC a Velocità 0 e azzera le memorie della funzione, compresa la scelta, anche con il tasto della finestra Telecomando ancora in viaggio verso la VMC (un tasto premuto nello stesso decimo di secondo dello spegnimento vale come premuto dopo e si rimanda) [Foglio Logiche A27]"):
        return
    r.variabili({'allerta': Modello(M.m0454), 'memoria': Modello(M.m0455)})
    r.verifica()
    if r.prova((k0078, )):
        await r.sotto(s0079)
    r.verifica()
    if r.prova((k0085, )):
        await r.sotto(s0080)
    r.variabili({'interruttore_spento_dopo_la_scelta': Modello(M.m0471)}, alias="Interruttore di una funzione che comandava la VMC al momento della scelta, o del Lim. Δ Punto di Rugiada per cui la scelta era segnata, spento più di 0,1 secondi dopo la scelta (anche durante l'attesa della memoria dell'allerta) [Foglio Logiche A27]")
    if not r.passo_condizione(k0086, "Nessuna di queste allerte in corso con la VMC alla sua velocità, o allerta finita prima di memorizzare la scelta -> la scelta si rimanda; scelta memorizzata dall'allerta, allerta ancora in corso o Congelamento in corso (Δ Temp. in corso, con il Lim. Δ PdR segnato) -> niente da rimandare; allerta finita perché è stato spento il suo interruttore (o quello della funzione che comandava la VMC alla scelta) -> niente da rimandare: la disattivazione azzera le memorie, compresa la scelta [Foglio Logiche A27]; scelta annullata dalla fine della Fascia del Calendario («|calendario», QE4 = A, QE6 = A) -> niente da rimandare; Velocità 1 scelta durante il Δ Temp. in corso, con il Δ Temp. finito -> niente da rimandare: non cambia la memoria e il ripristino di fine allerta rimette la velocità memorizzata, anche se alla scelta la VMC non era alla Velocità 1 [Foglio Logiche A25, C6, D6, F6]"):
        return
    r.variabili({'inizio': Modello(M.m0384), 'contemporanei': Modello(M.m0473)})
    r.verifica()
    await r.ripeti_finche(s0087, (k0090, ))


async def s0070(r):
    # automazione VMC Master - Rimando della Scelta > 0 repeat
    c, V = r.c, r.V
    r.variabili({'qc1_scelta_prima_dello_zero': Modello(M.m0397)}, alias="Velocità 0 scelta durante il Congelamento dopo un'altra scelta che l'allerta non ha memorizzato: il tasto della finestra Telecomando premuto nei 12 secondi prima dell'inizio e mai letto prima dell'inizio (una lettura nello stesso decimo di secondo del tasto può essere di prima, una lettura arrivata meno del tempo impiegato dalla VMC dopo il tasto non lo ha visto eseguito; è la velocità in uso, anche la Velocità 0), o una velocità scelta durante l'allerta e non ancora letta (stesse regole del ripristino di fine Congelamento); la Velocità 0 si confronta con la memoria del Congelamento. Velocità 0 scelta durante il Lim. Δ Punto di Rugiada (o nell'attesa della sua fine) dopo un'altra scelta che l'allerta non ha ancora memorizzato: scelta dopo l'ultima memorizzazione dell'allerta (il tasto della finestra Telecomando contato dalla sua ora vera, anche nello stesso decimo di secondo; non ancora passati i 16 secondi; dal secondo giro la velocità letta con il tasto della Velocità 0 in viaggio anche nello stesso decimo della memoria accesa dal primo giro) o segnata per il Lim. Δ Punto di Rugiada; non con gli Inquinanti in corso (la Velocità 0 vale per gli Inquinanti) né con la memoria degli Inquinanti finiti durante l'allerta, e non dopo il ripristino di fine allerta (passati i 16 secondi dal rientro della condizione)")
    r.verifica()
    if r.prova((k0065, )):
        await r.sotto(s0071)
    r.verifica()
    if r.prova((k0066, )):
        await r.sotto(s0072)
    r.verifica()
    if r.prova((k0067, )):
        await r.sotto(s0073)
    r.variabili({'qc1_attesa_lettura': Modello(M.m0406), 'qc1_attesa_secondi': Modello(M.m0407), 'qc1_lettura_vista': Modello(M.m0408)}, alias="Tasto della Velocità 0 premuto durante il Lim. Δ Punto di Rugiada ancora in viaggio verso la VMC e mandato da meno del tempo impiegato dalla VMC per l'ultimo comando eseguito: una velocità letta ora è la scelta di prima del Registro Comandi e Scelte; si aspetta fino alla sua lettura, all'arrivo del tasto o alla fine di quel tempo")
    r.verifica()
    if r.prova((k0068, )):
        await r.sotto(s0074)
    r.variabili({'qc1_lettura_in_viaggio': Modello(M.m0412)})


async def s0071(r):
    # automazione VMC Master - Rimando della Scelta > 0 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0398)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0399)})


async def s0072(r):
    # automazione VMC Master - Rimando della Scelta > 0 repeat > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0401)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0402)})


async def s0073(r):
    # automazione VMC Master - Rimando della Scelta > 0 repeat > 3 then
    c, V = r.c, r.V
    await r.attendi(M.m0404, timeout=timedelta(days=0, seconds=1, microseconds=0))


async def s0074(r):
    # automazione VMC Master - Rimando della Scelta > 0 repeat > 5 then
    c, V = r.c, r.V
    await r.attendi(M.m0410, timeout=Modello(M.m0409))


async def s0075(r):
    # automazione VMC Master - Rimando della Scelta > 1 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0076(r):
    # automazione VMC Master - Rimando della Scelta > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0416)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0417)})


async def s0077(r):
    # automazione VMC Master - Rimando della Scelta > 7 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    r.variabili({'nello_stesso_istante': Modello(M.m0428), 'zero_vista': Modello(M.m0429), 'in_viaggio': Modello(M.m0430), 'pari_alla_scelta': Modello(M.m0431), 'invio_in_viaggio': Modello(M.m0432)}, alias="Primo giro (1 secondo dopo la scelta): un comando dell'automazione mandato nello stesso decimo di secondo della scelta e annotato dopo l'avvio, con un altro comando già in viaggio (per esempio il ripristino di fine Congelamento nello stesso istante di un tasto della finestra Telecomando), è in viaggio come quelli mandati prima e mandato nello stesso istante della scelta: il Rimando aspetta anche il suo arrivo e le sue ripetizioni restano il comando in viaggio (non con la Velocità 0 scelta con gli Inquinanti o con l'Umidità partita da Velocità 0 in corso: il loro comando dello stesso decimo è una decisione presa vedendo la scelta e non è in viaggio; sì se nello stesso decimo inizia o finisce il Congelamento o il Δ Temp.) [Foglio Logiche A27, C6]")
    r.variabili({'qc5_ora_dell_evento': Modello(M.m0433), 'qc5_comandi_dell_evento': Modello(M.m0434), 'in_viaggio': Modello(M.m0435), 'pari_alla_scelta': Modello(M.m0436), 'invio_in_viaggio': Modello(M.m0437)}, alias="QC5 (proposta A): tasto della finestra Telecomando premuto dopo lo scadere di un'attesa (fine del Δ Temp., del Lim. Δ Punto di Rugiada o dell'Umidità partita da Velocità 0 con la velocità dell'allerta; avvio dell'Umidità con la Velocità 0; ogni altro evento dell'automazione che non ha ancora deciso, con ogni velocità, salvo la Velocità 0 dopo l'avvio degli Inquinanti e la Velocità 1 durante il Δ Temp. in corso) prima che parta l'evento: i comandi che l'evento manda dopo la scelta, fino al suo avvio (allerta finita, Umidità iniziata, decisione dell'evento), sono decisi allo scadere, prima del tasto: sono in viaggio come quelli mandati prima (anche con la VMC già alla loro velocità, fino al loro arrivo; anche con la velocità di un comando già in viaggio alla scelta, per esempio il ripristino di fine Umidità della velocità memorizzata con la sua copia ancora in viaggio: non è una velocità nuova e la scelta si rimanda quando è arrivato) e le loro ripetizioni restano il comando in viaggio; finché l'evento non parte (al massimo 15 secondi) l'attesa continua [Foglio Logiche A27 N.B.]")


async def s0078(r):
    # automazione VMC Master - Rimando della Scelta > 9 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0079(r):
    # automazione VMC Master - Rimando della Scelta > 16 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')]})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')]})


async def s0080(r):
    # automazione VMC Master - Rimando della Scelta > 17 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0457)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0081, (k0079, ))
    r.variabili({'superiore': Modello(M.m0459), 'memoria_superiore': Modello(M.m0460)})
    r.verifica()
    if r.prova((k0081, )):
        await r.sotto(s0082)
    r.verifica()
    if r.prova((k0084, )):
        await r.sotto(s0084)


async def s0081(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0082(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0461)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0083, (k0080, ))


async def s0083(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 3 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0084(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0464)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    if r.prova((k0083, )):
        await r.sotto(s0085)


async def s0085(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 4 then > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0082, )):
        await r.sotto(s0086)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0466)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0467)})


async def s0086(r):
    # automazione VMC Master - Rimando della Scelta > 17 then > 4 then > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0087(r):
    # automazione VMC Master - Rimando della Scelta > 21 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0475), None, None, risposta='esito_invio_comando')
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    r.variabili({'contemporanei': Modello(M.m0476)}, alias="Comandi dell'automazione con un'altra velocità annotati dopo la decisione del Rimando e fino a 1 secondo dopo il primo rimando, con un'allerta che impone la velocità memorizzata alla scelta: mandati nello stesso istante del primo rimando senza vederlo (il Registro annota un comando dopo il suo invio), come il ripristino di fine allerta")
    r.verifica()
    if r.prova((k0088, )):
        await r.sotto(s0088)
    r.variabili({'ora_invio_comando': Modello(M.m0479)}, alias="Dopo l'attesa del ripristino mandato nello stesso istante del primo rimando il giro riparte 1,05 secondi prima della rilettura (come dopo l'invio del comando e l'attesa di 1 secondo: la rilettura e l'attesa dopo non cambiano)")
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0090)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0088(r):
    # automazione VMC Master - Rimando della Scelta > 21 repeat > 4 then
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0089, (k0087, ))


async def s0089(r):
    # automazione VMC Master - Rimando della Scelta > 21 repeat > 4 then > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0090(r):
    # automazione VMC Master - Rimando della Scelta > 21 repeat > 6 then
    c, V = r.c, r.V
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0091(r):
    # automazione VMC Master - Letture Ravvicinate
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_mentre(s0092, (k0092, ))


async def s0092(r):
    # automazione VMC Master - Letture Ravvicinate > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0093(r):
    # automazione VMC Master - Ripartenza della VMC
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0094, )):
        await r.sotto(s0094)
    elif r.prova((k0095, )):
        await r.sotto(s0095)


async def s0094(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]})


async def s0095(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0503)})


async def s0096(r):
    # automazione VMC Master - Esclusività Finestre Opzioni
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0100, k0101, )):
        await r.sotto(s0097)
    elif r.prova((k0102, k0101, )):
        await r.sotto(s0098)
    elif r.prova((k0103, k0101, )):
        await r.sotto(s0099)
    elif r.prova((k0104, k0101, )):
        await r.sotto(s0100)


async def s0097(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0514)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0098(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0516)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0099(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0517)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0100(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0518)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0101(r):
    # automazione VMC Master - Inizializza Tempi di Attesa
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_ripristina_tempi_attesa'))


async def s0102(r):
    # automazione Automazione VMC Master
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0107, )):
        await r.sotto(s0103)
    else:
        await r.sotto(s0105)
    r.verifica()
    if r.prova((k0108, )):
        await r.sotto(s0106)
    if not r.passo_condizione(k0109, "Evento ancora valido [MODALITA' QUEUED: GLI EVENTI SI ESEGUONO UNO ALLA VOLTA, IN ORDINE; UN TRIGGER TEMPLATE SI ESEGUE SOLO SE LA SUA CONDIZIONE E' ANCORA VERA QUANDO ARRIVA IL SUO TURNO, COME SE FOSSE APPENA SCATTATO] [OGNI CONDIZIONE E' LA COPIA 1:1 DEL value_template DEL TRIGGER CON LO STESSO id: SE SI MODIFICA UN TRIGGER VA MODIFICATA ANCHE LA SUA COPIA QUI]"):
        return
    r.verifica()
    if r.prova((k0110, k0111, )):
        await r.sotto(s0107)
    r.variabili({'qc2': 'A'}, alias="Punto QC2 (si sceglie QUI, variabile «qc2»): velocità dell'allerta (Velocità 1 del Δ Temp., velocità di avvio dell'Umidità partita da Velocità 0) scelta dall'utente durante l'allerta subito dopo un'altra velocità, prima che questa sia memorizzata (TIMING della memoria). 'A' (proposta): la velocità dell'allerta non cambia nulla e la velocità scelta prima viene memorizzata lo stesso (a fine allerta torna quella) [Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; 'B': la memorizzazione della prima scelta si annulla (a fine allerta la velocità di prima dell'allerta, come prima). La usano la fine del Δ Temp. e la fine dell'Umidità qui sotto e la variabile «qc2_velocita_scelta_prima» (eventi della memoria della velocità dell'allerta)")
    r.variabili({'lettura_ripartenza_black_out': Modello(M.m0531)}, alias="Lettura della ripartenza dopo il Black-Out (rilevato o no): l'ora annotata nel Registro per la velocità della ripartenza, se la lettura è arrivata dopo l'ultima lettura riuscita prima delle letture fallite, con la memoria del Black-Out accesa o spenta dopo quella lettura (dal ripristino o da una scelta riconosciuta più tardi) -> è la VMC che riparte da sola (una scelta dall'App fatta mentre la velocità non si leggeva qui vale come la velocità della ripartenza), non una velocità scelta dall'utente: l'Umidità non la prende per la velocità in uso prima della Velocità 0 o della velocità di avvio scelte dall'utente (Velocità 0 non mantenuta: l'Umidità partita da Velocità 0 riporta la VMC alla velocità di avvio; la velocità di avvio scelta non cambia nulla e a fine Umidità torna la Velocità 0); 0 = nessuna [Foglio Logiche A21, A23 «UNA VELOCITA' SCELTA PRIMA DEL RIPRISTINO RESTA E IL RIPRISTINO NON AVVIENE; CON UN'ALLERTA IN CORSO LA SCELTA E' GESTITA SUBITO DALL'ALLERTA, CON IL SUO TIMING DALLA SCELTA», punto QF2 = A]")
    r.variabili({'umidita_partita_in_moto': Modello(M.m0532)}, alias="Umidità partita in moto (si decide QUI, per la velocità di avvio scelta durante l'Umidità e per la fine dell'Umidità): l'ora dell'avvio dell'Umidità in corso annotata all'avvio come Umidità partita in moto (la VMC letta a una velocità diversa da 0), anche dopo che la Velocità 0 memorizzata, la velocità in uso all'avvio scelta di nuovo e la velocità di avvio rimandata dal Rimando della Scelta hanno riscritto le memorie, le letture e il Registro dei comandi; oppure la memoria Velocità 0 dell'Umidità spenta e mai cambiata dall'avvio (l'Umidità partita da Velocità 0 la accende all'avvio; la Velocità 0 memorizzata dopo la accende con la Velocità 0 mantenuta), anche se la velocità in uso all'avvio è stata scelta e memorizzata di nuovo, che riscrive la sua memoria e il Registro (mai con la memoria Velocità 0 accesa all'avvio e spenta dopo senza la Velocità 0 mantenuta: Umidità partita da 0 con un'altra velocità memorizzata, anche un tasto della finestra Telecomando mai letto; lo stesso con la Velocità 0 mantenuta spenta insieme alla memoria Velocità 0 dalla memoria della velocità scelta prima della velocità di avvio, punto QC2, che accende la sua memoria senza mandare il comando: la velocità di avvio non cambia nulla e a fine Umidità torna la velocità scelta prima [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»]); altrimenti la memoria dell'Umidità della velocità in uso accesa all'avvio e mai cambiata dopo, anche se la VMC è ripassata a quella velocità (per esempio con il comando e la lettura del ripristino dopo un Black-Out, che riscrivono il Registro); oppure una memoria dell'Umidità diversa da 0 cambiata dall'avvio in poi senza che la VMC sia passata dopo l'avvio a quella velocità (lettura nel Registro prima dell'avvio, o nessuna lettura dopo un avvio di Home Assistant), o con il comando dell'avvio a quella velocità (con una VMC lenta può arrivare dopo una scelta), o la memoria della velocità di avvio cambiata dall'avvio in poi (con l'Umidità partita da 0 non si accende mai), o la memoria Free Cooling accesa all'avvio anche se la Free è stata riletta dopo, con la ripresa in Free Cool./Heat. dopo l'avvio con la Free sospesa [Nota 3] -> la velocità di avvio scelta durante l'Umidità è una velocità cambiata, memorizzata e mantenuta [Foglio Logiche A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA DOPO 4 SECONDI E MANTENUTA A FINE UMIDITA'», A23 «CON UN'ALLERTA ANCORA IN CORSO RESTA ALLA VELOCITA' DELL'ALLERTA E LA VELOCITA' MEMORIZZATA TORNA A FINE ALLERTA»]; oppure, salvo la memoria Velocità 0 accesa all'avvio e spenta dopo senza la Velocità 0 mantenuta, nessun comando dell'automazione della velocità di avvio (con la Free Cool./Heat. anche della velocità dell'Umidità con la Free sospesa [Nota 3]) dall'avvio dell'Umidità in poi nel Registro dei comandi (con la memoria Velocità 0 spenta dopo la Velocità 0 mantenuta, non conta un comando mandato dopo l'avvio che ripete l'ultima scelta: il Rimando della velocità di avvio scelta, che riscrive l'ora del comando): l'Umidità partita da Velocità 0 manda la VMC alla velocità di avvio all'avvio, e l'ora dell'ultimo comando di una velocità non torna indietro, anche dopo che le memorie e le letture sono state riscritte (per esempio la Velocità 0 memorizzata e poi di nuovo la velocità in uso all'avvio) [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA», nel punto «SE L'UMIDITA' HA AVVIATO LA VMC DA VELOCITA' 0»: solo per l'Umidità che ha avviato la VMC da Velocità 0]. Solo per gli eventi delle memorie dell'Umidità e per la fine dell'Umidità (altri eventi: falso)")
    r.verifica()
    if r.prova((k0114, )):
        await r.sotto(s0108)
    r.verifica()
    if r.prova((k0119, )):
        await r.sotto(s0111)
    r.variabili({'umidita_velocita_di_avvio': Modello(M.m0549)}, alias="Punti G4 e QC3 (si sceglie QUI, variabile «qc3»): velocità di avvio dell'Umidità letta dopo il TIMING della memoria (velocità scelta dall'utente o comando di avvio). Umidità partita in moto (variabile «umidita_partita_in_moto» qui sopra: all'avvio la memoria dell'Umidità è la velocità in uso, anche dopo il ripristino di un Black-Out che riscrive il Registro) -> «cambiata»: è una velocità cambiata, memorizzata e mantenuta anche dopo la Velocità 0 memorizzata [Foglio Logiche A21 «SE DURANTE L'ALLERTA SI CAMBIA VELOCITA', LA NUOVA VELOCITA' VIENE MEMORIZZATA ... E MANTENUTA»]. Umidità partita da 0 con la memoria a 0 -> «avvio_da_0»: non cambia nulla, a fine Umidità Velocità 0 (come prima). Umidità partita da 0 con un'altra velocità memorizzata -> con «qc3» = 'A' (proposta) «nulla»: la velocità di avvio non cambia nulla e a fine Umidità torna la velocità memorizzata [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con 'B' è una velocità cambiata e memorizzata (come prima). Anche alla fine dell'Umidità (evento «Spia Umidità OFF»): con «nulla» la VMC alla velocità di avvio non è una velocità scelta negli ultimi secondi e il ripristino rimanda la velocità memorizzata. Altre velocità o altri eventi -> «diversa» (niente cambia)")
    r.variabili({'qc2_velocita_scelta_prima': Modello(M.m0550)}, alias="Punto QC2 (variabile «qc2» prima della fine del Δ Temp.): velocità dell'allerta (Velocità 1 del Δ Temp., velocità di avvio dell'Umidità partita da Velocità 0, anche con un'altra velocità già memorizzata durante l'Umidità e nell'attesa della fine) scelta dall'utente e tenuta il TIMING della memoria, con un'altra velocità scelta prima durante l'allerta, dopo l'ultima memoria, e letta per meno del TIMING (non ancora memorizzata, non portata da un comando dell'automazione: letta fino a 13 secondi dopo un comando della stessa velocità, salvo il Rimando della Scelta o la copia della memoria senza un'altra velocità letta in mezzo, che rimandano la scelta [Foglio Logiche A27 N.B. «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»]; con un'altra velocità letta in mezzo la lettura può essere l'arrivo di un tasto più vecchio di una scelta dall'App e resta portata dal comando, salvo la velocità della scelta di prima del Registro fatta con un tasto della finestra Telecomando fino a 13 secondi prima della lettura, che è l'arrivo di quel tasto, l'ultima scelta, mentre una lettura di un'altra velocità dopo quel tasto, anche premuto prima dell'ultima memoria, non è una scelta (il Registro non l'ha presa per una scelta: è l'arrivo di un tasto più vecchio); o prima di un comando della stessa velocità mandato dopo la lettura, come la Velocità 1 imposta dal Δ Temp. durante l'Umidità, il cui comando è ripetuto dopo la lettura, ma non un comando mandato dopo la lettura che ripete l'ultima scelta dell'utente, come il Rimando della Scelta della velocità scelta prima e cancellata dal comando d'avvio in viaggio, che non è una decisione dell'automazione; e non l'arrivo della copia della memoria, il comando della velocità memorizzata mandato nell'istante della memoria, mandata prima di un'altra velocità letta prima della scelta o nello stesso decimo, entro il tempo di risposta della VMC più 1 secondo (8 secondi se non è noto): la VMC esegue i comandi nell'ordine in cui arrivano e la scelta è quella letta in mezzo; non il Rimando della Scelta, perché con due tasti di fila verso una VMC lenta la velocità letta in mezzo può essere l'arrivo del primo tasto), oppure un tasto della finestra Telecomando premuto dopo l'ultima memoria, mai letto e ancora nel registro dei comandi in viaggio (la scelta di prima del Registro vale anche quando il suo tasto e il tasto della velocità dell'allerta cadono nello stesso decimo di secondo e il Registro li annota con la stessa ora; un tasto premuto dopo lo scadere dell'ultima memoria e prima della sua decisione, mentre la rilettura aspettava un comando mandato prima, conta dopo la memoria [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA»]) [Foglio Logiche A21 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»; Foglio Logiche A27 N.B. «QUANDO IL COMANDO E' ARRIVATO LA SCELTA VIENE RIMANDATA»; Foglio Logiche A27 «FANNO ECCEZIONE CONGELAMENTO E Δ TEMP., CHE IMPONGONO COMUNQUE LA LORO VELOCITA'»]) -> con «qc2» = 'A' (proposta) la velocità dell'allerta non cambia nulla e la velocità scelta prima viene memorizzata lo stesso (con l'Umidità partita da Velocità 0 la memoria della velocità di avvio scatta il TIMING dopo la velocità scelta prima, subito se è già passato, non dopo la lettura della velocità di avvio): a fine allerta torna quella [Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA», A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; con 'B' la memorizzazione della prima scelta si annulla (come prima). Valore: la velocità da memorizzare (0 = Velocità 0, 1-4, 5 = Iperventilazione, 6 = Notturna, 7 = Free Cool./Heat.), -1 = nessuna")
    r.verifica()
    if r.prova((k0120, k0121, )):
        await r.sotto(s0118)
    elif r.prova((k0122, k0123, )):
        await r.sotto(s0119)
    elif r.prova((k0124, k0125, )):
        await r.sotto(s0120)
    elif r.prova((k0126, k0127, )):
        await r.sotto(s0121)
    elif r.prova((k0128, k0129, )):
        await r.sotto(s0122)
    elif r.prova((k0130, k0131, )):
        await r.sotto(s0123)
    elif r.prova((k0132, k0133, )):
        await r.sotto(s0124)
    elif r.prova((k0134, k0135, )):
        await r.sotto(s0125)
    elif r.prova((k0136, k0137, )):
        await r.sotto(s0126)
    elif r.prova((k0138, k0139, )):
        await r.sotto(s0127)
    elif r.prova((k0140, k0141, )):
        await r.sotto(s0128)
    elif r.prova((k0142, k0143, )):
        await r.sotto(s0129)
    elif r.prova((k0144, k0145, )):
        await r.sotto(s0130)
    elif r.prova((k0146, k0147, )):
        await r.sotto(s0131)
    elif r.prova((k0148, k0149, )):
        await r.sotto(s0132)
    elif r.prova((k0150, k0151, )):
        await r.sotto(s0133)
    elif r.prova((k0152, k0153, )):
        await r.sotto(s0134)
    elif r.prova((k0154, k0155, )):
        await r.sotto(s0135)
    elif r.prova((k0156, k0157, )):
        await r.sotto(s0136)
    elif r.prova((k0158, k0159, )):
        await r.sotto(s0137)
    elif r.prova((k0160, k0161, )):
        await r.sotto(s0138)
    elif r.prova((k0162, k0163, )):
        await r.sotto(s0139)
    elif r.prova((k0164, k0165, )):
        await r.sotto(s0140)
    elif r.prova((k0166, k0167, )):
        await r.sotto(s0141)
    elif r.prova((k0168, k0169, )):
        await r.sotto(s0142)
    elif r.prova((k0170, k0171, )):
        await r.sotto(s0143)
    elif r.prova((k0177, k0178, )):
        await r.sotto(s0144)
    elif r.prova((k0182, k0183, )):
        await r.sotto(s0157)
    elif r.prova((k0187, k0188, )):
        await r.sotto(s0164)
    elif r.prova((k0192, k0193, )):
        await r.sotto(s0171)
    elif r.prova((k0197, k0198, )):
        await r.sotto(s0178)
    elif r.prova((k0201, k0202, )):
        await r.sotto(s0185)
    elif r.prova((k0206, k0207, )):
        await r.sotto(s0191)
    elif r.prova((k0214, )):
        await r.sotto(s0198)
    elif r.prova((k0217, )):
        await r.sotto(s0215)
    elif r.prova((k0220, )):
        await r.sotto(s0221)
    elif r.prova((k0223, )):
        await r.sotto(s0227)
    elif r.prova((k0226, )):
        await r.sotto(s0233)
    elif r.prova((k0234, )):
        await r.sotto(s0239)
    elif r.prova((k0237, )):
        await r.sotto(s0265)
    elif r.prova((k0238, k0239, )):
        await r.sotto(s0271)
    elif r.prova((k0244, )):
        await r.sotto(s0272)
    elif r.prova((k0246, )):
        await r.sotto(s0279)
    elif r.prova((k0248, )):
        await r.sotto(s0285)
    elif r.prova((k0250, )):
        await r.sotto(s0292)
    elif r.prova((k0254, )):
        await r.sotto(s0299)
    elif r.prova((k0257, )):
        await r.sotto(s0307)
    elif r.prova((k0260, )):
        await r.sotto(s0315)
    elif r.prova((k0263, )):
        await r.sotto(s0323)
    elif r.prova((k0271, )):
        await r.sotto(s0331)
    elif r.prova((k0274, )):
        await r.sotto(s0342)
    elif r.prova((k0276, )):
        await r.sotto(s0350)
    elif r.prova((k0278, )):
        await r.sotto(s0352)
    elif r.prova((k0280, )):
        await r.sotto(s0360)
    elif r.prova((k0282, )):
        await r.sotto(s0368)
    elif r.prova((k0284, )):
        await r.sotto(s0376)
    elif r.prova((k0292, )):
        await r.sotto(s0384)
    elif r.prova((k0294, )):
        await r.sotto(s0413)
    elif r.prova((k0297, k0298, )):
        await r.sotto(s0421)
    elif r.prova((k0297, k0299, k0300, )):
        await r.sotto(s0429)
    elif r.prova((k0301, k0302, )):
        await r.sotto(s0437)
    elif r.prova((k0307, )):
        await r.sotto(s0438)
    elif r.prova((k0308, )):
        await r.sotto(s0446)
    elif r.prova((k0309, )):
        await r.sotto(s0451)
    elif r.prova((k0312, )):
        await r.sotto(s0459)
    elif r.prova((k0314, )):
        await r.sotto(s0464)
    elif r.prova((k0315, )):
        await r.sotto(s0471)
    elif r.prova((k0317, )):
        await r.sotto(s0478)
    elif r.prova((k0319, )):
        await r.sotto(s0485)
    elif r.prova((k0325, )):
        await r.sotto(s0492)
    elif r.prova((k0326, )):
        await r.sotto(s0502)
    elif r.prova((k0328, )):
        await r.sotto(s0512)
    elif r.prova((k0329, )):
        await r.sotto(s0522)
    elif r.prova((k0330, )):
        await r.sotto(s0532)
    elif r.prova((k0334, )):
        await r.sotto(s0540)
    elif r.prova((k0338, )):
        await r.sotto(s0547)
    elif r.prova((k0340, k0341, k0342, )):
        await r.sotto(s0554)
    elif r.prova((k0340, k0341, k0345, )):
        await r.sotto(s0557)
    elif r.prova((k0346, )):
        await r.sotto(s0566)
    elif r.prova((k0350, )):
        await r.sotto(s0567)
    elif r.prova((k0376, )):
        await r.sotto(s0571)
    elif r.prova((k0377, )):
        await r.sotto(s0610)
    elif r.prova((k0378, )):
        await r.sotto(s0611)
    elif r.prova((k0380, )):
        await r.sotto(s0612)
    elif r.prova((k0381, )):
        await r.sotto(s0615)
    elif r.prova((k0382, )):
        await r.sotto(s0625)
    elif r.prova((k0383, )):
        await r.sotto(s0626)
    elif r.prova((k0384, )):
        await r.sotto(s0636)
    elif r.prova((k0385, )):
        await r.sotto(s0637)
    elif r.prova((k0386, )):
        await r.sotto(s0647)
    elif r.prova((k0387, )):
        await r.sotto(s0648)
    elif r.prova((k0388, )):
        await r.sotto(s0658)
    elif r.prova((k0389, )):
        await r.sotto(s0659)
    elif r.prova((k0390, )):
        await r.sotto(s0669)
    elif r.prova((k0391, )):
        await r.sotto(s0670)
    elif r.prova((k0392, )):
        await r.sotto(s0680)
    elif r.prova((k0398, )):
        await r.sotto(s0681)
    elif r.prova((k0399, )):
        await r.sotto(s0708)
    elif r.prova((k0404, )):
        await r.sotto(s0709)
    elif r.prova((k0406, k0407, )):
        await r.sotto(s0714)
    elif r.prova((k0415, )):
        await r.sotto(s0719)
    elif r.prova((k0419, )):
        await r.sotto(s0732)
    elif r.prova((k0420, k0409, )):
        await r.sotto(s0737)
    elif r.prova((k0424, k0409, )):
        await r.sotto(s0738)
    elif r.prova((k0425, k0409, )):
        await r.sotto(s0745)
    elif r.prova((k0426, k0409, )):
        await r.sotto(s0746)
    elif r.prova((k0427, k0409, )):
        await r.sotto(s0753)
    elif r.prova((k0429, k0409, )):
        await r.sotto(s0754)
    elif r.prova((k0430, k0409, )):
        await r.sotto(s0761)
    elif r.prova((k0431, k0409, )):
        await r.sotto(s0762)
    elif r.prova((k0432, k0409, )):
        await r.sotto(s0769)
    elif r.prova((k0434, k0409, )):
        await r.sotto(s0770)
    elif r.prova((k0435, k0409, )):
        await r.sotto(s0777)
    elif r.prova((k0436, k0409, )):
        await r.sotto(s0778)
    elif r.prova((k0437, k0409, )):
        await r.sotto(s0785)
    elif r.prova((k0439, k0409, )):
        await r.sotto(s0786)
    elif r.prova((k0440, k0409, )):
        await r.sotto(s0793)
    elif r.prova((k0441, k0409, )):
        await r.sotto(s0794)
    elif r.prova((k0442, k0409, )):
        await r.sotto(s0801)
    elif r.prova((k0444, k0409, )):
        await r.sotto(s0802)
    elif r.prova((k0445, k0409, )):
        await r.sotto(s0809)
    elif r.prova((k0446, k0409, )):
        await r.sotto(s0810)
    elif r.prova((k0447, k0409, )):
        await r.sotto(s0817)
    elif r.prova((k0449, k0409, )):
        await r.sotto(s0818)
    elif r.prova((k0450, k0409, )):
        await r.sotto(s0825)
    elif r.prova((k0451, k0409, )):
        await r.sotto(s0826)
    elif r.prova((k0452, k0409, )):
        await r.sotto(s0833)
    elif r.prova((k0454, k0409, )):
        await r.sotto(s0834)
    elif r.prova((k0455, k0409, )):
        await r.sotto(s0841)
    elif r.prova((k0456, k0409, )):
        await r.sotto(s0842)
    elif r.prova((k0457, k0458, )):
        await r.sotto(s0849)
    elif r.prova((k0459, )):
        await r.sotto(s0850)
    elif r.prova((k0460, )):
        await r.sotto(s0851)
    elif r.prova((k0461, )):
        await r.sotto(s0852)
    elif r.prova((k0462, )):
        await r.sotto(s0853)
    elif r.prova((k0506, )):
        await r.sotto(s0854)
    elif r.prova((k0525, )):
        await r.sotto(s0933)
    elif r.prova((k0565, )):
        await r.sotto(s1009)
    elif r.prova((k0574, )):
        await r.sotto(s1112)
    elif r.prova((k0576, )):
        await r.sotto(s1123)
    elif r.prova((k0578, )):
        await r.sotto(s1125)
    elif r.prova((k0580, )):
        await r.sotto(s1127)
    elif r.prova((k0582, )):
        await r.sotto(s1129)
    elif r.prova((k0584, )):
        await r.sotto(s1131)
    elif r.prova((k0587, )):
        await r.sotto(s1133)
    elif r.prova((k0632, )):
        await r.sotto(s1152)
    elif r.prova((k0653, )):
        await r.sotto(s1238)
    elif r.prova((k0656, )):
        await r.sotto(s1307)
    elif r.prova((k0659, )):
        await r.sotto(s1310)
    elif r.prova((k0660, )):
        await r.sotto(s1315)
    elif r.prova((k0663, )):
        await r.sotto(s1320)
    elif r.prova((k0666, )):
        await r.sotto(s1331)
    elif r.prova((k0667, )):
        await r.sotto(s1342)
    elif r.prova((k0668, )):
        await r.sotto(s1343)
    elif r.prova((k0669, )):
        await r.sotto(s1344)
    elif r.prova((k0670, )):
        await r.sotto(s1345)
    elif r.prova((k0671, )):
        await r.sotto(s1346)
    elif r.prova((k0672, )):
        await r.sotto(s1347)
    elif r.prova((k0673, )):
        await r.sotto(s1348)
    elif r.prova((k0674, )):
        await r.sotto(s1349)
    elif r.prova((k0675, )):
        await r.sotto(s1350)
    elif r.prova((k0676, )):
        await r.sotto(s1351)
    elif r.prova((k0677, k0678, )):
        await r.sotto(s1353)
    elif r.prova((k0679, k0680, )):
        await r.sotto(s1354)
    elif r.prova((k0681, k0682, )):
        await r.sotto(s1355)
    elif r.prova((k0683, k0684, )):
        await r.sotto(s1356)
    elif r.prova((k0685, k0686, )):
        await r.sotto(s1357)
    elif r.prova((k0687, k0688, )):
        await r.sotto(s1358)
    elif r.prova((k0689, k0690, )):
        await r.sotto(s1359)
    elif r.prova((k0691, )):
        await r.sotto(s1360)
    elif r.prova((k0692, )):
        await r.sotto(s1361)
    elif r.prova((k0693, )):
        await r.sotto(s1362)
    elif r.prova((k0694, )):
        await r.sotto(s1363)
    elif r.prova((k0695, )):
        await r.sotto(s1364)
    elif r.prova((k0696, )):
        await r.sotto(s1365)
    elif r.prova((k0697, k0698, )):
        await r.sotto(s1366)
    elif r.prova((k0701, )):
        await r.sotto(s1367)
    elif r.prova((k0702, )):
        await r.sotto(s1368)
    elif r.prova((k0703, )):
        await r.sotto(s1369)
    elif r.prova((k0704, )):
        await r.sotto(s1370)
    elif r.prova((k0705, )):
        await r.sotto(s1371)
    elif r.prova((k0706, )):
        await r.sotto(s1372)
    elif r.prova((k0707, )):
        await r.sotto(s1373)
    elif r.prova((k0708, )):
        await r.sotto(s1374)
    elif r.prova((k0709, )):
        await r.sotto(s1375)
    elif r.prova((k0736, )):
        await r.sotto(s1376)
    elif r.prova((k0738, k0739, )):
        await r.sotto(s1430)
    elif r.prova((k0765, k0766, )):
        await r.sotto(s1434)
    elif r.prova((k0775, )):
        await r.sotto(s1478)
    elif r.prova((k0781, )):
        await r.sotto(s1487)
    elif r.prova((k0782, )):
        await r.sotto(s1496)
    elif r.prova((k0783, )):
        await r.sotto(s1502)
    elif r.prova((k0784, )):
        await r.sotto(s1508)
    elif r.prova((k0785, )):
        await r.sotto(s1514)
    elif r.prova((k0786, )):
        await r.sotto(s1520)
    elif r.prova((k0788, )):
        await r.sotto(s1526)
    elif r.prova((k0836, )):
        await r.sotto(s1532)
    elif r.prova((k0114, )):
        await r.sotto(s1579)


async def s0103(r):
    # automazione Automazione VMC Master > 0 then
    c, V = r.c, r.V
    r.variabili({'qc5_ora_dello_scadere': Modello(M.m0520)}, alias="Punto QC5 (si sceglie QUI, variabile «qc5»): ora dello scadere dell'attesa (inizio della rilettura). Con «qc5» = 'A' (proposta) un tasto della finestra Telecomando premuto dopo lo scadere dell'attesa di un evento (avvio, memoria, riavvio o fine di un'allerta), mentre la rilettura aspetta che la VMC esegua il comando o il tasto mandato prima, conta nella fase in cui è premuto (dopo lo scadere), con ogni velocità: la rilettura non lo aspetta (aspetta solo l'ultimo comando o tasto mandato fino allo scadere), l'evento decide con la velocità letta senza il tasto e il Rimando della Scelta rimanda il tasto quando il comando dell'evento è arrivato (non la Velocità 0 dopo lo scadere dell'attesa dell'avvio degli Inquinanti: l'avvio da Velocità 0 è la ripartenza a Velocità 1) [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA», «DOPO LA RIPARTENZA LA VELOCITA' 0 NON VIENE PIU' RIMANDATA»]. Con 'B' (0, come prima del giro 10) la rilettura aspetta anche il tasto premuto dopo lo scadere, che conta ancora nell'attesa")
    await r.servizio('input_text.set_value', {'value': Modello(M.m0521)}, {'entity_id': [c.N('input_text.vmc_master_evento_allo_scadere')]}, alias="Evento allo scadere dell'attesa, decisione non ancora presa (la rilettura qui sotto può aspettare fino a 12 secondi che la VMC esegua un comando o un tasto mandato prima): un tasto della finestra Telecomando premuto da adesso fino alla decisione conta nella fase dopo, e il Rimando della Scelta tiene il comando dell'evento per un comando in viaggio prima del tasto; resta anche lo scadere con la decisione dell'evento di prima, se è già deciso (per esempio una memoria decisa dopo la rilettura: un tasto premuto fra il suo scadere e la sua decisione conta dopo la memoria) [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DOPO LO SCADERE DI UN'ATTESA CONTA PER LA FASE IN CUI E' SCELTA, ANCHE SE L'AUTOMAZIONE ASPETTA ANCORA CHE LA VMC ESEGUA UN TASTO PREMUTO PRIMA»]")
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura immediata della velocità')
    r.variabili({'qc5_velocita_allo_scadere': Modello(M.m0522), 'qc5_letta_allo_scadere': Modello(M.m0523)}, alias="Punto QC5, scelta A (variabile «qc5» qui sopra): velocità allo scadere dell'attesa dell'avvio del Δ Temp., del Lim. Δ Punto di Rugiada, degli Inquinanti o dell'Umidità: l'ultimo comando o tasto della finestra Telecomando mandato fino allo scadere e non ancora letto (eseguito dalla VMC o ancora in viaggio, al massimo 12 s dall'invio, anche con la sua velocità già letta dopo l'invio se quella lettura è l'arrivo di un comando uguale mandato prima e il Registro lo tiene ancora in viaggio, purché letta almeno un decimo di secondo dopo l'invio; non quello che il Registro ha già tolto dal viaggio, eseguito con la VMC già alla sua velocità, se un'altra velocità è stata letta dopo l'invio e prima dello scadere, né il comando del ripristino del Black-Out confermato dalla VMC con la scelta letta dopo la conferma e prima dello scadere, né un tasto mandato da almeno il tempo della VMC già noto più 1 secondo, e da almeno 8 secondi come nel Rimando della Scelta, con la VMC riletta a un'altra velocità almeno quel tempo dopo l'invio: la VMC l'ha già eseguito e una scelta l'ha cambiato senza una lettura, o non lo esegue più), altrimenti la velocità letta allo scadere. È la velocità in uso all'avvio: una velocità scelta dopo lo scadere (dall'App o dal telecomando della VMC, o un tasto della finestra Telecomando) conta dopo l'avvio [Foglio Logiche A27 N.B.]")
    r.verifica()
    await r.ripeti_mentre(s0104, (k0106, ))
    await r.attendi(M.m0452, timeout=timedelta(days=0, seconds=2, microseconds=0), alias="Lettura nuova arrivata all'Ultima Lettura Valida (da cui dipende lo Status Ventilazione)")
    r.variabili({'qc5_lettura_dell_evento': Modello(M.m0525)}, alias="Punto QC5, scelta A: velocità con cui decide l'avvio del Δ Temp., del Lim. Δ Punto di Rugiada, degli Inquinanti o dell'Umidità quando l'ultima scelta è fatta dopo lo scadere dell'attesa (dall'App o dal telecomando della VMC, letta dopo la rilettura allo scadere, o un tasto della finestra Telecomando) con la velocità che l'allerta impone (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada, Velocità 1 degli Inquinanti e velocità di avvio dell'Umidità con la VMC ferma allo scadere) o con la Velocità 0 all'avvio dell'Umidità con la VMC in moto: la velocità allo scadere (qui sopra), non la lettura con la scelta; la scelta conta dopo l'avvio (la velocità dell'allerta non cambia nulla, la Velocità 0 dell'Umidità si rimanda e si memorizza). Lo stesso se il tasto mandato prima dello scadere non è mai stato letto in 12 secondi (anche senza letture registrate dopo un avvio di Home Assistant) e la VMC è ancora alla velocità letta allo scadere, che è quella dell'allerta: la VMC lo ha eseguito e una scelta fatta dopo con la velocità dell'allerta (che Home Assistant non vede: la velocità letta non cambia) l'ha riportata indietro [Foglio Logiche A27 N.B.]")


async def s0104(r):
    # automazione Automazione VMC Master > 0 then > 4 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0105(r):
    # automazione Automazione VMC Master > 0 else
    c, V = r.c, r.V
    r.variabili({'qc5_lettura_dell_evento': ''}, alias="Punto QC5, scelta A, senza rilettura allo scadere -> l'evento decide con la velocità letta")


async def s0106(r):
    # automazione Automazione VMC Master > 1 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0527)}, {'entity_id': [c.N('input_text.vmc_master_evento_allo_scadere')]})


async def s0107(r):
    # automazione Automazione VMC Master > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0108(r):
    # automazione Automazione VMC Master > 7 then
    c, V = r.c, r.V
    r.variabili({'scelta_prima_della_velocita_1': Modello(M.m0533)}, alias="Velocità 1 scelta dall'utente nell'attesa della fine allerta Δ Temp. (dopo la fine della condizione): l'ultima velocità diversa dalla Velocità 1 letta dopo la memoria del Δ Temp. (prima della scelta, o dopo ma prima che la VMC esegua la Velocità 1; non l'arrivo di un comando dell'automazione, anche del Rimando della Scelta, mandato prima della velocità scelta dall'App o dal telecomando della VMC che il Registro ha annotato come scelta di prima, letta dopo il tasto e prima che la VMC lo eseguisse, entro il tempo di risposta della VMC più 1 secondo, 8 secondi se non è noto: quella scelta non viene cancellata [Foglio Logiche A27 N.B.]; né l'arrivo di un tasto della finestra Telecomando mandato prima del tasto che è l'ultima scelta e prima di quella scelta di prima, letto dopo di lei (il Registro riscrive uguale la scelta di prima e il suo last_reported è l'ora dell'ultimo di questi arrivi: la VMC esegue in ordine e la scelta di prima è stata fatta dopo quei tasti)), mandata dal Rimando dopo la fine o ancora in viaggio verso la VMC al momento della scelta, anche con l'ora (al decimo) della scelta (anche un tasto della finestra Telecomando ancora nel registro dei comandi in viaggio «in dubbio», mai letto dopo l'invio e non una copia dell'automazione [Foglio Logiche D6 «SCEGLIERE VELOCITA' 1 NON CAMBIA LA MEMORIA»]); se non ce n'è, il tasto della finestra Telecomando premuto dopo la memoria (durante l'allerta o nell'attesa) e mai letto (anche senza letture registrate dopo un avvio di Home Assistant; non il tasto della velocità già in uso quando è stato premuto, per esempio quella del Congelamento o del Δ Temp. in corso, che non cambia nulla [Foglio Logiche C6, D6], salvo se il Registro ha annotato come scelta di prima una velocità letta dopo il tasto e scelta prima che la VMC lo eseguisse: il tasto la cambia [Foglio Logiche A27 N.B. «HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA»], o come scelta di prima un tasto di un'altra velocità premuto prima, meno di 8 secondi prima dell'ultima lettura della velocità del tasto (per Home Assistant ancora in viaggio a quella lettura, come per il Rimando della Scelta), e mai letto fra il suo invio e il tasto: la VMC non era più a quella velocità [Foglio Logiche E6 «VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»]), con la VMC letta alla Velocità 1, non portata lì da una decisione dell'automazione mandata almeno il tempo di risposta della VMC già noto più 1 secondo dopo il tasto, con la VMC letta passare lì almeno quel tempo dopo il tasto (Home Assistant l'ha vista) (il tasto era già superato) (-1 = nessuna velocità scelta durante l'allerta da tenere)")
    r.verifica()
    if r.prova((k0113, )):
        await r.sotto(s0109)


async def s0109(r):
    # automazione Automazione VMC Master > 7 then > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0112, )):
        await r.sotto(s0110)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0535)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0536)})


async def s0110(r):
    # automazione Automazione VMC Master > 7 then > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0111(r):
    # automazione Automazione VMC Master > 8 then
    c, V = r.c, r.V
    r.variabili({'velocita_tenuta': Modello(M.m0538), 'comando_tenuto': Modello(M.m0539)}, alias="Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta scelta nell'attesa della fine: l'ultima velocità diversa da quella dell'allerta letta dopo la memoria dell'allerta (prima della scelta, o dopo ma prima che la VMC esegua la velocità dell'allerta; per l'Umidità non l'arrivo della copia della memoria, il comando della velocità memorizzata mandato nell'istante della memoria, mandata prima di un'altra velocità letta prima della scelta o nello stesso decimo, entro il tempo di risposta della VMC più 1 secondo, 8 secondi se non è noto: la VMC esegue i comandi nell'ordine in cui arrivano e la scelta è quella letta in mezzo (salvo la velocità della scelta di prima del Registro fatta con un tasto della finestra Telecomando fino a 13 secondi prima della lettura: è l'arrivo di quel tasto, l'ultima scelta; una lettura di un'altra velocità dopo quel tasto e prima dell'ultima scelta non è la velocità tenuta: il Registro non l'ha presa per una scelta, è l'arrivo di un tasto più vecchio) [Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA MENTRE UN COMANDO DELL'AUTOMAZIONE E' ANCORA IN VIAGGIO VERSO LA VMC NON VIENE CANCELLATA»]; non il Rimando della Scelta: con due tasti di fila verso una VMC lenta la velocità letta in mezzo può essere l'arrivo del primo tasto e il Registro non lo dice; né, per ogni allerta, l'arrivo di un comando dell'automazione, anche del Rimando della Scelta, mandato prima della velocità scelta dall'App o dal telecomando della VMC che il Registro ha annotato come scelta di prima, letta dopo il tasto e prima che la VMC lo eseguisse, entro il tempo di risposta della VMC più 1 secondo, 8 secondi se non è noto: quella scelta non viene cancellata [Foglio Logiche A27 N.B.]; né l'arrivo di un tasto della finestra Telecomando mandato prima del tasto che è l'ultima scelta e prima di quella scelta di prima, letto dopo di lei (il Registro riscrive uguale la scelta di prima e il suo last_reported è l'ora dell'ultimo di questi arrivi: la VMC esegue in ordine e la scelta di prima è stata fatta dopo quei tasti)), mandata dal Rimando dopo la fine o ancora in viaggio verso la VMC, anche con l'ora (al decimo) della scelta (per l'Umidità anche un tasto della finestra Telecomando ancora nel registro dei comandi in viaggio «in dubbio», mai letto dopo l'invio e non una copia dell'automazione [Foglio Logiche A21 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»]); per l'Umidità, se non ce n'è, la velocità memorizzata (non se la VMC è alla velocità di avvio dell'Umidità partita da Velocità 0 scelta con un tasto della finestra Telecomando già letto, senza comandi in viaggio, la memoria non è dell'Umidità partita in moto, variabile «umidita_partita_in_moto», e il ripristino qui sotto la rimanda comunque: prima partiva due volte, la seconda con la VMC già a quella velocità; con la scelta dall'App resta come prima, perché il Rimando della Scelta rimanderebbe la velocità dell'App dopo il comando del ripristino); se non c'è nemmeno quella, il tasto della finestra Telecomando premuto dopo l'ultima memoria (durante l'allerta o nell'attesa) e mai letto (anche senza letture registrate dopo un avvio di Home Assistant; non il tasto della velocità già in uso quando è stato premuto, per esempio quella del Congelamento o del Δ Temp. in corso, che non cambia nulla [Foglio Logiche C6, D6], salvo se il Registro ha annotato come scelta di prima una velocità letta dopo il tasto e scelta prima che la VMC lo eseguisse: il tasto la cambia [Foglio Logiche A27 N.B. «HOME ASSISTANT NON PUO' SAPERE QUALE E' STATO SCELTO PER ULTIMO: PUO' RESTARE L'UNO O L'ALTRA»], o come scelta di prima un tasto di un'altra velocità premuto prima, meno di 8 secondi prima dell'ultima lettura della velocità del tasto (per Home Assistant ancora in viaggio a quella lettura, come per il Rimando della Scelta), e mai letto fra il suo invio e il tasto: la VMC non era più a quella velocità [Foglio Logiche E6 «VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO»]), con la VMC letta alla velocità dell'allerta non portata lì da una decisione dell'automazione mandata almeno il tempo di risposta della VMC già noto più 1 secondo dopo il tasto, con la VMC letta passare lì almeno quel tempo dopo il tasto (Home Assistant l'ha vista) (il tasto era già superato) (per l'Umidità partita da Velocità 0 con un'altra velocità memorizzata anche alla velocità di avvio scelta dopo il tasto, che non cambia nulla [Foglio Logiche A21 «UN TASTO DELLA FINESTRA TELECOMANDO PREMUTO DURANTE L'UMIDITA' (PARTITA DA QUALSIASI VELOCITA') VALE COME SCELTA ANCHE SE HOME ASSISTANT NON L'HA LETTO», «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA»]; per l'Umidità alla velocità che tiene: quella di avvio se è partita da Velocità 0, altrimenti la velocità memorizzata, anche la Velocità 0 memorizzata; il tasto della Velocità 0 solo con l'Umidità che non è partita da Velocità 0, o con l'Umidità partita da Velocità 0 e un'altra velocità memorizzata se la Velocità 0 è scelta dopo la memoria e seguita dalla velocità di avvio, che non cambia nulla [Foglio Logiche A21 «LA STESSA VELOCITA' DI AVVIO NON CAMBIA NULLA, ANCHE SUBITO DOPO UN'ALTRA SCELTA: QUELLA VIENE MEMORIZZATA LO STESSO»]; la scelta di prima del Registro vale anche con l'ora del tasto della velocità dell'allerta, quando i due tasti cadono nello stesso decimo di secondo) (vuota: nessuna velocità scelta durante l'allerta da tenere, o la velocità del ripristino). Con la Free Cool./Heat. ripresa durante l'Umidità (sospesa all'avvio, VMC in Free prima della scelta) la velocità scelta dopo la ripresa non è la velocità dell'allerta: non si torna alla Free e la velocità scelta resta, anche quella scelta nello stesso istante in cui parte il ripristino [Foglio Logiche A21 «SE L'UMIDITA' FINISCE PRIMA CHE SIA MEMORIZZATA, RESTA LA VELOCITA' SCELTA», A25, decisioni 7 e 11 del proprietario]")
    r.verifica()
    if r.prova((k0118, )):
        await r.sotto(s0112)


async def s0112(r):
    # automazione Automazione VMC Master > 8 then > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0113, (k0115, ))
    r.verifica()
    if r.prova((k0116, )):
        await r.sotto(s0115)
    else:
        await r.sotto(s0116)
    r.verifica()
    if r.prova((k0117, )):
        await r.sotto(s0117)


async def s0113(r):
    # automazione Automazione VMC Master > 8 then > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(Modello(M.m0540), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0114)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0114(r):
    # automazione Automazione VMC Master > 8 then > 1 then > 1 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0115(r):
    # automazione Automazione VMC Master > 8 then > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0542)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0116(r):
    # automazione Automazione VMC Master > 8 then > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0117(r):
    # automazione Automazione VMC Master > 8 then > 1 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0544)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0545)})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta mantenuta (Black-Out)")


async def s0118(r):
    # automazione Automazione VMC Master > 11 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0551)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0119(r):
    # automazione Automazione VMC Master > 11 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})


async def s0120(r):
    # automazione Automazione VMC Master > 11 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_monitoraggio_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0552)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0121(r):
    # automazione Automazione VMC Master > 11 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0122(r):
    # automazione Automazione VMC Master > 11 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0553)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0123(r):
    # automazione Automazione VMC Master > 11 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})


async def s0124(r):
    # automazione Automazione VMC Master > 11 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0554)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0125(r):
    # automazione Automazione VMC Master > 11 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})


async def s0126(r):
    # automazione Automazione VMC Master > 11 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0555)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0127(r):
    # automazione Automazione VMC Master > 11 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})


async def s0128(r):
    # automazione Automazione VMC Master > 11 choose 10
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0556)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0129(r):
    # automazione Automazione VMC Master > 11 choose 11
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})


async def s0130(r):
    # automazione Automazione VMC Master > 11 choose 12
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0557)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")
    await r.servizio('input_text.set_value', {'value': Modello(M.m0558)}, {'entity_id': [c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')]}, alias="Memorizza il contesto di questa corsa prima di aggiornare gli elenchi (restano i contesti delle ultime 9 corse partite aprendo la finestra Opzioni): il rilancio «Save Selected … Entity» resta senza avvisi solo quando l'elenco l'ha cambiato una di queste corse, anche se Invio Notifica si accende nello stesso contesto dell'apertura della finestra (Profilo Inizializzazione) o se la finestra si chiude o si riapre prima del rilancio (automazione occupata) [10.3.7]")
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': True}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]}, alias="Aggiorna gli elenchi delle Entità selezionabili (Temperatura, Umidità, Anidride Carbonica, Dispositivo Mobile, Media Player) senza avvisi: gli avvisi «Aggiornare Manualmente l'Entità…», «Nessun cellulare…» e «Nessun media player…» compaiono solo con la VMC ON-Line e Invio Notifica acceso (quelli del Media Player con Invio Notifica Audio acceso), all'avvio di Home Assistant, con la VMC di nuovo ON-Line, accendendo Invio Notifica (per il Media Player anche Invio Notifica Audio), con Agg. Sensori e scegliendo la voce «Aggiorna Elenco…»; mai aprendo la finestra Opzioni, anche quando un elenco cambia")


async def s0131(r):
    # automazione Automazione VMC Master > 11 choose 13
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0132(r):
    # automazione Automazione VMC Master > 11 choose 14
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0559)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0133(r):
    # automazione Automazione VMC Master > 11 choose 15
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})


async def s0134(r):
    # automazione Automazione VMC Master > 11 choose 16
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0560)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0135(r):
    # automazione Automazione VMC Master > 11 choose 17
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})


async def s0136(r):
    # automazione Automazione VMC Master > 11 choose 18
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0561)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0137(r):
    # automazione Automazione VMC Master > 11 choose 19
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})


async def s0138(r):
    # automazione Automazione VMC Master > 11 choose 20
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0562)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0139(r):
    # automazione Automazione VMC Master > 11 choose 21
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})


async def s0140(r):
    # automazione Automazione VMC Master > 11 choose 22
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0563)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0141(r):
    # automazione Automazione VMC Master > 11 choose 23
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi_grafici')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0142(r):
    # automazione Automazione VMC Master > 11 choose 24
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0564)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0143(r):
    # automazione Automazione VMC Master > 11 choose 25
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})


async def s0144(r):
    # automazione Automazione VMC Master > 11 choose 26
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0145)
    r.verifica()
    if r.prova((k0176, )):
        await r.sotto(s0146)
    else:
        await r.sotto(s0152)


async def s0145(r):
    # automazione Automazione VMC Master > 11 choose 26 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0146(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then
    c, V = r.c, r.V
    r.variabili({'ripartenza_vmc': Modello(M.m0566)}, alias="Velocità 1 letta durante l'allerta subito dopo una lettura fallita, con un'altra velocità letta prima, senza una Velocità 1 scelta dall'utente e con la velocità di prima già memorizzata dall'allerta: non è una velocità scelta durante l'allerta. Vale come un Black-Out: la VMC torna a Velocità 0 e la memoria del PdR resta (a fine allerta torna la velocità memorizzata) [Foglio Logiche A23 ultimo capoverso, F6]")
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0147, (k0174, ))
    r.verifica()
    if r.prova((k0175, )):
        await r.sotto(s0150)
    else:
        await r.sotto(s0151)


async def s0147(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    r.verifica()
    if r.prova((k0173, )):
        await r.sotto(s0148)
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0149)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0148(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then > 2 repeat > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0149(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0150(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0151(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 then > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0152(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias='Memoria Inquinanti/PdR senza Inquinanti in corso -> spenta la memoria, si arresta la VMC come nel ramo principale (correzione O3)')
    r.verifica()
    await r.ripeti_finche(s0153, (k0174, ))
    r.verifica()
    if r.prova((k0175, )):
        await r.sotto(s0155)
    else:
        await r.sotto(s0156)


async def s0153(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 else > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0154)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0154(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 else > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0155(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 else > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0156(r):
    # automazione Automazione VMC Master > 11 choose 26 > 1 else > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0157(r):
    # automazione Automazione VMC Master > 11 choose 27
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0179, )):
        await r.sotto(s0158)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0159)


async def s0158(r):
    # automazione Automazione VMC Master > 11 choose 27 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0159(r):
    # automazione Automazione VMC Master > 11 choose 27 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0160, (k0180, ))
    r.verifica()
    if r.prova((k0181, )):
        await r.sotto(s0162)
    else:
        await r.sotto(s0163)


async def s0160(r):
    # automazione Automazione VMC Master > 11 choose 27 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0161)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0161(r):
    # automazione Automazione VMC Master > 11 choose 27 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0162(r):
    # automazione Automazione VMC Master > 11 choose 27 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0163(r):
    # automazione Automazione VMC Master > 11 choose 27 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0164(r):
    # automazione Automazione VMC Master > 11 choose 28
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0165)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0166)


async def s0165(r):
    # automazione Automazione VMC Master > 11 choose 28 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0166(r):
    # automazione Automazione VMC Master > 11 choose 28 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0167, (k0185, ))
    r.verifica()
    if r.prova((k0186, )):
        await r.sotto(s0169)
    else:
        await r.sotto(s0170)


async def s0167(r):
    # automazione Automazione VMC Master > 11 choose 28 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0168)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0168(r):
    # automazione Automazione VMC Master > 11 choose 28 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0169(r):
    # automazione Automazione VMC Master > 11 choose 28 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0170(r):
    # automazione Automazione VMC Master > 11 choose 28 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0171(r):
    # automazione Automazione VMC Master > 11 choose 29
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0189, )):
        await r.sotto(s0172)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0173)


async def s0172(r):
    # automazione Automazione VMC Master > 11 choose 29 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0173(r):
    # automazione Automazione VMC Master > 11 choose 29 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0174, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s0176)
    else:
        await r.sotto(s0177)


async def s0174(r):
    # automazione Automazione VMC Master > 11 choose 29 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0175)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0175(r):
    # automazione Automazione VMC Master > 11 choose 29 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0176(r):
    # automazione Automazione VMC Master > 11 choose 29 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0177(r):
    # automazione Automazione VMC Master > 11 choose 29 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0178(r):
    # automazione Automazione VMC Master > 11 choose 30
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0179)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0180)


async def s0179(r):
    # automazione Automazione VMC Master > 11 choose 30 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0180(r):
    # automazione Automazione VMC Master > 11 choose 30 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0181, (k0195, ))
    r.verifica()
    if r.prova((k0196, )):
        await r.sotto(s0183)
    else:
        await r.sotto(s0184)


async def s0181(r):
    # automazione Automazione VMC Master > 11 choose 30 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0182)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0182(r):
    # automazione Automazione VMC Master > 11 choose 30 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0183(r):
    # automazione Automazione VMC Master > 11 choose 30 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0184(r):
    # automazione Automazione VMC Master > 11 choose 30 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0185(r):
    # automazione Automazione VMC Master > 11 choose 31
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0186)


async def s0186(r):
    # automazione Automazione VMC Master > 11 choose 31 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0187, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0189)
    else:
        await r.sotto(s0190)


async def s0187(r):
    # automazione Automazione VMC Master > 11 choose 31 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0188)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0188(r):
    # automazione Automazione VMC Master > 11 choose 31 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0189(r):
    # automazione Automazione VMC Master > 11 choose 31 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0190(r):
    # automazione Automazione VMC Master > 11 choose 31 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0191(r):
    # automazione Automazione VMC Master > 11 choose 32
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0203, )):
        await r.sotto(s0192)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0193)


async def s0192(r):
    # automazione Automazione VMC Master > 11 choose 32 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0193(r):
    # automazione Automazione VMC Master > 11 choose 32 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0, e salvo la scelta della Velocità 0, la velocità dell'allerta, che non cambia nulla, e la VMC deve arrivarci anche se una scelta dall'App Air Guard o dal telecomando della VMC fatta subito dopo la riporta, prima di una lettura, alla velocità letta prima) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0194, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0196)
    else:
        await r.sotto(s0197)


async def s0194(r):
    # automazione Automazione VMC Master > 11 choose 32 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0195)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0195(r):
    # automazione Automazione VMC Master > 11 choose 32 > 1 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0196(r):
    # automazione Automazione VMC Master > 11 choose 32 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0197(r):
    # automazione Automazione VMC Master > 11 choose 32 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0198(r):
    # automazione Automazione VMC Master > 11 choose 33
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0213, )):
        await r.sotto(s0199)


async def s0199(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0210, )):
        await r.sotto(s0200)
    elif r.prova((k0211, )):
        await r.sotto(s0205)
    elif r.prova((k0212, )):
        await r.sotto(s0210)


async def s0200(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0201, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0203)
    else:
        await r.sotto(s0204)


async def s0201(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0202)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0202(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 0 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0203(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0204(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0205(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0206, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0208)
    else:
        await r.sotto(s0209)


async def s0206(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0207)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0207(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 1 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0208(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0209(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0210(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0211, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0213)
    else:
        await r.sotto(s0214)


async def s0211(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0212)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0212(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 2 > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0213(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0214(r):
    # automazione Automazione VMC Master > 11 choose 33 > 0 then > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0215(r):
    # automazione Automazione VMC Master > 11 choose 34
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0216)


async def s0216(r):
    # automazione Automazione VMC Master > 11 choose 34 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0217, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0219)
    else:
        await r.sotto(s0220)


async def s0217(r):
    # automazione Automazione VMC Master > 11 choose 34 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0218)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0218(r):
    # automazione Automazione VMC Master > 11 choose 34 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0219(r):
    # automazione Automazione VMC Master > 11 choose 34 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0604)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0220(r):
    # automazione Automazione VMC Master > 11 choose 34 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0221(r):
    # automazione Automazione VMC Master > 11 choose 35
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0222)


async def s0222(r):
    # automazione Automazione VMC Master > 11 choose 35 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0223, (k0218, ))
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s0225)
    else:
        await r.sotto(s0226)


async def s0223(r):
    # automazione Automazione VMC Master > 11 choose 35 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0224)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0224(r):
    # automazione Automazione VMC Master > 11 choose 35 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0225(r):
    # automazione Automazione VMC Master > 11 choose 35 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0607)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0226(r):
    # automazione Automazione VMC Master > 11 choose 35 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0227(r):
    # automazione Automazione VMC Master > 11 choose 36
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0228)


async def s0228(r):
    # automazione Automazione VMC Master > 11 choose 36 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0229, (k0221, ))
    r.verifica()
    if r.prova((k0222, )):
        await r.sotto(s0231)
    else:
        await r.sotto(s0232)


async def s0229(r):
    # automazione Automazione VMC Master > 11 choose 36 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0230)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0230(r):
    # automazione Automazione VMC Master > 11 choose 36 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0231(r):
    # automazione Automazione VMC Master > 11 choose 36 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0610)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0232(r):
    # automazione Automazione VMC Master > 11 choose 36 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0233(r):
    # automazione Automazione VMC Master > 11 choose 37
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0234)


async def s0234(r):
    # automazione Automazione VMC Master > 11 choose 37 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0235, (k0224, ))
    r.verifica()
    if r.prova((k0225, )):
        await r.sotto(s0237)
    else:
        await r.sotto(s0238)


async def s0235(r):
    # automazione Automazione VMC Master > 11 choose 37 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0236)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0236(r):
    # automazione Automazione VMC Master > 11 choose 37 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0237(r):
    # automazione Automazione VMC Master > 11 choose 37 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0613)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0238(r):
    # automazione Automazione VMC Master > 11 choose 37 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0239(r):
    # automazione Automazione VMC Master > 11 choose 38
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s0240)
    elif r.prova((k0228, )):
        await r.sotto(s0245)
    elif r.prova((k0231, )):
        await r.sotto(s0250)
    elif r.prova((k0232, )):
        await r.sotto(s0255)
    elif r.prova((k0233, )):
        await r.sotto(s0260)


async def s0240(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0241, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0243)
    else:
        await r.sotto(s0244)


async def s0241(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0242)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0242(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 0 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0243(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0244(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0245(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0246, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0248)
    else:
        await r.sotto(s0249)


async def s0246(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0247)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0247(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 1 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0248(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0249(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0250(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0251, (k0229, ))
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0253)
    else:
        await r.sotto(s0254)


async def s0251(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0252)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0252(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 2 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0253(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0618)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0254(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0255(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0256, (k0229, ))
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0258)
    else:
        await r.sotto(s0259)


async def s0256(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0257)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0257(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 3 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0258(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0618)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0259(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0260(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0261, (k0229, ))
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0263)
    else:
        await r.sotto(s0264)


async def s0261(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 4 > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0262)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0262(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 4 > 1 repeat > 6 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0263(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0618)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0264(r):
    # automazione Automazione VMC Master > 11 choose 38 > 0 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0265(r):
    # automazione Automazione VMC Master > 11 choose 39
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0266)


async def s0266(r):
    # automazione Automazione VMC Master > 11 choose 39 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0267, (k0235, ))
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0269)
    else:
        await r.sotto(s0270)


async def s0267(r):
    # automazione Automazione VMC Master > 11 choose 39 > 0 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0268)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0268(r):
    # automazione Automazione VMC Master > 11 choose 39 > 0 then > 1 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0269(r):
    # automazione Automazione VMC Master > 11 choose 39 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0624)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0270(r):
    # automazione Automazione VMC Master > 11 choose 39 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0271(r):
    # automazione Automazione VMC Master > 11 choose 40
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0272(r):
    # automazione Automazione VMC Master > 11 choose 41
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0240, )):
        await r.sotto(s0273)
    r.verifica()
    await r.ripeti_finche(s0274, (k0241, ))
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0276)
    else:
        await r.sotto(s0277)
    r.verifica()
    if r.prova((k0243, )):
        await r.sotto(s0278)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0273(r):
    # automazione Automazione VMC Master > 11 choose 41 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0274(r):
    # automazione Automazione VMC Master > 11 choose 41 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0275)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0275(r):
    # automazione Automazione VMC Master > 11 choose 41 > 2 repeat > 2 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0276(r):
    # automazione Automazione VMC Master > 11 choose 41 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0277(r):
    # automazione Automazione VMC Master > 11 choose 41 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0278(r):
    # automazione Automazione VMC Master > 11 choose 41 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0279(r):
    # automazione Automazione VMC Master > 11 choose 42
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})
    r.verifica()
    if r.prova((k0245, )):
        await r.sotto(s0280)


async def s0280(r):
    # automazione Automazione VMC Master > 11 choose 42 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0281, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0283)
    else:
        await r.sotto(s0284)


async def s0281(r):
    # automazione Automazione VMC Master > 11 choose 42 > 1 then > 1 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0282)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0282(r):
    # automazione Automazione VMC Master > 11 choose 42 > 1 then > 1 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0283(r):
    # automazione Automazione VMC Master > 11 choose 42 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0284(r):
    # automazione Automazione VMC Master > 11 choose 42 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0285(r):
    # automazione Automazione VMC Master > 11 choose 43
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s0286)
    r.verifica()
    await r.ripeti_finche(s0287, (k0241, ))
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0289)
    else:
        await r.sotto(s0290)
    r.verifica()
    if r.prova((k0243, )):
        await r.sotto(s0291)


async def s0286(r):
    # automazione Automazione VMC Master > 11 choose 43 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0287(r):
    # automazione Automazione VMC Master > 11 choose 43 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0288)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0288(r):
    # automazione Automazione VMC Master > 11 choose 43 > 2 repeat > 4 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0289(r):
    # automazione Automazione VMC Master > 11 choose 43 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0569)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0290(r):
    # automazione Automazione VMC Master > 11 choose 43 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0291(r):
    # automazione Automazione VMC Master > 11 choose 43 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0292(r):
    # automazione Automazione VMC Master > 11 choose 44
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s0293)
    r.verifica()
    await r.ripeti_finche(s0294, (k0208, ))
    r.verifica()
    if r.prova((k0209, )):
        await r.sotto(s0296)
    else:
        await r.sotto(s0297)
    r.verifica()
    if r.prova((k0249, )):
        await r.sotto(s0298)


async def s0293(r):
    # automazione Automazione VMC Master > 11 choose 44 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0294(r):
    # automazione Automazione VMC Master > 11 choose 44 > 2 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0295)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})


async def s0295(r):
    # automazione Automazione VMC Master > 11 choose 44 > 2 repeat > 3 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")


async def s0296(r):
    # automazione Automazione VMC Master > 11 choose 44 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0597)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0297(r):
    # automazione Automazione VMC Master > 11 choose 44 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0298(r):
    # automazione Automazione VMC Master > 11 choose 44 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0299(r):
    # automazione Automazione VMC Master > 11 choose 45
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0300, (k0251, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0384)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0252, )):
        await r.sotto(s0301)
    r.verifica()
    await r.ripeti_finche(s0302, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0304)
    else:
        await r.sotto(s0305)
    r.verifica()
    if r.prova((k0253, )):
        await r.sotto(s0306)


async def s0300(r):
    # automazione Automazione VMC Master > 11 choose 45 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0301(r):
    # automazione Automazione VMC Master > 11 choose 45 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0302(r):
    # automazione Automazione VMC Master > 11 choose 45 > 3 repeat
    c, V = r.c, r.V
    r.variabili({'ora_invio_comando': Modello(M.m0474), 'esito_invio_comando': {}}, alias="Memorizza l'ora dell'invio del comando (dopo la rilettura si aspetta solo il tempo che manca a 4,05 Secondi dall'invio, così il comando si ripete ogni 4-5 Secondi anche se la VMC non risponde o la sua velocità non si legge) [Foglio Logiche A27]")
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {}, None, risposta='esito_invio_comando')
    r.verifica()
    if r.prova((k0089, )):
        await r.sotto(s0303)
    await r.pausa({'hours': 0, 'minutes': 0, 'seconds': Modello(M.m0481), 'milliseconds': 0})
