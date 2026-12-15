"""Automazioni e script del package, tradotti in Python (parte 2 di 8).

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
    k0068, k0069, k0070, k0071, k0072, k0073, k0074, k0075, k0076, k0078,
    k0080, k0081, k0086, k0087, k0088, k0089, k0090, k0092, k0093, k0094,
    k0095, k0096, k0097, k0098, k0099, k0100, k0101, k0102, k0103, k0104,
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
    k0255, k0256, k0257, k0258, k0259, k0260, k0261, k0262, k0263, k0264,
    k0265, k0266, k0267, k0269, k0272, k0273, k0274, k0275, k0276, k0277,
    k0282, k0283, k0284, k0287, k0289, k0290, k0292, k0294, k0300, k0301,
    k0303, k0304, k0305, k0309, k0313, k0315, k0316, k0317, k0320, k0321,
    k0324, k0348, k0349, k0350, k0352, k0353, k0354, k0355, k0356, k0357,
    k0358, k0359, k0360, k0361, k0362, k0363, k0364, k0370, k0371, k0376,
    k0378, k0379, k0381, k0387, k0391, k0392, k0395, k0396, k0397, k0398,
    k0400, k0401, k0402, k0403, k0405, k0406, k0407, k0408, k0410, k0411,
    k0412, k0413, k0415, k0416, k0417, k0418, k0420, k0421, k0422, k0423,
    k0425, k0426, k0427, k0428, k0429, k0430, k0431, k0432, k0433, k0458,
    k0476, k0514, k0522, k0524, k0526, k0528, k0530, k0532, k0535, k0577,
    k0597, k0600, k0601, k0602, k0605, k0608, k0609, k0610, k0611, k0612,
    k0613, k0614, k0615, k0616, k0617, k0618, k0619, k0620, k0621, k0622,
    k0623, k0624, k0625, k0626, k0627, k0628, k0629, k0630, k0631, k0632,
    k0633, k0634, k0635, k0636, k0637, k0638, k0639, k0640, k0643, k0644,
    k0645, k0646, k0647, k0648, k0649, k0650, k0651, k0670, k0672, k0698,
    k0702, k0706, k0707, k0708, k0709, k0710, k0711, k0713, k0756,
)
from .motore_03 import (
    s0357, s0358, s0359, s0360, s0362, s0364, s0371, s0378, s0385, s0386,
    s0393, s0397, s0404, s0408, s0414, s0420, s0426, s0432, s0441, s0450,
    s0459, s0468, s0475, s0481, s0487, s0490, s0498, s0499, s0502, s0527,
    s0528, s0529, s0532, s0537, s0538, s0543, s0544, s0549, s0550, s0555,
    s0556, s0561, s0562, s0567, s0568, s0585, s0586, s0591, s0596, s0607,
    s0611, s0612, s0617, s0618, s0623, s0624, s0629, s0630, s0635, s0636,
    s0641, s0642, s0647, s0648, s0653, s0654, s0659, s0660, s0665, s0666,
    s0671, s0672, s0677, s0678, s0683,
)
from .motore_04 import (
    s0684, s0689, s0690, s0695, s0696, s0697, s0698, s0699, s0700, s0762,
    s0829, s0911, s0920, s0922, s0924, s0926, s0928, s0930, s0946,
)
from .motore_05 import (
    s1024, s1084, s1087, s1091, s1095, s1104, s1113, s1114, s1115, s1116,
    s1117, s1118, s1119, s1120, s1121, s1122, s1124, s1125, s1126, s1127,
    s1128, s1129, s1130, s1131, s1132, s1133, s1134, s1135, s1136, s1137,
    s1138, s1139, s1140, s1141, s1142, s1143, s1144, s1145, s1146, s1147,
    s1184, s1187, s1223, s1228, s1234, s1238, s1242, s1246, s1250, s1254,
    s1258,
)
from .motore_06 import (
    s1294,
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
    r.verifica()
    if r.prova((k0061, )):
        await r.sotto(s0067)
    r.variabili({'in_viaggio': Modello(M.m0380), 'pari_alla_scelta': Modello(M.m0381), 'invio_in_viaggio': Modello(M.m0382)}, alias="Comandi in viaggio al momento della scelta (calcolati di nuovo dopo l'attesa se all'avvio non ce n'erano)")
    if not r.passo_condizione(k0062, "Nessun comando dell'automazione con un'altra velocità in viaggio al momento della scelta -> niente da rimandare"):
        return
    if not r.passo_condizione(k0063, "Velocità dell'allerta (Velocità 1 del Δ Temp., Velocità 0 del Lim. Δ Punto di Rugiada) scelta nell'attesa della fine allerta -> niente da rimandare: la scelta non cambia nulla e decide il ripristino di fine allerta, che tiene la velocità scelta durante l'allerta e non ancora memorizzata [Foglio Logiche D6, E6, F6]"):
        return
    r.verifica()
    await r.ripeti_finche(s0068, (k0064, ))
    r.variabili({'nuovi_in_viaggio': Modello(M.m0386)}, alias="Comandi in viaggio mandati di nuovo dopo la scelta che alla fine dell'attesa sono una decisione nuova dell'automazione: lo restano anche se poi il loro ciclo di conferma li ripete con la VMC già alla loro velocità")
    r.verifica()
    await r.ripeti_mentre(s0069, (k0065, ))
    r.variabili({'nuovi': Modello(M.m0388), 'comandi_alla_decisione': Modello(M.m0389), 'attesi': Modello(M.m0390), 'ultimo': Modello(M.m0391), 'chiave': Modello(M.m0392), 'allerta_ora': Modello(M.m0393), 'memoria_ora': Modello(M.m0394), 'segna_subito': Modello(M.m0395)})
    if not r.passo_condizione(k0066, "Comando in viaggio arrivato e nessuna velocità nuova mandata dall'automazione dopo la scelta; o velocità nuova di un'allerta che impone la velocità, in corso, che non ha memorizzato la scelta (la scelta si segna per l'allerta, senza rileggere la VMC); o velocità nuova arrivata, senza allerte in corso, dopo un'allerta con una velocità memorizzata da ripristinare al momento della scelta (il ripristino di fine allerta: la scelta, non memorizzata, si rimanda) [Foglio Logiche A27 N.B., C6, D6, F6]"):
        return
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura della velocità')
    await r.attendi(M.m0397, timeout=timedelta(days=0, seconds=2, microseconds=0))
    if not r.passo_condizione(k0067, "La VMC è tornata alla velocità del comando in viaggio o nuovo (la scelta è stata cancellata), o la scelta si segna per l'allerta iniziata dopo la scelta; la VMC è ON-Line e senza Black-Out"):
        return
    r.variabili({'allerta': Modello(M.m0399), 'memoria': Modello(M.m0400)})
    r.verifica()
    if r.prova((k0072, )):
        await r.sotto(s0070)
    if not r.passo_condizione(k0073, "Nessuna di queste allerte in corso con la VMC alla sua velocità, o allerta finita prima di memorizzare la scelta -> la scelta si rimanda; scelta memorizzata dall'allerta, allerta ancora in corso o Congelamento in corso (Δ Temp. in corso, con il Lim. Δ PdR segnato) -> niente da rimandare"):
        return
    r.variabili({'inizio': Modello(M.m0372), 'contemporanei': Modello(M.m0412)})
    r.verifica()
    await r.ripeti_finche(s0075, (k0076, ))


async def s0067(r):
    # automazione VMC Master - Rimando della Scelta > 0 then
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0068(r):
    # automazione VMC Master - Rimando della Scelta > 4 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0069(r):
    # automazione VMC Master - Rimando della Scelta > 6 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0070(r):
    # automazione VMC Master - Rimando della Scelta > 13 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0401)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0071, (k0068, ))
    r.variabili({'superiore': Modello(M.m0403), 'memoria_superiore': Modello(M.m0404)})
    r.verifica()
    if r.prova((k0070, )):
        await r.sotto(s0072)
    r.verifica()
    if r.prova((k0071, )):
        await r.sotto(s0074)


async def s0071(r):
    # automazione VMC Master - Rimando della Scelta > 13 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0072(r):
    # automazione VMC Master - Rimando della Scelta > 13 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0405)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})
    r.verifica()
    await r.ripeti_finche(s0073, (k0069, ))


async def s0073(r):
    # automazione VMC Master - Rimando della Scelta > 13 then > 3 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0074(r):
    # automazione VMC Master - Rimando della Scelta > 13 then > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0408)}, {'entity_id': [c.N('input_text.vmc_master_ultima_scelta_utente')]})


async def s0075(r):
    # automazione VMC Master - Rimando della Scelta > 16 repeat
    c, V = r.c, r.V
    await r.servizio(Modello(M.m0413))
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    r.variabili({'contemporanei': Modello(M.m0414)}, alias="Comandi dell'automazione con un'altra velocità annotati dopo la decisione del Rimando e fino a 1 secondo dopo il primo rimando, con un'allerta che impone la velocità memorizzata alla scelta: mandati nello stesso istante del primo rimando senza vederlo (il Registro annota un comando dopo il suo invio), come il ripristino di fine allerta")
    r.verifica()
    if r.prova((k0075, )):
        await r.sotto(s0076)
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0076(r):
    # automazione VMC Master - Rimando della Scelta > 16 repeat > 3 then
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0077, (k0074, ))


async def s0077(r):
    # automazione VMC Master - Rimando della Scelta > 16 repeat > 3 then > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))


async def s0078(r):
    # automazione VMC Master - Letture Ravvicinate
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_mentre(s0079, (k0078, ))


async def s0079(r):
    # automazione VMC Master - Letture Ravvicinate > 0 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0080(r):
    # automazione VMC Master - Ripartenza della VMC
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0080, )):
        await r.sotto(s0081)
    elif r.prova((k0081, )):
        await r.sotto(s0082)


async def s0081(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_calendario_black_out')]})


async def s0082(r):
    # automazione VMC Master - Ripartenza della VMC > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0428)})


async def s0083(r):
    # automazione VMC Master - Esclusività Finestre Opzioni
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0086, k0087, )):
        await r.sotto(s0084)
    elif r.prova((k0088, k0087, )):
        await r.sotto(s0085)
    elif r.prova((k0089, k0087, )):
        await r.sotto(s0086)
    elif r.prova((k0090, k0087, )):
        await r.sotto(s0087)


async def s0084(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0439)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0085(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0441)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0086(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0442)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0087(r):
    # automazione VMC Master - Esclusività Finestre Opzioni > 0 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0443)}, alias="Chiude solo le finestre aperte prima di questo evento [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0088(r):
    # automazione VMC Master - Inizializza Tempi di Attesa
    c, V = r.c, r.V
    await r.servizio(c.N('script.vmc_master_ripristina_tempi_attesa'))


async def s0089(r):
    # automazione Automazione VMC Master
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0093, )):
        await r.sotto(s0090)
    if not r.passo_condizione(k0094, "Evento ancora valido [MODALITA' QUEUED: GLI EVENTI SI ESEGUONO UNO ALLA VOLTA, IN ORDINE; UN TRIGGER TEMPLATE SI ESEGUE SOLO SE LA SUA CONDIZIONE E' ANCORA VERA QUANDO ARRIVA IL SUO TURNO, COME SE FOSSE APPENA SCATTATO] [OGNI CONDIZIONE E' LA COPIA 1:1 DEL value_template DEL TRIGGER CON LO STESSO id: SE SI MODIFICA UN TRIGGER VA MODIFICATA ANCHE LA SUA COPIA QUI]"):
        return
    r.verifica()
    if r.prova((k0097, )):
        await r.sotto(s0092)
    r.verifica()
    if r.prova((k0102, )):
        await r.sotto(s0095)
    r.verifica()
    if r.prova((k0103, k0104, )):
        await r.sotto(s0101)
    elif r.prova((k0105, k0106, )):
        await r.sotto(s0102)
    elif r.prova((k0107, k0108, )):
        await r.sotto(s0103)
    elif r.prova((k0109, k0110, )):
        await r.sotto(s0104)
    elif r.prova((k0111, k0112, )):
        await r.sotto(s0105)
    elif r.prova((k0113, k0114, )):
        await r.sotto(s0106)
    elif r.prova((k0115, k0116, )):
        await r.sotto(s0107)
    elif r.prova((k0117, k0118, )):
        await r.sotto(s0108)
    elif r.prova((k0119, k0120, )):
        await r.sotto(s0109)
    elif r.prova((k0121, k0122, )):
        await r.sotto(s0110)
    elif r.prova((k0123, k0124, )):
        await r.sotto(s0111)
    elif r.prova((k0125, k0126, )):
        await r.sotto(s0112)
    elif r.prova((k0127, k0128, )):
        await r.sotto(s0113)
    elif r.prova((k0129, k0130, )):
        await r.sotto(s0114)
    elif r.prova((k0131, k0132, )):
        await r.sotto(s0115)
    elif r.prova((k0133, k0134, )):
        await r.sotto(s0116)
    elif r.prova((k0135, k0136, )):
        await r.sotto(s0117)
    elif r.prova((k0137, k0138, )):
        await r.sotto(s0118)
    elif r.prova((k0139, k0140, )):
        await r.sotto(s0119)
    elif r.prova((k0141, k0142, )):
        await r.sotto(s0120)
    elif r.prova((k0143, k0144, )):
        await r.sotto(s0121)
    elif r.prova((k0145, k0146, )):
        await r.sotto(s0122)
    elif r.prova((k0147, k0148, )):
        await r.sotto(s0123)
    elif r.prova((k0149, k0150, )):
        await r.sotto(s0124)
    elif r.prova((k0151, k0152, )):
        await r.sotto(s0125)
    elif r.prova((k0153, k0154, )):
        await r.sotto(s0126)
    elif r.prova((k0159, )):
        await r.sotto(s0127)
    elif r.prova((k0163, )):
        await r.sotto(s0137)
    elif r.prova((k0167, )):
        await r.sotto(s0143)
    elif r.prova((k0171, )):
        await r.sotto(s0149)
    elif r.prova((k0175, )):
        await r.sotto(s0155)
    elif r.prova((k0178, )):
        await r.sotto(s0161)
    elif r.prova((k0182, )):
        await r.sotto(s0166)
    elif r.prova((k0189, )):
        await r.sotto(s0172)
    elif r.prova((k0192, )):
        await r.sotto(s0186)
    elif r.prova((k0195, )):
        await r.sotto(s0191)
    elif r.prova((k0198, )):
        await r.sotto(s0196)
    elif r.prova((k0201, )):
        await r.sotto(s0201)
    elif r.prova((k0209, )):
        await r.sotto(s0206)
    elif r.prova((k0212, )):
        await r.sotto(s0227)
    elif r.prova((k0213, )):
        await r.sotto(s0232)
    elif r.prova((k0218, )):
        await r.sotto(s0233)
    elif r.prova((k0220, )):
        await r.sotto(s0239)
    elif r.prova((k0222, )):
        await r.sotto(s0244)
    elif r.prova((k0225, )):
        await r.sotto(s0250)
    elif r.prova((k0229, )):
        await r.sotto(s0257)
    elif r.prova((k0232, )):
        await r.sotto(s0265)
    elif r.prova((k0235, )):
        await r.sotto(s0273)
    elif r.prova((k0238, )):
        await r.sotto(s0281)
    elif r.prova((k0246, )):
        await r.sotto(s0289)
    elif r.prova((k0249, )):
        await r.sotto(s0300)
    elif r.prova((k0251, )):
        await r.sotto(s0308)
    elif r.prova((k0253, )):
        await r.sotto(s0310)
    elif r.prova((k0255, )):
        await r.sotto(s0317)
    elif r.prova((k0257, )):
        await r.sotto(s0324)
    elif r.prova((k0259, )):
        await r.sotto(s0331)
    elif r.prova((k0267, )):
        await r.sotto(s0338)
    elif r.prova((k0269, )):
        await r.sotto(s0364)
    elif r.prova((k0272, k0273, )):
        await r.sotto(s0371)
    elif r.prova((k0272, k0274, k0275, )):
        await r.sotto(s0378)
    elif r.prova((k0276, k0277, )):
        await r.sotto(s0385)
    elif r.prova((k0282, )):
        await r.sotto(s0386)
    elif r.prova((k0283, )):
        await r.sotto(s0393)
    elif r.prova((k0284, )):
        await r.sotto(s0397)
    elif r.prova((k0287, )):
        await r.sotto(s0404)
    elif r.prova((k0289, )):
        await r.sotto(s0408)
    elif r.prova((k0290, )):
        await r.sotto(s0414)
    elif r.prova((k0292, )):
        await r.sotto(s0420)
    elif r.prova((k0294, )):
        await r.sotto(s0426)
    elif r.prova((k0300, )):
        await r.sotto(s0432)
    elif r.prova((k0301, )):
        await r.sotto(s0441)
    elif r.prova((k0303, )):
        await r.sotto(s0450)
    elif r.prova((k0304, )):
        await r.sotto(s0459)
    elif r.prova((k0305, )):
        await r.sotto(s0468)
    elif r.prova((k0309, )):
        await r.sotto(s0475)
    elif r.prova((k0313, )):
        await r.sotto(s0481)
    elif r.prova((k0315, k0316, k0317, )):
        await r.sotto(s0487)
    elif r.prova((k0315, k0316, k0320, )):
        await r.sotto(s0490)
    elif r.prova((k0321, )):
        await r.sotto(s0498)
    elif r.prova((k0324, )):
        await r.sotto(s0499)
    elif r.prova((k0348, )):
        await r.sotto(s0502)
    elif r.prova((k0349, )):
        await r.sotto(s0527)
    elif r.prova((k0350, )):
        await r.sotto(s0528)
    elif r.prova((k0352, )):
        await r.sotto(s0529)
    elif r.prova((k0353, )):
        await r.sotto(s0532)
    elif r.prova((k0354, )):
        await r.sotto(s0537)
    elif r.prova((k0355, )):
        await r.sotto(s0538)
    elif r.prova((k0356, )):
        await r.sotto(s0543)
    elif r.prova((k0357, )):
        await r.sotto(s0544)
    elif r.prova((k0358, )):
        await r.sotto(s0549)
    elif r.prova((k0359, )):
        await r.sotto(s0550)
    elif r.prova((k0360, )):
        await r.sotto(s0555)
    elif r.prova((k0361, )):
        await r.sotto(s0556)
    elif r.prova((k0362, )):
        await r.sotto(s0561)
    elif r.prova((k0363, )):
        await r.sotto(s0562)
    elif r.prova((k0364, )):
        await r.sotto(s0567)
    elif r.prova((k0370, )):
        await r.sotto(s0568)
    elif r.prova((k0371, )):
        await r.sotto(s0585)
    elif r.prova((k0376, )):
        await r.sotto(s0586)
    elif r.prova((k0378, k0379, )):
        await r.sotto(s0591)
    elif r.prova((k0387, )):
        await r.sotto(s0596)
    elif r.prova((k0391, )):
        await r.sotto(s0607)
    elif r.prova((k0392, k0381, )):
        await r.sotto(s0611)
    elif r.prova((k0395, k0381, )):
        await r.sotto(s0612)
    elif r.prova((k0396, k0381, )):
        await r.sotto(s0617)
    elif r.prova((k0397, k0381, )):
        await r.sotto(s0618)
    elif r.prova((k0398, k0381, )):
        await r.sotto(s0623)
    elif r.prova((k0400, k0381, )):
        await r.sotto(s0624)
    elif r.prova((k0401, k0381, )):
        await r.sotto(s0629)
    elif r.prova((k0402, k0381, )):
        await r.sotto(s0630)
    elif r.prova((k0403, k0381, )):
        await r.sotto(s0635)
    elif r.prova((k0405, k0381, )):
        await r.sotto(s0636)
    elif r.prova((k0406, k0381, )):
        await r.sotto(s0641)
    elif r.prova((k0407, k0381, )):
        await r.sotto(s0642)
    elif r.prova((k0408, k0381, )):
        await r.sotto(s0647)
    elif r.prova((k0410, k0381, )):
        await r.sotto(s0648)
    elif r.prova((k0411, k0381, )):
        await r.sotto(s0653)
    elif r.prova((k0412, k0381, )):
        await r.sotto(s0654)
    elif r.prova((k0413, k0381, )):
        await r.sotto(s0659)
    elif r.prova((k0415, k0381, )):
        await r.sotto(s0660)
    elif r.prova((k0416, k0381, )):
        await r.sotto(s0665)
    elif r.prova((k0417, k0381, )):
        await r.sotto(s0666)
    elif r.prova((k0418, k0381, )):
        await r.sotto(s0671)
    elif r.prova((k0420, k0381, )):
        await r.sotto(s0672)
    elif r.prova((k0421, k0381, )):
        await r.sotto(s0677)
    elif r.prova((k0422, k0381, )):
        await r.sotto(s0678)
    elif r.prova((k0423, k0381, )):
        await r.sotto(s0683)
    elif r.prova((k0425, k0381, )):
        await r.sotto(s0684)
    elif r.prova((k0426, k0381, )):
        await r.sotto(s0689)
    elif r.prova((k0427, k0381, )):
        await r.sotto(s0690)
    elif r.prova((k0428, k0429, )):
        await r.sotto(s0695)
    elif r.prova((k0430, )):
        await r.sotto(s0696)
    elif r.prova((k0431, )):
        await r.sotto(s0697)
    elif r.prova((k0432, )):
        await r.sotto(s0698)
    elif r.prova((k0433, )):
        await r.sotto(s0699)
    elif r.prova((k0458, )):
        await r.sotto(s0700)
    elif r.prova((k0476, )):
        await r.sotto(s0762)
    elif r.prova((k0514, )):
        await r.sotto(s0829)
    elif r.prova((k0522, )):
        await r.sotto(s0911)
    elif r.prova((k0524, )):
        await r.sotto(s0920)
    elif r.prova((k0526, )):
        await r.sotto(s0922)
    elif r.prova((k0528, )):
        await r.sotto(s0924)
    elif r.prova((k0530, )):
        await r.sotto(s0926)
    elif r.prova((k0532, )):
        await r.sotto(s0928)
    elif r.prova((k0535, )):
        await r.sotto(s0930)
    elif r.prova((k0577, )):
        await r.sotto(s0946)
    elif r.prova((k0597, )):
        await r.sotto(s1024)
    elif r.prova((k0600, )):
        await r.sotto(s1084)
    elif r.prova((k0601, )):
        await r.sotto(s1087)
    elif r.prova((k0602, )):
        await r.sotto(s1091)
    elif r.prova((k0605, )):
        await r.sotto(s1095)
    elif r.prova((k0608, )):
        await r.sotto(s1104)
    elif r.prova((k0609, )):
        await r.sotto(s1113)
    elif r.prova((k0610, )):
        await r.sotto(s1114)
    elif r.prova((k0611, )):
        await r.sotto(s1115)
    elif r.prova((k0612, )):
        await r.sotto(s1116)
    elif r.prova((k0613, )):
        await r.sotto(s1117)
    elif r.prova((k0614, )):
        await r.sotto(s1118)
    elif r.prova((k0615, )):
        await r.sotto(s1119)
    elif r.prova((k0616, )):
        await r.sotto(s1120)
    elif r.prova((k0617, )):
        await r.sotto(s1121)
    elif r.prova((k0618, )):
        await r.sotto(s1122)
    elif r.prova((k0619, k0620, )):
        await r.sotto(s1124)
    elif r.prova((k0621, k0622, )):
        await r.sotto(s1125)
    elif r.prova((k0623, k0624, )):
        await r.sotto(s1126)
    elif r.prova((k0625, k0626, )):
        await r.sotto(s1127)
    elif r.prova((k0627, k0628, )):
        await r.sotto(s1128)
    elif r.prova((k0629, k0630, )):
        await r.sotto(s1129)
    elif r.prova((k0631, k0632, )):
        await r.sotto(s1130)
    elif r.prova((k0633, )):
        await r.sotto(s1131)
    elif r.prova((k0634, )):
        await r.sotto(s1132)
    elif r.prova((k0635, )):
        await r.sotto(s1133)
    elif r.prova((k0636, )):
        await r.sotto(s1134)
    elif r.prova((k0637, )):
        await r.sotto(s1135)
    elif r.prova((k0638, )):
        await r.sotto(s1136)
    elif r.prova((k0639, k0640, )):
        await r.sotto(s1137)
    elif r.prova((k0643, )):
        await r.sotto(s1138)
    elif r.prova((k0644, )):
        await r.sotto(s1139)
    elif r.prova((k0645, )):
        await r.sotto(s1140)
    elif r.prova((k0646, )):
        await r.sotto(s1141)
    elif r.prova((k0647, )):
        await r.sotto(s1142)
    elif r.prova((k0648, )):
        await r.sotto(s1143)
    elif r.prova((k0649, )):
        await r.sotto(s1144)
    elif r.prova((k0650, )):
        await r.sotto(s1145)
    elif r.prova((k0651, )):
        await r.sotto(s1146)
    elif r.prova((k0670, )):
        await r.sotto(s1147)
    elif r.prova((k0672, )):
        await r.sotto(s1184)
    elif r.prova((k0698, )):
        await r.sotto(s1187)
    elif r.prova((k0702, )):
        await r.sotto(s1223)
    elif r.prova((k0706, )):
        await r.sotto(s1228)
    elif r.prova((k0707, )):
        await r.sotto(s1234)
    elif r.prova((k0708, )):
        await r.sotto(s1238)
    elif r.prova((k0709, )):
        await r.sotto(s1242)
    elif r.prova((k0710, )):
        await r.sotto(s1246)
    elif r.prova((k0711, )):
        await r.sotto(s1250)
    elif r.prova((k0713, )):
        await r.sotto(s1254)
    elif r.prova((k0756, )):
        await r.sotto(s1258)
    elif r.prova((k0097, )):
        await r.sotto(s1294)


async def s0090(r):
    # automazione Automazione VMC Master > 0 then
    c, V = r.c, r.V
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True, alias='Rilettura immediata della velocità')
    r.verifica()
    await r.ripeti_mentre(s0091, (k0092, ))
    await r.attendi(M.m0397, timeout=timedelta(days=0, seconds=2, microseconds=0), alias="Lettura nuova arrivata all'Ultima Lettura Valida (da cui dipende lo Status Ventilazione)")


async def s0091(r):
    # automazione Automazione VMC Master > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.pausa(timedelta(days=0, seconds=2, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, continua_se_errore=True)


async def s0092(r):
    # automazione Automazione VMC Master > 2 then
    c, V = r.c, r.V
    r.variabili({'scelta_prima_della_velocita_1': Modello(M.m0448)}, alias="Velocità 1 scelta dall'utente nell'attesa della fine allerta Δ Temp. (dopo la fine della condizione): la velocità in uso, o in viaggio verso la VMC, al momento della scelta (-1 = nessuna velocità scelta durante l'allerta da tenere)")
    r.verifica()
    if r.prova((k0096, )):
        await r.sotto(s0093)


async def s0093(r):
    # automazione Automazione VMC Master > 2 then > 1 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0095, )):
        await r.sotto(s0094)
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0450)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0451)})


async def s0094(r):
    # automazione Automazione VMC Master > 2 then > 1 then > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', None, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0095(r):
    # automazione Automazione VMC Master > 3 then
    c, V = r.c, r.V
    r.variabili({'velocita_tenuta': Modello(M.m0453), 'comando_tenuto': Modello(M.m0454)}, alias="Velocità in uso, o in viaggio verso la VMC, al momento della velocità dell'allerta scelta nell'attesa della fine (vuota: nessuna velocità scelta durante l'allerta da tenere, o la velocità del ripristino)")
    r.verifica()
    if r.prova((k0101, )):
        await r.sotto(s0096)


async def s0096(r):
    # automazione Automazione VMC Master > 3 then > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0097, (k0098, ))
    r.verifica()
    if r.prova((k0099, )):
        await r.sotto(s0098)
    else:
        await r.sotto(s0099)
    r.verifica()
    if r.prova((k0100, )):
        await r.sotto(s0100)


async def s0097(r):
    # automazione Automazione VMC Master > 3 then > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio(Modello(M.m0455), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0098(r):
    # automazione Automazione VMC Master > 3 then > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0457)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0099(r):
    # automazione Automazione VMC Master > 3 then > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0100(r):
    # automazione Automazione VMC Master > 3 then > 1 then > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', None, {'entity_id': Modello(M.m0459)})
    await r.servizio('input_boolean.turn_off', None, {'entity_id': Modello(M.m0460)})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta mantenuta (Black-Out)")


async def s0101(r):
    # automazione Automazione VMC Master > 4 choose 0
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0464)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0102(r):
    # automazione Automazione VMC Master > 4 choose 1
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_vmc')]})


async def s0103(r):
    # automazione Automazione VMC Master > 4 choose 2
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_monitoraggio_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0465)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0104(r):
    # automazione Automazione VMC Master > 4 choose 3
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0105(r):
    # automazione Automazione VMC Master > 4 choose 4
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0466)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0106(r):
    # automazione Automazione VMC Master > 4 choose 5
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]})


async def s0107(r):
    # automazione Automazione VMC Master > 4 choose 6
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0467)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0108(r):
    # automazione Automazione VMC Master > 4 choose 7
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra')]})


async def s0109(r):
    # automazione Automazione VMC Master > 4 choose 8
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0468)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0110(r):
    # automazione Automazione VMC Master > 4 choose 9
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni')]})


async def s0111(r):
    # automazione Automazione VMC Master > 4 choose 10
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0469)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0112(r):
    # automazione Automazione VMC Master > 4 choose 11
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_interruttore_calendario')]})


async def s0113(r):
    # automazione Automazione VMC Master > 4 choose 12
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_offset_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0470)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")
    await r.servizio('input_text.set_value', {'value': Modello(M.m0471)}, {'entity_id': [c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')]}, alias="Memorizza il contesto di questa corsa prima di aggiornare gli elenchi (restano i contesti delle ultime 9 corse partite aprendo la finestra Opzioni): il rilancio «Save Selected … Entity» resta senza avvisi solo quando l'elenco l'ha cambiato una di queste corse, anche se Invio Notifica si accende nello stesso contesto dell'apertura della finestra (Profilo Inizializzazione) o se la finestra si chiude o si riapre prima del rilancio (automazione occupata) [10.3.7]")
    await r.servizio('script.turn_on', {'variables': {'senza_avvisi': True}}, {'entity_id': [c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_temperatura_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_esterna'), c.N('script.vmc_master_aggiorna_elenco_entita_umidita_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_co2_interna'), c.N('script.vmc_master_aggiorna_elenco_entita_notifica_dispositivo'), c.N('script.vmc_master_aggiorna_elenco_entita_media_player')]}, alias="Aggiorna gli elenchi delle Entità selezionabili (Temperatura, Umidità, Anidride Carbonica, Dispositivo Mobile, Media Player) senza avvisi: gli avvisi «Aggiornare Manualmente l'Entità…», «Nessun cellulare…» e «Nessun media player…» compaiono solo con la VMC ON-Line e Invio Notifica acceso (quelli del Media Player con Invio Notifica Audio acceso), all'avvio di Home Assistant, con la VMC di nuovo ON-Line, accendendo Invio Notifica (per il Media Player anche Invio Notifica Audio), con Agg. Sensori e scegliendo la voce «Aggiorna Elenco…»; mai aprendo la finestra Opzioni, anche quando un elenco cambia")


async def s0114(r):
    # automazione Automazione VMC Master > 4 choose 13
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0115(r):
    # automazione Automazione VMC Master > 4 choose 14
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0472)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0116(r):
    # automazione Automazione VMC Master > 4 choose 15
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada')]})


async def s0117(r):
    # automazione Automazione VMC Master > 4 choose 16
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0473)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0118(r):
    # automazione Automazione VMC Master > 4 choose 17
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario_main')]})


async def s0119(r):
    # automazione Automazione VMC Master > 4 choose 18
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0474)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0120(r):
    # automazione Automazione VMC Master > 4 choose 19
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_calendario')]})


async def s0121(r):
    # automazione Automazione VMC Master > 4 choose 20
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0475)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0122(r):
    # automazione Automazione VMC Master > 4 choose 21
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling')]})


async def s0123(r):
    # automazione Automazione VMC Master > 4 choose 22
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0476)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0124(r):
    # automazione Automazione VMC Master > 4 choose 23
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_avvisi_grafici')]}, alias='Chiude le sue sotto-finestre, non la propria, già chiusa [b42: richiusa insieme alle altre arriverebbe un giro dopo la condizione e chiuderebbe la finestra se riaperta subito]')


async def s0125(r):
    # automazione Automazione VMC Master > 4 choose 24
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0477)}, alias="Chiude le altre finestre solo se sono state aperte prima di questa [b42: una finestra aperta dopo, mentre l'automazione era occupata, resta aperta e vince l'ultimo tocco]")


async def s0126(r):
    # automazione Automazione VMC Master > 4 choose 25
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_opzioni_lettura_sensori')]})


async def s0127(r):
    # automazione Automazione VMC Master > 4 choose 26
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0155, )):
        await r.sotto(s0128)
    r.verifica()
    if r.prova((k0158, )):
        await r.sotto(s0129)
    else:
        await r.sotto(s0133)


async def s0128(r):
    # automazione Automazione VMC Master > 4 choose 26 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0129(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0130, (k0156, ))
    r.verifica()
    if r.prova((k0157, )):
        await r.sotto(s0131)
    else:
        await r.sotto(s0132)


async def s0130(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0131(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0132(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0133(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 else
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')]})
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias='Memoria Inquinanti/PdR senza Inquinanti in corso -> spenta la memoria, si arresta la VMC come nel ramo principale (correzione O3)')
    r.verifica()
    await r.ripeti_finche(s0134, (k0156, ))
    r.verifica()
    if r.prova((k0157, )):
        await r.sotto(s0135)
    else:
        await r.sotto(s0136)


async def s0134(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 else > 2 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0135(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 else > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0136(r):
    # automazione Automazione VMC Master > 4 choose 26 > 1 else > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0137(r):
    # automazione Automazione VMC Master > 4 choose 27
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0160, )):
        await r.sotto(s0138)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0139)


async def s0138(r):
    # automazione Automazione VMC Master > 4 choose 27 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0139(r):
    # automazione Automazione VMC Master > 4 choose 27 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0140, (k0161, ))
    r.verifica()
    if r.prova((k0162, )):
        await r.sotto(s0141)
    else:
        await r.sotto(s0142)


async def s0140(r):
    # automazione Automazione VMC Master > 4 choose 27 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0141(r):
    # automazione Automazione VMC Master > 4 choose 27 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0142(r):
    # automazione Automazione VMC Master > 4 choose 27 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0143(r):
    # automazione Automazione VMC Master > 4 choose 28
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0164, )):
        await r.sotto(s0144)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0145)


async def s0144(r):
    # automazione Automazione VMC Master > 4 choose 28 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0145(r):
    # automazione Automazione VMC Master > 4 choose 28 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0146, (k0165, ))
    r.verifica()
    if r.prova((k0166, )):
        await r.sotto(s0147)
    else:
        await r.sotto(s0148)


async def s0146(r):
    # automazione Automazione VMC Master > 4 choose 28 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0147(r):
    # automazione Automazione VMC Master > 4 choose 28 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0148(r):
    # automazione Automazione VMC Master > 4 choose 28 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0149(r):
    # automazione Automazione VMC Master > 4 choose 29
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0168, )):
        await r.sotto(s0150)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0151)


async def s0150(r):
    # automazione Automazione VMC Master > 4 choose 29 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0151(r):
    # automazione Automazione VMC Master > 4 choose 29 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0152, (k0169, ))
    r.verifica()
    if r.prova((k0170, )):
        await r.sotto(s0153)
    else:
        await r.sotto(s0154)


async def s0152(r):
    # automazione Automazione VMC Master > 4 choose 29 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0153(r):
    # automazione Automazione VMC Master > 4 choose 29 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0154(r):
    # automazione Automazione VMC Master > 4 choose 29 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0155(r):
    # automazione Automazione VMC Master > 4 choose 30
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0172, )):
        await r.sotto(s0156)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0157)


async def s0156(r):
    # automazione Automazione VMC Master > 4 choose 30 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0157(r):
    # automazione Automazione VMC Master > 4 choose 30 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0158, (k0173, ))
    r.verifica()
    if r.prova((k0174, )):
        await r.sotto(s0159)
    else:
        await r.sotto(s0160)


async def s0158(r):
    # automazione Automazione VMC Master > 4 choose 30 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0159(r):
    # automazione Automazione VMC Master > 4 choose 30 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0160(r):
    # automazione Automazione VMC Master > 4 choose 30 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0161(r):
    # automazione Automazione VMC Master > 4 choose 31
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0162)


async def s0162(r):
    # automazione Automazione VMC Master > 4 choose 31 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0163, (k0176, ))
    r.verifica()
    if r.prova((k0177, )):
        await r.sotto(s0164)
    else:
        await r.sotto(s0165)


async def s0163(r):
    # automazione Automazione VMC Master > 4 choose 31 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0164(r):
    # automazione Automazione VMC Master > 4 choose 31 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0165(r):
    # automazione Automazione VMC Master > 4 choose 31 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0166(r):
    # automazione Automazione VMC Master > 4 choose 32
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0179, )):
        await r.sotto(s0167)
    r.verifica()
    if r.prova(()):
        await r.sotto(s0168)


async def s0167(r):
    # automazione Automazione VMC Master > 4 choose 32 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0168(r):
    # automazione Automazione VMC Master > 4 choose 32 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma, salvo la scelta della velocità che l'allerta ha appena memorizzato, con cui la VMC torna comunque a Velocità 0) [Foglio Logiche F6, A27]")
    r.verifica()
    await r.ripeti_finche(s0169, (k0180, ))
    r.verifica()
    if r.prova((k0181, )):
        await r.sotto(s0170)
    else:
        await r.sotto(s0171)


async def s0169(r):
    # automazione Automazione VMC Master > 4 choose 32 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0170(r):
    # automazione Automazione VMC Master > 4 choose 32 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0171(r):
    # automazione Automazione VMC Master > 4 choose 32 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0172(r):
    # automazione Automazione VMC Master > 4 choose 33
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0188, )):
        await r.sotto(s0173)


async def s0173(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0185, )):
        await r.sotto(s0174)
    elif r.prova((k0186, )):
        await r.sotto(s0178)
    elif r.prova((k0187, )):
        await r.sotto(s0182)


async def s0174(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0175, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0176)
    else:
        await r.sotto(s0177)


async def s0175(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0176(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0177(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0178(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0179, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0180)
    else:
        await r.sotto(s0181)


async def s0179(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0180(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0181(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0182(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0183, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0184)
    else:
        await r.sotto(s0185)


async def s0183(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0184(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0185(r):
    # automazione Automazione VMC Master > 4 choose 33 > 0 then > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0186(r):
    # automazione Automazione VMC Master > 4 choose 34
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0187)


async def s0187(r):
    # automazione Automazione VMC Master > 4 choose 34 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0188, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s0189)
    else:
        await r.sotto(s0190)


async def s0188(r):
    # automazione Automazione VMC Master > 4 choose 34 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0189(r):
    # automazione Automazione VMC Master > 4 choose 34 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0508)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0190(r):
    # automazione Automazione VMC Master > 4 choose 34 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0191(r):
    # automazione Automazione VMC Master > 4 choose 35
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0192)


async def s0192(r):
    # automazione Automazione VMC Master > 4 choose 35 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0193, (k0193, ))
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0194)
    else:
        await r.sotto(s0195)


async def s0193(r):
    # automazione Automazione VMC Master > 4 choose 35 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0194(r):
    # automazione Automazione VMC Master > 4 choose 35 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0511)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0195(r):
    # automazione Automazione VMC Master > 4 choose 35 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0196(r):
    # automazione Automazione VMC Master > 4 choose 36
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0197)


async def s0197(r):
    # automazione Automazione VMC Master > 4 choose 36 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0198, (k0196, ))
    r.verifica()
    if r.prova((k0197, )):
        await r.sotto(s0199)
    else:
        await r.sotto(s0200)


async def s0198(r):
    # automazione Automazione VMC Master > 4 choose 36 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0199(r):
    # automazione Automazione VMC Master > 4 choose 36 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0514)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0200(r):
    # automazione Automazione VMC Master > 4 choose 36 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0201(r):
    # automazione Automazione VMC Master > 4 choose 37
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0202)


async def s0202(r):
    # automazione Automazione VMC Master > 4 choose 37 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0203, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0204)
    else:
        await r.sotto(s0205)


async def s0203(r):
    # automazione Automazione VMC Master > 4 choose 37 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0204(r):
    # automazione Automazione VMC Master > 4 choose 37 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0517)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0205(r):
    # automazione Automazione VMC Master > 4 choose 37 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0206(r):
    # automazione Automazione VMC Master > 4 choose 38
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0202, )):
        await r.sotto(s0207)
    elif r.prova((k0203, )):
        await r.sotto(s0211)
    elif r.prova((k0206, )):
        await r.sotto(s0215)
    elif r.prova((k0207, )):
        await r.sotto(s0219)
    elif r.prova((k0208, )):
        await r.sotto(s0223)


async def s0207(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 0
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0208, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0209)
    else:
        await r.sotto(s0210)


async def s0208(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 0 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0209(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0210(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 0 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0211(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 1
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0212, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0213)
    else:
        await r.sotto(s0214)


async def s0212(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 1 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0213(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0214(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 1 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0215(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 2
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0216, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0217)
    else:
        await r.sotto(s0218)


async def s0216(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 2 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0217(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0218(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 2 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0219(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 3
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0220, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0221)
    else:
        await r.sotto(s0222)


async def s0220(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 3 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0221(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 3 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0222(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 3 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0223(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 4
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0224, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0225)
    else:
        await r.sotto(s0226)


async def s0224(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 4 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')]})
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0225(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 4 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0226(r):
    # automazione Automazione VMC Master > 4 choose 38 > 0 choose 4 > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0227(r):
    # automazione Automazione VMC Master > 4 choose 39
    c, V = r.c, r.V
    r.verifica()
    if r.prova(()):
        await r.sotto(s0228)


async def s0228(r):
    # automazione Automazione VMC Master > 4 choose 39 > 0 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0229, (k0210, ))
    r.verifica()
    if r.prova((k0211, )):
        await r.sotto(s0230)
    else:
        await r.sotto(s0231)


async def s0229(r):
    # automazione Automazione VMC Master > 4 choose 39 > 0 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0230(r):
    # automazione Automazione VMC Master > 4 choose 39 > 0 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0231(r):
    # automazione Automazione VMC Master > 4 choose 39 > 0 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0232(r):
    # automazione Automazione VMC Master > 4 choose 40
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0233(r):
    # automazione Automazione VMC Master > 4 choose 41
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0214, )):
        await r.sotto(s0234)
    r.verifica()
    await r.ripeti_finche(s0235, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0236)
    else:
        await r.sotto(s0237)
    r.verifica()
    if r.prova((k0217, )):
        await r.sotto(s0238)
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})


async def s0234(r):
    # automazione Automazione VMC Master > 4 choose 41 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0235(r):
    # automazione Automazione VMC Master > 4 choose 41 > 2 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0236(r):
    # automazione Automazione VMC Master > 4 choose 41 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0237(r):
    # automazione Automazione VMC Master > 4 choose 41 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0238(r):
    # automazione Automazione VMC Master > 4 choose 41 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0239(r):
    # automazione Automazione VMC Master > 4 choose 42
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')]})
    r.verifica()
    if r.prova((k0219, )):
        await r.sotto(s0240)


async def s0240(r):
    # automazione Automazione VMC Master > 4 choose 42 > 1 then
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    await r.ripeti_finche(s0241, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0242)
    else:
        await r.sotto(s0243)


async def s0241(r):
    # automazione Automazione VMC Master > 4 choose 42 > 1 then > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0242(r):
    # automazione Automazione VMC Master > 4 choose 42 > 1 then > 2 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0243(r):
    # automazione Automazione VMC Master > 4 choose 42 > 1 then > 2 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0244(r):
    # automazione Automazione VMC Master > 4 choose 43
    c, V = r.c, r.V
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s0245)
    r.verifica()
    await r.ripeti_finche(s0246, (k0215, ))
    r.verifica()
    if r.prova((k0216, )):
        await r.sotto(s0247)
    else:
        await r.sotto(s0248)
    r.verifica()
    if r.prova((k0217, )):
        await r.sotto(s0249)


async def s0245(r):
    # automazione Automazione VMC Master > 4 choose 43 > 1 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0246(r):
    # automazione Automazione VMC Master > 4 choose 43 > 2 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0247(r):
    # automazione Automazione VMC Master > 4 choose 43 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0480)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0248(r):
    # automazione Automazione VMC Master > 4 choose 43 > 3 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0249(r):
    # automazione Automazione VMC Master > 4 choose 43 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0250(r):
    # automazione Automazione VMC Master > 4 choose 44
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0251)
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0221, )):
        await r.sotto(s0252)
    r.verifica()
    await r.ripeti_finche(s0253, (k0183, ))
    r.verifica()
    if r.prova((k0184, )):
        await r.sotto(s0254)
    else:
        await r.sotto(s0255)
    r.verifica()
    if r.prova((k0224, )):
        await r.sotto(s0256)


async def s0251(r):
    # automazione Automazione VMC Master > 4 choose 44 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0252(r):
    # automazione Automazione VMC Master > 4 choose 44 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0253(r):
    # automazione Automazione VMC Master > 4 choose 44 > 3 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})
    await r.servizio(c.N('shell_command.vmc_master_velocita_1'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0254(r):
    # automazione Automazione VMC Master > 4 choose 44 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0501)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0255(r):
    # automazione Automazione VMC Master > 4 choose 44 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0256(r):
    # automazione Automazione VMC Master > 4 choose 44 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_1')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0257(r):
    # automazione Automazione VMC Master > 4 choose 45
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0258)
    r.verifica()
    await r.ripeti_finche(s0259, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0227, )):
        await r.sotto(s0260)
    r.verifica()
    await r.ripeti_finche(s0261, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s0262)
    else:
        await r.sotto(s0263)
    r.verifica()
    if r.prova((k0228, )):
        await r.sotto(s0264)


async def s0258(r):
    # automazione Automazione VMC Master > 4 choose 45 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0259(r):
    # automazione Automazione VMC Master > 4 choose 45 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0260(r):
    # automazione Automazione VMC Master > 4 choose 45 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0261(r):
    # automazione Automazione VMC Master > 4 choose 45 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0262(r):
    # automazione Automazione VMC Master > 4 choose 45 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0508)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0263(r):
    # automazione Automazione VMC Master > 4 choose 45 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0264(r):
    # automazione Automazione VMC Master > 4 choose 45 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0265(r):
    # automazione Automazione VMC Master > 4 choose 46
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0266)
    r.verifica()
    await r.ripeti_finche(s0267, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0230, )):
        await r.sotto(s0268)
    r.verifica()
    await r.ripeti_finche(s0269, (k0193, ))
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0270)
    else:
        await r.sotto(s0271)
    r.verifica()
    if r.prova((k0231, )):
        await r.sotto(s0272)


async def s0266(r):
    # automazione Automazione VMC Master > 4 choose 46 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0267(r):
    # automazione Automazione VMC Master > 4 choose 46 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0268(r):
    # automazione Automazione VMC Master > 4 choose 46 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0269(r):
    # automazione Automazione VMC Master > 4 choose 46 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0270(r):
    # automazione Automazione VMC Master > 4 choose 46 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0511)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0271(r):
    # automazione Automazione VMC Master > 4 choose 46 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0272(r):
    # automazione Automazione VMC Master > 4 choose 46 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0273(r):
    # automazione Automazione VMC Master > 4 choose 47
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0274)
    r.verifica()
    await r.ripeti_finche(s0275, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0233, )):
        await r.sotto(s0276)
    r.verifica()
    await r.ripeti_finche(s0277, (k0196, ))
    r.verifica()
    if r.prova((k0197, )):
        await r.sotto(s0278)
    else:
        await r.sotto(s0279)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s0280)


async def s0274(r):
    # automazione Automazione VMC Master > 4 choose 47 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0275(r):
    # automazione Automazione VMC Master > 4 choose 47 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0276(r):
    # automazione Automazione VMC Master > 4 choose 47 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0277(r):
    # automazione Automazione VMC Master > 4 choose 47 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0278(r):
    # automazione Automazione VMC Master > 4 choose 47 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0514)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0279(r):
    # automazione Automazione VMC Master > 4 choose 47 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0280(r):
    # automazione Automazione VMC Master > 4 choose 47 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0281(r):
    # automazione Automazione VMC Master > 4 choose 48
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0282)
    r.verifica()
    await r.ripeti_finche(s0283, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0236, )):
        await r.sotto(s0284)
    r.verifica()
    await r.ripeti_finche(s0285, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0286)
    else:
        await r.sotto(s0287)
    r.verifica()
    if r.prova((k0237, )):
        await r.sotto(s0288)


async def s0282(r):
    # automazione Automazione VMC Master > 4 choose 48 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0283(r):
    # automazione Automazione VMC Master > 4 choose 48 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0284(r):
    # automazione Automazione VMC Master > 4 choose 48 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0285(r):
    # automazione Automazione VMC Master > 4 choose 48 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0286(r):
    # automazione Automazione VMC Master > 4 choose 48 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0517)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0287(r):
    # automazione Automazione VMC Master > 4 choose 48 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0288(r):
    # automazione Automazione VMC Master > 4 choose 48 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0289(r):
    # automazione Automazione VMC Master > 4 choose 49
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0290)
    r.verifica()
    await r.ripeti_finche(s0291, (k0239, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0240, )):
        await r.sotto(s0292)
    r.verifica()
    if r.prova((k0241, )):
        await r.sotto(s0293)
    r.verifica()
    await r.ripeti_finche(s0294, (k0243, ))
    r.verifica()
    if r.prova((k0244, )):
        await r.sotto(s0297)
    else:
        await r.sotto(s0298)
    r.variabili({'velocita_fine_allerta': Modello(M.m0554)}, alias='Velocità di fine allerta (per il ripristino dopo un Black-Out)')
    r.verifica()
    if r.prova((k0245, )):
        await r.sotto(s0299)


async def s0290(r):
    # automazione Automazione VMC Master > 4 choose 49 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0291(r):
    # automazione Automazione VMC Master > 4 choose 49 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0292(r):
    # automazione Automazione VMC Master > 4 choose 49 > 3 then
    c, V = r.c, r.V
    r.verifica()
    raise Ferma("Velocità 1 dell'allerta Umidità con la Free sospesa mantenuta [Nota 3]: la ripresa Free resta in attesa")


async def s0293(r):
    # automazione Automazione VMC Master > 4 choose 49 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0294(r):
    # automazione Automazione VMC Master > 4 choose 49 > 5 repeat
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0242, )):
        await r.sotto(s0295)
    else:
        await r.sotto(s0296)
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0295(r):
    # automazione Automazione VMC Master > 4 choose 49 > 5 repeat > 0 then
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_0'), {})


async def s0296(r):
    # automazione Automazione VMC Master > 4 choose 49 > 5 repeat > 0 else
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})


async def s0297(r):
    # automazione Automazione VMC Master > 4 choose 49 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0552)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0298(r):
    # automazione Automazione VMC Master > 4 choose 49 > 6 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0299(r):
    # automazione Automazione VMC Master > 4 choose 49 > 8 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': Modello(M.m0555)})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': Modello(M.m0556)})


async def s0300(r):
    # automazione Automazione VMC Master > 4 choose 50
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0223, )):
        await r.sotto(s0301)
    r.verifica()
    await r.ripeti_finche(s0302, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0247, )):
        await r.sotto(s0303)
    r.verifica()
    await r.ripeti_finche(s0304, (k0210, ))
    r.verifica()
    if r.prova((k0211, )):
        await r.sotto(s0305)
    else:
        await r.sotto(s0306)
    r.verifica()
    if r.prova((k0248, )):
        await r.sotto(s0307)


async def s0301(r):
    # automazione Automazione VMC Master > 4 choose 50 > 0 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]})
    r.verifica()
    raise Ferma('Fine Umidità affidata a spia_umidita_off')


async def s0302(r):
    # automazione Automazione VMC Master > 4 choose 50 > 1 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0303(r):
    # automazione Automazione VMC Master > 4 choose 50 > 3 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0304(r):
    # automazione Automazione VMC Master > 4 choose 50 > 4 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_iperventilazione'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0305(r):
    # automazione Automazione VMC Master > 4 choose 50 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0528)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0306(r):
    # automazione Automazione VMC Master > 4 choose 50 > 5 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0307(r):
    # automazione Automazione VMC Master > 4 choose 50 > 6 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0308(r):
    # automazione Automazione VMC Master > 4 choose 51
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0309, (k0250, ))


async def s0309(r):
    # automazione Automazione VMC Master > 4 choose 51 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')]})


async def s0310(r):
    # automazione Automazione VMC Master > 4 choose 52
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0311, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0252, )):
        await r.sotto(s0312)
    r.verifica()
    await r.ripeti_finche(s0313, (k0190, ))
    r.verifica()
    if r.prova((k0191, )):
        await r.sotto(s0314)
    else:
        await r.sotto(s0315)
    r.verifica()
    if r.prova((k0228, )):
        await r.sotto(s0316)


async def s0311(r):
    # automazione Automazione VMC Master > 4 choose 52 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0312(r):
    # automazione Automazione VMC Master > 4 choose 52 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0313(r):
    # automazione Automazione VMC Master > 4 choose 52 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_2'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0314(r):
    # automazione Automazione VMC Master > 4 choose 52 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0508)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0315(r):
    # automazione Automazione VMC Master > 4 choose 52 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0316(r):
    # automazione Automazione VMC Master > 4 choose 52 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_2')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0317(r):
    # automazione Automazione VMC Master > 4 choose 53
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0318, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0254, )):
        await r.sotto(s0319)
    r.verifica()
    await r.ripeti_finche(s0320, (k0193, ))
    r.verifica()
    if r.prova((k0194, )):
        await r.sotto(s0321)
    else:
        await r.sotto(s0322)
    r.verifica()
    if r.prova((k0231, )):
        await r.sotto(s0323)


async def s0318(r):
    # automazione Automazione VMC Master > 4 choose 53 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0319(r):
    # automazione Automazione VMC Master > 4 choose 53 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0320(r):
    # automazione Automazione VMC Master > 4 choose 53 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_3'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0321(r):
    # automazione Automazione VMC Master > 4 choose 53 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0511)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0322(r):
    # automazione Automazione VMC Master > 4 choose 53 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0323(r):
    # automazione Automazione VMC Master > 4 choose 53 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_3')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0324(r):
    # automazione Automazione VMC Master > 4 choose 54
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0325, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0256, )):
        await r.sotto(s0326)
    r.verifica()
    await r.ripeti_finche(s0327, (k0196, ))
    r.verifica()
    if r.prova((k0197, )):
        await r.sotto(s0328)
    else:
        await r.sotto(s0329)
    r.verifica()
    if r.prova((k0234, )):
        await r.sotto(s0330)


async def s0325(r):
    # automazione Automazione VMC Master > 4 choose 54 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0326(r):
    # automazione Automazione VMC Master > 4 choose 54 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0327(r):
    # automazione Automazione VMC Master > 4 choose 54 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_velocita_4'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0328(r):
    # automazione Automazione VMC Master > 4 choose 54 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0514)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0329(r):
    # automazione Automazione VMC Master > 4 choose 54 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0330(r):
    # automazione Automazione VMC Master > 4 choose 54 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_4')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0331(r):
    # automazione Automazione VMC Master > 4 choose 55
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0332, (k0226, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0258, )):
        await r.sotto(s0333)
    r.verifica()
    await r.ripeti_finche(s0334, (k0199, ))
    r.verifica()
    if r.prova((k0200, )):
        await r.sotto(s0335)
    else:
        await r.sotto(s0336)
    r.verifica()
    if r.prova((k0237, )):
        await r.sotto(s0337)


async def s0332(r):
    # automazione Automazione VMC Master > 4 choose 55 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})


async def s0333(r):
    # automazione Automazione VMC Master > 4 choose 55 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0334(r):
    # automazione Automazione VMC Master > 4 choose 55 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_notturna'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0335(r):
    # automazione Automazione VMC Master > 4 choose 55 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0517)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0336(r):
    # automazione Automazione VMC Master > 4 choose 55 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0337(r):
    # automazione Automazione VMC Master > 4 choose 55 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_notturna')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})


async def s0338(r):
    # automazione Automazione VMC Master > 4 choose 56
    c, V = r.c, r.V
    r.verifica()
    if r.prova((k0262, )):
        await r.sotto(s0339)
    elif r.prova((k0263, )):
        await r.sotto(s0346)
    elif r.prova((k0264, )):
        await r.sotto(s0353)
    elif r.prova((k0265, )):
        await r.sotto(s0360)
    elif r.prova((k0266, )):
        await r.sotto(s0362)


async def s0339(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0340, (k0239, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s0341)
    r.verifica()
    await r.ripeti_finche(s0342, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0343)
    else:
        await r.sotto(s0344)
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s0345)


async def s0340(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0341(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0342(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0343(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0344(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0345(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 0 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0346(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0347, (k0239, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s0348)
    r.verifica()
    await r.ripeti_finche(s0349, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0350)
    else:
        await r.sotto(s0351)
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s0352)


async def s0347(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0348(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0349(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))


async def s0350(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 4 then
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': Modello(M.m0522)}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]})


async def s0351(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 4 else
    c, V = r.c, r.V
    await r.servizio('input_text.set_value', {'value': ''}, {'entity_id': [c.N('input_text.vmc_master_comando_non_eseguito')]}, alias="Comando confermato (o velocità scelta dall'utente) -> un Comando non eseguito più vecchio si annulla")


async def s0352(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 1 > 5 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_on', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_freecooling')]})
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1'), c.N('input_boolean.vmc_master_spia_velocita_2'), c.N('input_boolean.vmc_master_spia_velocita_3'), c.N('input_boolean.vmc_master_spia_velocita_4'), c.N('input_boolean.vmc_master_spia_velocita_notturna'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')]})


async def s0353(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 2
    c, V = r.c, r.V
    r.verifica()
    await r.ripeti_finche(s0354, (k0239, ))
    r.variabili({'vel_prima_del_comando': Modello(M.m0001), 'ora_prima_del_comando': Modello(M.m0372)}, alias="Memorizza la velocità e l'ora prima del comando (un cambio o una scelta dell'utente dopo il comando ferma il ciclo di conferma)")
    r.verifica()
    if r.prova((k0260, )):
        await r.sotto(s0355)
    r.verifica()
    await r.ripeti_finche(s0356, (k0204, ))
    r.verifica()
    if r.prova((k0205, )):
        await r.sotto(s0357)
    else:
        await r.sotto(s0358)
    r.verifica()
    if r.prova((k0261, )):
        await r.sotto(s0359)


async def s0354(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 2 > 0 repeat
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]})


async def s0355(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 2 > 2 then
    c, V = r.c, r.V
    await r.servizio('input_boolean.turn_off', {}, {'entity_id': [c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')]})
    r.verifica()
    raise Ferma("Velocità scelta dall'utente durante l'allerta PdR mantenuta")


async def s0356(r):
    # automazione Automazione VMC Master > 4 choose 56 > 0 choose 2 > 3 repeat
    c, V = r.c, r.V
    await r.servizio(c.N('shell_command.vmc_master_freecooling'), {})
    await r.pausa(timedelta(days=0, seconds=1, microseconds=0))
    await r.servizio('homeassistant.update_entity', None, {'entity_id': [c.N('sensor.vmc_master_status_ventola')]}, alias="Rilettura immediata della velocità (la velocità non ancora aggiornata non va presa per una scelta dell'utente)")
    await r.pausa(timedelta(days=0, seconds=3, microseconds=0))
