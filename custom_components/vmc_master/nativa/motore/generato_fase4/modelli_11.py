"""Modelli Jinja del package, tradotti in Python (parte 11 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m1152(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta') or (c.states(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and (((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or (c.states(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')) == 'on')))))
    return ''.join(_o)


def m1153(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_memoria') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)))
    return ''.join(_o)


def m1154(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta') or (c.states(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and (((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or (c.states(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')) == 'on')))))
    return ''.join(_o)


def m1155(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_memoria') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)))
    return ''.join(_o)


def m1156(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1157(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1158(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1159(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1160(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Notturna...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1161(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Ipervent...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1162(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Free Coo...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1163(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1164(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_avvio') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4)))
    return ''.join(_o)


def m1165(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') != 'Si' and ( states('input...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si') and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1166(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_fine') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_fine')), 4)))
    return ''.join(_o)


def m1167(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00000', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1168(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_memoria') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_memoria')), 4)))
    return ''.join(_o)


def m1169(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and states('sensor....
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1170(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1171(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1172(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1173(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1174(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1175(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1176(c, V):
    # {% set temperatura_esterna_sensor_entities = states.sensor | selectattr('attributes.dev...
    v_temperatura_esterna_sensor_entities = v_temperatura_esterna_weather_entities = v_last_temperatura_esterna_entity = v_temperatura_esterna_weather_memorizzata = v_temperatura_esterna_custom_entities = v_temperatura_esterna_entities = J.MANCANTE
    _o = []
    v_temperatura_esterna_sensor_entities = J.f_list(J.f_reject(J.f_reject(J.f_map(J.f_selectattr(J.attributo(c.states, 'sensor'), 'attributes.device_class', c.test('eq'), 'temperature'), attribute='entity_id'), c.test('search'), '_temperatura_esterna_selezionata$'), c.test('search'), '_temperatura_interna_selezionata$'))
    _o.append('\n\n')
    v_temperatura_esterna_weather_entities = J.f_list(J.f_map(J.f_selectattr(J.attributo(c.states, 'weather'), 'attributes.temperature', 'defined'), attribute='entity_id'))
    _o.extend(('\n\n', ' '))
    v_last_temperatura_esterna_entity = c.states(c.N('input_text.vmc_master_last_temp_external_entity'))
    _o.append(' ')
    v_temperatura_esterna_weather_memorizzata = ([J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity')] if ((J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') in J.f_list(J.f_map(J.attributo(c.states, 'weather'), attribute='entity_id'))) and (J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') not in J.leggi(v_temperatura_esterna_weather_entities, 'temperatura_esterna_weather_entities'))) else [])
    _o.extend(('\n', ' '))
    v_temperatura_esterna_custom_entities = [c.N('sensor.vmc_master_temp_esterna_status_senza_offset')]
    _o.append('\n')
    v_temperatura_esterna_entities = J.f_list(J.f_unique((((J.leggi(v_temperatura_esterna_sensor_entities, 'temperatura_esterna_sensor_entities') + J.leggi(v_temperatura_esterna_weather_entities, 'temperatura_esterna_weather_entities')) + J.leggi(v_temperatura_esterna_weather_memorizzata, 'temperatura_esterna_weather_memorizzata')) + J.leggi(v_temperatura_esterna_custom_entities, 'temperatura_esterna_custom_entities'))))
    _o.append('\n')
    if ('Aggiorna Elenco Entità Temperatura Esterna' not in J.leggi(v_temperatura_esterna_entities, 'temperatura_esterna_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Entità Temperatura Esterna'] + J.leggi(v_temperatura_esterna_entities, 'temperatura_esterna_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_temperatura_esterna_entities, 'temperatura_esterna_entities')), '\n'))
    return ''.join(_o)


def m1177(c, V):
    # {{ states('input_text.vmc_master_last_temp_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))))
    return ''.join(_o)


def m1178(c, V):
    # {% set last_temperatura_esterna_entity = states('input_text.vmc_master_last_temp_extern...
    v_last_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_esterna_entity = c.states(c.N('input_text.vmc_master_last_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1179(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_temp_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Esterna'))) > 0))))
    return ''.join(_o)


def m1180(c, V):
    # {% set last_temperatura_esterna_entity = states('input_text.vmc_master_last_temp_extern...
    v_last_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_esterna_entity = c.states(c.N('input_text.vmc_master_last_temp_external_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_temp_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Esterna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1181(c, V):
    # {{ states('input_select.vmc_master_selected_temp_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_temp_external_entity'))))
    return ''.join(_o)


def m1182(c, V):
    # {% set selected_temperatura_esterna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_esterna_entity = c.states(c.N('select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') not in ['Aggiorna Elenco Entità Temperatura Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1183(c, V):
    # {% set selected_temperatura_esterna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_esterna_entity = c.states(c.N('select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') in ['Aggiorna Elenco Entità Temperatura Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1184(c, V):
    # {% set temperatura_interna_sensor_entities = states.sensor | selectattr('attributes.dev...
    v_temperatura_interna_sensor_entities = v_temperatura_interna_custom_entities = v_temperatura_interna_entities = J.MANCANTE
    _o = []
    v_temperatura_interna_sensor_entities = J.f_list(J.f_reject(J.f_reject(J.f_map(J.f_selectattr(J.attributo(c.states, 'sensor'), 'attributes.device_class', c.test('eq'), 'temperature'), attribute='entity_id'), c.test('search'), '_temperatura_esterna_selezionata$'), c.test('search'), '_temperatura_interna_selezionata$'))
    _o.extend(('\n\n', ' '))
    v_temperatura_interna_custom_entities = [c.N('sensor.vmc_master_temp_interna_status_senza_offset')]
    _o.append('\n')
    v_temperatura_interna_entities = J.f_list(J.f_unique((J.leggi(v_temperatura_interna_sensor_entities, 'temperatura_interna_sensor_entities') + J.leggi(v_temperatura_interna_custom_entities, 'temperatura_interna_custom_entities'))))
    _o.append('\n')
    if ('Aggiorna Elenco Entità Temperatura Interna' not in J.leggi(v_temperatura_interna_entities, 'temperatura_interna_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Entità Temperatura Interna'] + J.leggi(v_temperatura_interna_entities, 'temperatura_interna_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_temperatura_interna_entities, 'temperatura_interna_entities')), '\n'))
    return ''.join(_o)


def m1185(c, V):
    # {{ states('input_text.vmc_master_last_temp_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))))
    return ''.join(_o)


def m1186(c, V):
    # {% set last_temperatura_interna_entity = states('input_text.vmc_master_last_temp_intern...
    v_last_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_interna_entity = c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1187(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_temp_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Interna'))) > 0))))
    return ''.join(_o)


def m1188(c, V):
    # {% set last_temperatura_interna_entity = states('input_text.vmc_master_last_temp_intern...
    v_last_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_interna_entity = c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_temp_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1189(c, V):
    # {{ states('input_select.vmc_master_selected_temp_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_temp_internal_entity'))))
    return ''.join(_o)


def m1190(c, V):
    # {% set selected_temperatura_interna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_interna_entity = c.states(c.N('select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') not in ['Aggiorna Elenco Entità Temperatura Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1191(c, V):
    # {% set selected_temperatura_interna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_interna_entity = c.states(c.N('select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') in ['Aggiorna Elenco Entità Temperatura Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1192(c, V):
    # {% set umidita_esterna_sensor_entities = states.sensor | selectattr('attributes.device_...
    v_umidita_esterna_sensor_entities = v_umidita_esterna_weather_entities = v_last_umidita_esterna_entity = v_umidita_esterna_weather_memorizzata = v_umidita_esterna_entities = J.MANCANTE
    _o = []
    v_umidita_esterna_sensor_entities = J.f_list(J.f_reject(J.f_reject(J.f_map(J.f_selectattr(J.attributo(c.states, 'sensor'), 'attributes.device_class', c.test('eq'), 'humidity'), attribute='entity_id'), c.test('search'), '_umidita_esterna_selezionata$'), c.test('search'), '_umidita_interna_selezionata$'))
    _o.append('\n\n')
    v_umidita_esterna_weather_entities = J.f_list(J.f_map(J.f_selectattr(J.attributo(c.states, 'weather'), 'attributes.humidity', 'defined'), attribute='entity_id'))
    _o.extend(('\n\n', ' '))
    v_last_umidita_esterna_entity = c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))
    _o.append(' ')
    v_umidita_esterna_weather_memorizzata = ([J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity')] if ((J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') in J.f_list(J.f_map(J.attributo(c.states, 'weather'), attribute='entity_id'))) and (J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') not in J.leggi(v_umidita_esterna_weather_entities, 'umidita_esterna_weather_entities'))) else [])
    _o.append('\n')
    v_umidita_esterna_entities = J.f_list(J.f_unique(((J.leggi(v_umidita_esterna_sensor_entities, 'umidita_esterna_sensor_entities') + J.leggi(v_umidita_esterna_weather_entities, 'umidita_esterna_weather_entities')) + J.leggi(v_umidita_esterna_weather_memorizzata, 'umidita_esterna_weather_memorizzata'))))
    _o.append('\n')
    if ('Aggiorna Elenco Entità Umidità Esterna' not in J.leggi(v_umidita_esterna_entities, 'umidita_esterna_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Entità Umidità Esterna'] + J.leggi(v_umidita_esterna_entities, 'umidita_esterna_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_umidita_esterna_entities, 'umidita_esterna_entities')), '\n'))
    return ''.join(_o)


def m1193(c, V):
    # {{ states('input_text.vmc_master_last_humidity_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))))
    return ''.join(_o)


def m1194(c, V):
    # {% set last_umidita_esterna_entity = states('input_text.vmc_master_last_humidity_extern...
    v_last_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_esterna_entity = c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1195(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_humidity_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Esterna'))) > 0))))
    return ''.join(_o)


def m1196(c, V):
    # {% set last_umidita_esterna_entity = states('input_text.vmc_master_last_humidity_extern...
    v_last_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_esterna_entity = c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_humidity_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Esterna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1197(c, V):
    # {{ states('input_select.vmc_master_selected_humidity_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_humidity_external_entity'))))
    return ''.join(_o)


def m1198(c, V):
    # {% set selected_umidita_esterna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_esterna_entity = c.states(c.N('select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') not in ['Aggiorna Elenco Entità Umidità Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1199(c, V):
    # {% set selected_umidita_esterna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_esterna_entity = c.states(c.N('select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') in ['Aggiorna Elenco Entità Umidità Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1200(c, V):
    # {% set umidita_interna_sensor_entities = states.sensor | selectattr('attributes.device_...
    v_umidita_interna_sensor_entities = v_umidita_interna_custom_entities = v_umidita_interna_entities = J.MANCANTE
    _o = []
    v_umidita_interna_sensor_entities = J.f_list(J.f_reject(J.f_reject(J.f_map(J.f_selectattr(J.attributo(c.states, 'sensor'), 'attributes.device_class', c.test('eq'), 'humidity'), attribute='entity_id'), c.test('search'), '_umidita_esterna_selezionata$'), c.test('search'), '_umidita_interna_selezionata$'))
    _o.extend(('\n\n', ' '))
    v_umidita_interna_custom_entities = [c.N('sensor.vmc_master_umidita_interna_status_senza_offset')]
    _o.append('\n')
    v_umidita_interna_entities = J.f_list(J.f_unique((J.leggi(v_umidita_interna_sensor_entities, 'umidita_interna_sensor_entities') + J.leggi(v_umidita_interna_custom_entities, 'umidita_interna_custom_entities'))))
    _o.append('\n')
    if ('Aggiorna Elenco Entità Umidità Interna' not in J.leggi(v_umidita_interna_entities, 'umidita_interna_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Entità Umidità Interna'] + J.leggi(v_umidita_interna_entities, 'umidita_interna_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_umidita_interna_entities, 'umidita_interna_entities')), '\n'))
    return ''.join(_o)


def m1201(c, V):
    # {{ states('input_text.vmc_master_last_humidity_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))))
    return ''.join(_o)


def m1202(c, V):
    # {% set last_umidita_interna_entity = states('input_text.vmc_master_last_humidity_intern...
    v_last_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_interna_entity = c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1203(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_humidity_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Interna'))) > 0))))
    return ''.join(_o)


def m1204(c, V):
    # {% set last_umidita_interna_entity = states('input_text.vmc_master_last_humidity_intern...
    v_last_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_interna_entity = c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_humidity_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1205(c, V):
    # {{ states('input_select.vmc_master_selected_humidity_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_humidity_internal_entity'))))
    return ''.join(_o)


def m1206(c, V):
    # {% set selected_umidita_interna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_interna_entity = c.states(c.N('select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') not in ['Aggiorna Elenco Entità Umidità Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1207(c, V):
    # {% set selected_umidita_interna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_interna_entity = c.states(c.N('select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') in ['Aggiorna Elenco Entità Umidità Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1208(c, V):
    # {% set co2_interna_sensor_entities = states.sensor | selectattr('attributes.device_clas...
    v_co2_interna_sensor_entities = v_co2_interna_custom_entities = v_co2_interna_entities = J.MANCANTE
    _o = []
    v_co2_interna_sensor_entities = J.f_list(J.f_reject(J.f_map(J.f_selectattr(J.attributo(c.states, 'sensor'), 'attributes.device_class', c.test('eq'), 'carbon_dioxide'), attribute='entity_id'), c.test('search'), '_co2_interna_selezionata$'))
    _o.append('\n\n')
    v_co2_interna_custom_entities = [c.N('sensor.vmc_master_co2_status_senza_offset')]
    _o.append('\n')
    v_co2_interna_entities = J.f_list(J.f_unique((J.leggi(v_co2_interna_sensor_entities, 'co2_interna_sensor_entities') + J.leggi(v_co2_interna_custom_entities, 'co2_interna_custom_entities'))))
    _o.append('\n')
    if ('Aggiorna Elenco Entità CO₂ Interna' not in J.leggi(v_co2_interna_entities, 'co2_interna_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Entità CO₂ Interna'] + J.leggi(v_co2_interna_entities, 'co2_interna_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_co2_interna_entities, 'co2_interna_entities')), '\n'))
    return ''.join(_o)


def m1209(c, V):
    # {{ states('input_text.vmc_master_last_co2_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))))
    return ''.join(_o)


def m1210(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1211(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))) > 0))))
    return ''.join(_o)


def m1212(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1213(c, V):
    # {{ states('input_select.vmc_master_selected_co2_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_co2_internal_entity'))))
    return ''.join(_o)


def m1214(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1215(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1216(c, V):
    # {% set mobile_app_notify_entities = integration_entities('mobile_app') | select('match'...
    v_mobile_app_notify_entities = J.MANCANTE
    _o = []
    v_mobile_app_notify_entities = J.f_list(J.f_unique(J.f_map(J.f_map(J.f_select(J.f_map(J.f_select(c.integration_entities('mobile_app'), 'match', 'device_tracker'), c.filtro('device_attr'), 'name'), c.test('string')), 'slugify'), 'regex_replace', '^', '')))
    _o.append('\n\n')
    if ('Aggiorna Elenco Dispositivi per Invio Notifica' not in J.leggi(v_mobile_app_notify_entities, 'mobile_app_notify_entities')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Dispositivi per Invio Notifica'] + J.leggi(v_mobile_app_notify_entities, 'mobile_app_notify_entities'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_mobile_app_notify_entities, 'mobile_app_notify_entities')), '\n'))
    return ''.join(_o)


def m1217(c, V):
    # {{ states('input_text.vmc_master_last_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_notification_device'))))
    return ''.join(_o)


def m1218(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_notification_device, 'last_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_notification_device, 'last_notification_device') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1219(c, V):
    # {{ state_attr('input_select.vmc_master_selected_notification_device', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))) > 0)))
    return ''.join(_o)


def m1220(c, V):
    # {{ not (senza_avvisi | default(false)) }}
    _o = []
    _o.append(J.testo((not J.f_default(V['senza_avvisi'], False))))
    return ''.join(_o)


def m1221(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_notification_device, 'last_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_notification_device, 'last_notification_device') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1222(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_notification_device'))))
    return ''.join(_o)


def m1223(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_notification_device, 'selected_notification_device') not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1224(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_notification_device, 'selected_notification_device') in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1225(c, V):
    # {% set media_players = states.media_player | map(attribute='entity_id') | unique | list...
    v_media_players = J.MANCANTE
    _o = []
    v_media_players = J.f_default(J.f_list(J.f_unique(J.f_map(J.attributo(c.states, 'media_player'), attribute='entity_id'))), [])
    _o.append(' ')
    if ('Aggiorna Elenco Media Player' not in J.leggi(v_media_players, 'media_players')):
        _o.extend(('\n  ', J.testo((['Aggiorna Elenco Media Player'] + J.leggi(v_media_players, 'media_players'))), '\n'))
    else:
        _o.extend(('\n  ', J.testo(J.leggi(v_media_players, 'media_players')), '\n'))
    return ''.join(_o)


def m1226(c, V):
    # {{ states('input_text.vmc_master_last_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_media_player_entity'))))
    return ''.join(_o)


def m1227(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_mp, 'last_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_mp, 'last_mp') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1228(c, V):
    # {{ state_attr('input_select.vmc_master_selected_media_player_entity', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))) > 0)))
    return ''.join(_o)


def m1229(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))
    _o.extend(('\n', J.testo(((((J.leggi(v_last_mp, 'last_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_mp, 'last_mp') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_audio')) == 'on')))))
    return ''.join(_o)


def m1230(c, V):
    # {{ states('input_select.vmc_master_selected_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_media_player_entity'))))
    return ''.join(_o)


def m1231(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_mp, 'selected_mp') not in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1232(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_mp, 'selected_mp') in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1233(c, V):
    # notify.mobile_app_{{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.extend(('notify.mobile_app_', J.testo(c.states(c.N('select.vmc_master_selected_notification_device')))))
    return ''.join(_o)


def m1234(c, V):
    # VMC {{ states('sensor.vmc_master_nome_status') }}
    _o = []
    _o.extend(('VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status')))))
    return ''.join(_o)


def m1235(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_external_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1236(c, V):
    # {% set device = states('input_select.vmc_master_selected_notification_device') %} {% se...
    v_device = v_invalid_device = J.MANCANTE
    _o = []
    v_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_invalid_device = ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.extend((' ', J.testo((J.leggi(v_device, 'device') not in J.leggi(v_invalid_device, 'invalid_device')))))
    return ''.join(_o)


def m1237(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_internal_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1238(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_external_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1239(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_internal_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1240(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_co2_internal_entity') }} Impiega...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_co2_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_co2_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_co2_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1241(c, V):
    # Avviso ogni 24 ore: Verificare Filtro Data: {{ now().strftime('%d-%m-%Y') }} Ora: {{ no...
    _o = []
    _o.extend(('Avviso ogni 24 ore: Verificare Filtro\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1242(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') }...
    _o = []
    _o.extend((J.testo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'))), ': in data ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' alle ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S')), '\nLivello di Concentrazione CO₂: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nLivello di Concentrazione VOC: ', J.testo(c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_voc_status'))), ' ppb\nSuperamento Lim. Δ Punto di Rugiada: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_pdr'))), '\nLivello di Umidità Interna: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nImpiego Free H./C.: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'))), '\nVMC Sensori Int. Δ Temp. > 23 [°C] ?: ', J.testo(c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia'))), '\nVMC Congelamento ≤ -18 [°C] Temp. Esterna ?: ', J.testo(c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia'))), '\nVerifica Black-Out: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_black_out')))))
    return ''.join(_o)


def m1243(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') not in ["Aggiorna Ele...
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_selected_notification_device')) not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m1244(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') not in ["Aggiorna Ele...
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_selected_notification_device')) not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m1245(c, V):
    # Errore Media Player: {{ states('input_text.vmc_master_last_media_player_entity') }} non...
    _o = []
    _o.extend(('Errore Media Player: ', J.testo(c.states(c.N('input_text.vmc_master_last_media_player_entity'))), ' non disponibile.\nImpiegato per la riproduzione Audio sul Media Player: ', J.testo((c.timer.state_attr(c.states(c.N('select.vmc_master_selected_media_player_entity')), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.states(c.N('select.vmc_master_selected_media_player_entity'))) or ''), ' ', ((c.entity_name(c.states(c.N('select.vmc_master_selected_media_player_entity'))) or '') if J.t_defined(c.entity_name) else ''))))), '\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1246(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid_mp = v_device = v_invalid_device = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid_mp = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_invalid_device = ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.extend((' ', J.testo((J.leggi(v_device, 'device') not in J.leggi(v_invalid_device, 'invalid_device')))))
    return ''.join(_o)


def m1247(c, V):
    # {{ not (mantieni_pannelli | default(false) | bool) }}
    _o = []
    _o.append(J.testo((not J.f_bool(J.f_default(V['mantieni_pannelli'], False)))))
    return ''.join(_o)


def m1248(c, V):
    # {{ state_attr('automation.automazione_vmc_master', 'current') | int(0) == 0 }}
    _o = []
    _o.append(J.testo((J.f_int(c.state_attr(c.N('automation.automazione_vmc_master'), 'current'), 0) == 0)))
    return ''.join(_o)


def m1249(c, V):
    # {{ is_state('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')))
    return ''.join(_o)


def m1250(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')))
    return ''.join(_o)


def m1251(c, V):
    # {{ delta_in_corso }}
    _o = []
    _o.append(J.testo(V['delta_in_corso']))
    return ''.join(_o)


def m1252(c, V):
    # {{ congelamento_in_corso }}
    _o = []
    _o.append(J.testo(V['congelamento_in_corso']))
    return ''.join(_o)


def m1253(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')))
    return ''.join(_o)


def m1254(c, V):
    # {{ not delta_in_corso and not congelamento_in_corso and states('sensor.vmc_master_statu...
    _o = []
    _o.append(J.testo((((not V['delta_in_corso']) and (not V['congelamento_in_corso'])) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m1255(c, V):
    # {{ (comando_non_eseguito_dalle | default(0) | float(0)) == 0 or (states.sensor.vmc_mast...
    _o = []
    _o.append(J.testo(((J.f_float(J.f_default(V['comando_non_eseguito_dalle'], 0), 0) == 0) or ((not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) <= J.f_float(V['comando_non_eseguito_dalle'], 0))))))
    return ''.join(_o)


def m1256(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne sconsiglia...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and ((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'on')) or ((J.as_timestamp(c.now()) - J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')), 'last_changed'), 0)])) >= (J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti')), 12) if c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') else J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio')), 16)))))))
    return ''.join(_o)


def m1257(c, V):
    # {{ (is_state('sensor.vmc_master_alert_monitoraggio_co2', 'Allerta') or is_state('sensor...
    _o = []
    _o.append(J.testo(((c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta')) and (c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') or ((J.as_timestamp(c.now()) - J.f_max([J.f_min([(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0) if c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') else J.as_timestamp(c.now())), (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0) if c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta') else J.as_timestamp(c.now()))]), J.as_timestamp(J.attributo(c.oggetto(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')), 'last_changed'), 0)])) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio')), 8))))))
    return ''.join(_o)


def m1258(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'off')...
    _o = []
    _o.append(J.testo((((((c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off') and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_black_out'), 'off')) and (c.is_state(c.N('sensor.vmc_master_congelamento_verifica_soglia'), 'Si') or (c.is_state(c.N('sensor.vmc_master_delta_temp_verifica_soglia'), 'Si') and ((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed'), 0)) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4)))))))
    return ''.join(_o)


def m1259(c, V):
    # {{ congelamento_o_delta_partiti_nell_attesa }}
    _o = []
    _o.append(J.testo(V['congelamento_o_delta_partiti_nell_attesa']))
    return ''.join(_o)


def m1260(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1261(c, V):
    # {{ pdr_avviata and inquinanti_avviati }}
    _o = []
    _o.append(J.testo((V['pdr_avviata'] and V['inquinanti_avviati'])))
    return ''.join(_o)


def m1262(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1263(c, V):
    # {{ pdr_avviata and not inquinanti_avviati }}
    _o = []
    _o.append(J.testo((V['pdr_avviata'] and (not V['inquinanti_avviati']))))
    return ''.join(_o)


def m1264(c, V):
    # {{ not pdr_avviata and inquinanti_avviati }}
    _o = []
    _o.append(J.testo(((not V['pdr_avviata']) and V['inquinanti_avviati'])))
    return ''.join(_o)


def m1265(c, V):
    # {{ not pdr_avviata and not inquinanti_avviati }}
    _o = []
    _o.append(J.testo(((not V['pdr_avviata']) and (not V['inquinanti_avviati']))))
    return ''.join(_o)


def m1266(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')))
    return ''.join(_o)


def m1267(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))
    return ''.join(_o)


def m1268(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')=='off'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))
    return ''.join(_o)


def m1269(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')=='off'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')))
    return ''.join(_o)


def m1270(c, V):
    # {{(states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'off' ...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))))
    return ''.join(_o)


def m1271(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1272(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1273(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1274(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1275(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1276(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Heating Programmato') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1277(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1278(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1279(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') == "Free ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Heating')))
    return ''.join(_o)


def m1280(c, V):
    # {{ (pdr_avviata and states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'...
    _o = []
    _o.append(J.testo(((V['pdr_avviata'] and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (V['inquinanti_avviati'] and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))))
    return ''.join(_o)


def m1281(c, V):
    # {{ (pdr_avviata and states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'...
    _o = []
    _o.append(J.testo(((V['pdr_avviata'] and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((not V['inquinanti_avviati']) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))))
    return ''.join(_o)


def m1282(c, V):
    # {{ (not pdr_avviata or states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_p...
    _o = []
    _o.append(J.testo((((not V['pdr_avviata']) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')) and (V['inquinanti_avviati'] and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))))
    return ''.join(_o)


def m1283(c, V):
    # {{ (not pdr_avviata or states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_p...
    _o = []
    _o.append(J.testo((((not V['pdr_avviata']) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')) and ((not V['inquinanti_avviati']) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))))
    return ''.join(_o)


def m1284(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Cooling Programmato') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1285(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1286(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') == "Free ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Cooling')))
    return ''.join(_o)


def m1287(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') not in ["...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) not in ['Free Heating', 'Free Cooling'])))
    return ''.join(_o)


def m1288(c, V):
    # {{ (is_state('sensor.vmc_master_status_ventola', 'unavailable') and (now() - states.sen...
    _o = []
    _o.append(J.testo((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_black_out'), 'off'))))
    return ''.join(_o)


def m1289(c, V):
    # {{ states('input_number.vmc_master_audio_volume') | float(0.5) }}
    _o = []
    _o.append(J.testo(J.f_float(c.states(c.N('number.vmc_master_audio_volume')), 0.5)))
    return ''.join(_o)


def m1290(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} la Velocità Attuale è: {{states...
    v_registrata = J.MANCANTE
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  la Velocità Attuale è: ', J.testo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')))))
    v_registrata = c.states(c.N('sensor.vmc_master_velocita_registrata'))
    if (J.leggi(v_registrata, 'registrata') not in ['Nessuna', 'unknown', 'unavailable', '']):
        _o.extend((', Velocità Memorizzata a fine allerta: ', J.testo(J.f_replace(J.leggi(v_registrata, 'registrata'), ' · ', ', '))))
    return ''.join(_o)


def m1291(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_status_velocita')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_status_velocita')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1292(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% set congelamento = states('s...
    v_congelamento = v_congelamento_vmc = J.MANCANTE
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    v_congelamento = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), default=None)
    _o.append(' ')
    v_congelamento_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), default=None)
    _o.append(' ')
    if (((not J.t_none(J.leggi(v_congelamento, 'congelamento'))) and (J.leggi(v_congelamento, 'congelamento') <= (-18))) or ((not J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') <= (-18)))):
        _o.append('\n  Allerta Congelamento, Arresto della VMC\n')
    else:
        _o.append('\n  Allerta Congelamento Prossimo, si consiglia di Arrestare la VMC o di Non Avviare la VMC\n')
    return ''.join(_o)


def m1293(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1294(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Congelamento
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Congelamento'))
    return ''.join(_o)


def m1295(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1296(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% if states('sensor.vmc_master...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    if (c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si'):
        _o.append('\n  Allerta Differenza tra temperatura interna ed esterna ha superato i 23 °C\n')
    else:
        _o.append('\n  Allerta Differenza tra temperatura interna ed esterna si sta avvicinando a valori superiori a 23 °C.\n')
    return ''.join(_o)


def m1297(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1298(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Differenza tra ...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Differenza tra temperatura interna ed esterna superiore ai 23 °C'))
    return ''.join(_o)


def m1299(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1300(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Anidride Carbonica, {{s...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Anidride Carbonica,  ', J.testo(c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm'))
    return ''.join(_o)


def m1301(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1302(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Anidride Carbonica
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Anidride Carbonica'))
    return ''.join(_o)


def m1303(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Composti Organici Volat...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Composti Organici Volatili,  ', J.testo(c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_voc_status'))), ' ppb'))
    return ''.join(_o)


def m1304(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1305(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Composti Organi...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Composti Organici Volatili'))
    return ''.join(_o)


def m1306(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% if is_state('sensor.vmc_mast...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    if c.is_state(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'), 'Velocità 0'):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, si consiglia di Non Avviare la VMC\n')
    elif c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'off'):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, si consiglia di Arrestare la VMC\n')
    elif (c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), 'on') and (c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta'))):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, la VMC resta in funzione per la presenza di Inquinanti\n')
    else:
        _o.append('\n  Allerta Superamento del Punto di Rugiada, Arresto della VMC\n')
    return ''.join(_o)


def m1307(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_pdr')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_pdr')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1308(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Superamento del...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Superamento del Punto di Rugiada'))
    return ''.join(_o)


def m1309(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {{ states('sensor.vmc_master_al...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), ' ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')))))
    return ''.join(_o)


def m1310(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_freecooling_heating')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_freecooling_heating')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1311(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta {{ states('sensor.vmc_m...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia_valore')))))
    return ''.join(_o)


def m1312(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_umidita')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_umidita')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1313(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Umidità Interna
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Umidità Interna'))
    return ''.join(_o)


def m1314(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Black-Out
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Black-Out'))
    return ''.join(_o)


def m1315(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1316(c, V):
    # VMC {{ states('sensor.vmc_master_nome_status') }} in Linea
    _o = []
    _o.extend(('VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  in Linea'))
    return ''.join(_o)


def m1317(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1319(c, V):
    # "{{ states('input_text.vmc_master_nome_da_inserire') | replace('"', '') | replace('\\',...
    _o = []
    _o.extend(('"', J.testo(J.f_replace(J.f_replace(c.states(c.N('text.vmc_master_nome_da_inserire')), '"', ''), '\\', '')), '"'))
    return ''.join(_o)


def m1320(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_temp_external_entity') %} {...
    v_temp = V.get('temp', J.MANCANTE)
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    if J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'sensor.'):
        _o.append('\n  ')
        if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))):
            _o.extend(('\n    ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    elif J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'weather.'):
        _o.append('\n  ')
        v_temp = c.timer.state_attr(J.leggi(v_entity_id, 'entity_id'), 'temperature')
        _o.append('\n  ')
        if (not J.t_none(J.leggi(v_temp, 'temp'))):
            _o.extend(('\n    ', J.testo(J.leggi(v_temp, 'temp')), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1321(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_temp_internal_entity') %} {...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id')))):
        _o.extend(('\n  ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n'))
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1322(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_humidity_external_entity') ...
    v_hum = V.get('hum', J.MANCANTE)
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    if J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'sensor.'):
        _o.append('\n  ')
        if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))):
            _o.extend(('\n    ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    elif J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'weather.'):
        _o.append('\n  ')
        v_hum = c.timer.state_attr(J.leggi(v_entity_id, 'entity_id'), 'humidity')
        _o.append('\n  ')
        if (not J.t_none(J.leggi(v_hum, 'hum'))):
            _o.extend(('\n    ', J.testo(J.leggi(v_hum, 'hum')), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1323(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_humidity_internal_entity') ...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id')))):
        _o.extend(('\n  ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n'))
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1324(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_co2_internal_entity') %} {%...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and (c.timer.states(J.leggi(v_entity_id, 'entity_id')) not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])):
        _o.append('\n  ')
        if (c.timer.states(J.leggi(v_entity_id, 'entity_id')) == '-'):
            _o.append('\n    0\n  ')
        else:
            _o.extend(('\n    ', J.testo((J.f_float(c.timer.states(J.leggi(v_entity_id, 'entity_id'))) if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))) else (-100))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)
