"""Modelli Jinja del package, tradotti in Python (parte 4 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m0313(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0314(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0315(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0316(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0317(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0318(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0319(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0320(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Notturna...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0321(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0322(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Ipervent...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0323(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0324(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Free Coo...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0325(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_status_ventola_lettura_codi...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0326(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0327(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo(((((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0328(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') != 'Si' and ( states('input...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si') and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0329(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si') and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0330(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00000', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0331(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00000', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0332(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and states('sensor....
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0333(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0334(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0335(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0336(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0337(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0338(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0339(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0340(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0341(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0342(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0343(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0344(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0345(c, V):
    # {%- set vmc_master_esito -%} {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia'...
    v_vmc_master_esito = J.MANCANTE
    _o = []
    _b1 = []
    _b1.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    v_vmc_master_esito = ''.join(_b1)
    v_vmc_master_esito = J.f_lower(J.f_trim(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))))
    _o.append(J.testo((not ((J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')) in ['true', 'yes', 'on', 'enable']) or (J.f_is_number(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito'))) and (J.f_float(J.leggi(v_vmc_master_esito, c.N('vmc_master_esito')), 0) != 0))))))
    return ''.join(_o)


def m0346(c, V):
    # {{ not trigger.id.startswith('ON|blackout_ripristino|blackout_ripristino|Calendario') o...
    _o = []
    _o.append(J.testo(((not J.chiama(J.attributo(J.attributo(V['trigger'], 'id'), 'startswith'), 'ON|blackout_ripristino|blackout_ripristino|Calendario')) or (((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'on') and ((J.attributo(V['trigger'], 'platform') != 'state') or (((J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 1) and (J.f_float(c.states(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio')), 0) <= 3)) and (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed') - J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'on'))))))
    return ''.join(_o)


def m0347(c, V):
    # {%- if trigger.id == 'allinea' -%}{{ letture.keys() | list }} {%- elif trigger.event.da...
    _o = []
    if (J.attributo(V['trigger'], 'id') == 'allinea'):
        _o.append(J.testo(J.f_list(J.chiama(J.attributo(V['letture'], 'keys')))))
    elif J.t_match(J.f_default(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'entity_id'), ''), c.N('timer\\.vmc_master_lettura_')):
        _o.append(J.testo([J.f_replace(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'entity_id'), c.N('timer.vmc_master_lettura_'), '')]))
    else:
        _o.append(J.testo([]))
    return ''.join(_o)


def m0348(c, V):
    # {{ letture[repeat.item][1] | int(1) }}
    _o = []
    _o.append(J.testo(J.f_int(J.elemento(J.elemento(V['letture'], J.attributo(V['repeat'], 'item')), 1), 1)))
    return ''.join(_o)


def m0349(c, V):
    # timer.vmc_master_lettura_{{ repeat.item }}
    _o = []
    _o.extend((c.N('timer.vmc_master_lettura_'), J.testo(J.attributo(V['repeat'], 'item'))))
    return ''.join(_o)


def m0350(c, V):
    # {{ as_timestamp(states[letture[repeat.item][0]].last_reported, as_timestamp(now())) if ...
    _o = []
    _o.append(J.testo((J.as_timestamp(J.attributo(J.elemento(c.timer.stati, J.elemento(J.elemento(V['letture'], J.attributo(V['repeat'], 'item')), 0)), 'last_reported'), J.as_timestamp(c.now())) if (not J.t_none(J.elemento(c.timer.stati, J.elemento(J.elemento(V['letture'], J.attributo(V['repeat'], 'item')), 0)))) else J.as_timestamp(c.now()))))
    return ''.join(_o)


def m0351(c, V):
    # {{ ((as_timestamp(now()) - (ultima | float(0))) % intervallo) | round(3) }}
    _o = []
    _o.append(J.testo(J.f_round(((J.as_timestamp(c.now()) - J.f_float(V['ultima'], 0)) % V['intervallo']), 3)))
    return ''.join(_o)


def m0352(c, V):
    # {{ (intervallo - (trascorsi | float(0))) | round(0, 'ceil') | int if (intervallo - (tra...
    _o = []
    _o.append(J.testo((J.f_int(J.f_round((V['intervallo'] - J.f_float(V['trascorsi'], 0)), 0, 'ceil')) if ((V['intervallo'] - J.f_float(V['trascorsi'], 0)) >= 1) else V['intervallo'])))
    return ''.join(_o)


def m0353(c, V):
    # {{ ((as_timestamp(state_attr(timer_lettura, 'finishes_at'), 0) - (as_timestamp(now()) +...
    _o = []
    _o.append(J.testo((J.f_round(J.f_abs((J.as_timestamp(c.timer.state_attr(V['timer_lettura'], 'finishes_at'), 0) - (J.as_timestamp(c.now()) + J.f_int(V['mancano'], 0)))), 3) if c.timer.is_state(V['timer_lettura'], 'active') else 9999)))
    return ''.join(_o)


def m0354(c, V):
    # {{ intervallo if trigger.id == 'scaduto' else mancano }}
    _o = []
    _o.append(J.testo((V['intervallo'] if (J.attributo(V['trigger'], 'id') == 'scaduto') else V['mancano'])))
    return ''.join(_o)


def m0355(c, V):
    # {{ timer_lettura }}
    _o = []
    _o.append(J.testo(V['timer_lettura']))
    return ''.join(_o)


def m0356(c, V):
    # {{ trigger.id == 'scaduto' or (scarto | float(9999)) > 2 }}
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'scaduto') or (J.f_float(V['scarto'], 9999) > 2))))
    return ''.join(_o)


def m0357(c, V):
    # {{ chiavi }}
    _o = []
    _o.append(J.testo(V['chiavi']))
    return ''.join(_o)


def m0358(c, V):
    # {{ {'ping': ['sensor.vmc_master_status_ip', 10], 'ventilazione': ['sensor.vmc_master_st...
    _o = []
    _o.append(J.testo({'ping': [c.N('sensor.vmc_master_status_ip'), 10], 'ventilazione': [c.N('sensor.vmc_master_status_ventola'), 5], 'ambientali': [c.N('sensor.vmc_master_sensori'), 1227], 'lan': [c.N('sensor.vmc_master_lan'), 57641], 'nome': [c.N('sensor.vmc_master_nome'), 43227]}))
    return ''.join(_o)


def m0359(c, V):
    # {%- set i = trigger.to_state.state.split(',')[1] | int -%} {%- set ns = namespace(l=[])...
    v_i = v_ns = J.MANCANTE
    _o = []
    v_i = J.f_int(J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ','), 1))
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext(V['letture'], J.Indefinito):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.f_string((V['ora'] if (J.attributo(v_loop_1, 'index0') == J.leggi(v_i, 'i')) else v_t_1))]))
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'l'), '|')))
    return ''.join(_o)


def m0360(c, V):
    # {%- set eseguito = spiegata >= 0 and ora - in_viaggio[spiegata][1] >= 0.05 -%} {%- set ...
    v_eseguito = v_dopo_lettura_valida = v_ns = J.MANCANTE
    _o = []
    v_eseguito = ((V['spiegata'] >= 0) and ((V['ora'] - J.elemento(J.elemento(V['in_viaggio'], V['spiegata']), 1)) >= 0.05))
    v_dopo_lettura_valida = ((((V['spiegata'] < 0) and (V['latenza'] >= 0)) and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.f_length(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',')) > 1))
    v_ns = J.namespace(l=[], lat=V['latenza'], testa=True)
    for v_e_1, v_loop_1 in J.LoopContext(V['in_viaggio'], J.Indefinito):
        v_copia_1 = J.MANCANTE
        v_copia_1 = ((((V['spiegata'] < 0) and J.attributo(J.leggi(v_ns, 'ns'), 'testa')) and (V['latenza'] >= 0)) and (J.elemento(v_e_1, 0) == V['ultima']))
        if ((not (J.leggi(v_copia_1, 'copia') and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] + 1), 1)))) and (not (J.leggi(v_eseguito, 'eseguito') and (J.attributo(v_loop_1, 'index0') <= V['spiegata'])))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [[J.elemento(v_e_1, 0), J.elemento(v_e_1, 1), ((J.elemento(v_e_1, 2) or J.leggi(v_copia_1, 'copia')) or J.leggi(v_dopo_lettura_valida, 'dopo_lettura_valida'))]]))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'testa', J.leggi(v_copia_1, 'copia'))
    if J.leggi(v_eseguito, 'eseguito'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'lat', J.f_round((V['ora'] - J.elemento(J.elemento(V['in_viaggio'], V['spiegata']), 1)), 1))
    _o.append(J.testo((J.attributo(J.leggi(v_ns, 'ns'), 'lat') if (J.attributo(J.leggi(v_ns, 'ns'), 'lat') >= 0) else '')))
    for v_e_1 in J.attributo(J.leggi(v_ns, 'ns'), 'l'):
        _o.extend(('|', J.testo(J.elemento(v_e_1, 0)), '@', J.testo(J.elemento(v_e_1, 1)), J.testo(('@' if J.elemento(v_e_1, 2) else ''))))
    return ''.join(_o)


def m0361(c, V):
    # {%- set da = trigger.from_state.state.split(',') if trigger.id == 'lettura' and trigger...
    v_da = v_a = J.MANCANTE
    _o = []
    v_da = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) else [])
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'lettura') and (J.f_length(J.leggi(v_a, 'a')) > 1)) and (J.elemento(J.leggi(v_a, 'a'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (((J.f_length(J.leggi(v_da, 'da')) > 1) and (J.elemento(J.leggi(v_a, 'a'), 1) != J.elemento(J.leggi(v_da, 'da'), 1))) or ((J.f_length(J.leggi(v_da, 'da')) < 2) and (J.f_int(J.elemento(J.leggi(v_a, 'a'), 1)) != V['ultima']))))))
    return ''.join(_o)


def m0362(c, V):
    # 0000{{ codici[trigger.event.data.service] }}|{{ ora }}|scheda
    _o = []
    _o.extend(('0000', J.testo(J.elemento(V['codici'], J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'service'))), '|', J.testo(V['ora']), '|scheda'))
    return ''.join(_o)


def m0363(c, V):
    # {{ trigger.id == 'comando' and trigger.event.context.user_id is not none }}
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'comando') and (not J.t_none(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'context'), 'user_id'))))))
    return ''.join(_o)


def m0364(c, V):
    # {%- set i = codici[trigger.event.data.service] -%} {%- set ns = namespace(l=[]) -%} {%-...
    v_i = v_ns = J.MANCANTE
    _o = []
    v_i = J.elemento(V['codici'], J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'service'))
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext(V['comandi'], J.Indefinito):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.f_string((V['ora'] if (J.attributo(v_loop_1, 'index0') == J.leggi(v_i, 'i')) else v_t_1))]))
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'l'), '|')))
    return ''.join(_o)


def m0365(c, V):
    # {{ trigger.id == 'comando' }}
    _o = []
    _o.append(J.testo((J.attributo(V['trigger'], 'id') == 'comando')))
    return ''.join(_o)


def m0366(c, V):
    # {{ trigger.to_state.state.split(',')[1] }}|{{ ora }}|lettura
    _o = []
    _o.extend((J.testo(J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ','), 1)), '|', J.testo(V['ora']), '|lettura'))
    return ''.join(_o)


def m0367(c, V):
    # {%- set da = trigger.from_state.state.split(',') if trigger.id == 'lettura' and trigger...
    v_da = v_a = v_fase = J.MANCANTE
    _o = []
    v_da = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) else [])
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_fase = c.oggetto(c.N('sensor.vmc_master_fase_riallineamento_al_riavvio'))
    if ((((J.f_length(J.leggi(v_da, 'da')) > 1) and (J.f_length(J.leggi(v_a, 'a')) > 1)) and (J.elemento(J.leggi(v_a, 'a'), 1) != J.elemento(J.leggi(v_da, 'da'), 1))) and (J.elemento(J.leggi(v_a, 'a'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])):
        _o.append(J.testo(((((V['spiegata'] < 0) and (not V['tasto_non_eseguito'])) and (J.f_length(V['troppo_presto']) == 0)) and (not V['arrivo_comando_gia_letto']))))
    elif (((((((J.f_length(J.leggi(v_a, 'a')) > 1) and (J.elemento(J.leggi(v_a, 'a'), 1) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007'])) and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') == 'unavailable')) and (V['ultima'] >= 0)) and (J.f_int(J.elemento(J.leggi(v_a, 'a'), 1)) != V['ultima'])) and (J.t_none(J.leggi(v_fase, 'fase')) or ((J.f_float(J.attributo(J.leggi(v_fase, 'fase'), 'state'), 0) == 0) and (J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed')) > J.as_timestamp(J.attributo(J.leggi(v_fase, 'fase'), 'last_changed')))))):
        _o.append(J.testo((((V['spiegata'] < 0) and (not V['tasto_non_eseguito'])) and (J.f_length(V['troppo_presto']) == 0))))
    else:
        _o.append('false')
    return ''.join(_o)


def m0368(c, V):
    # {%- set i = trigger.from_state.state.split(',')[1] | int -%} {%- set quando = as_timest...
    v_i = v_quando = v_ns = J.MANCANTE
    _o = []
    v_i = J.f_int(J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ','), 1))
    v_quando = J.f_round(J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed')), 1)
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext(V['letture'], J.Indefinito):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.f_string((J.leggi(v_quando, 'quando') if (J.attributo(v_loop_1, 'index0') == J.leggi(v_i, 'i')) else v_t_1))]))
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'l'), '|')))
    return ''.join(_o)


def m0369(c, V):
    # {%- set da = trigger.from_state.state.split(',') if trigger.id == 'lettura_fallita' and...
    v_da = J.MANCANTE
    _o = []
    v_da = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura_fallita') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) else [])
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'lettura_fallita') and (V['ultima'] < 0)) and (J.f_length(J.leggi(v_da, 'da')) > 1)) and (J.elemento(J.leggi(v_da, 'da'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']))))
    return ''.join(_o)


def m0370(c, V):
    # {{ latenza if latenza >= 0 else '' }}{%- for e in (in_viaggio + [[codici[trigger.event....
    _o = []
    _o.append(J.testo((V['latenza'] if (V['latenza'] >= 0) else '')))
    for v_e_1 in J.elemento((V['in_viaggio'] + [[J.elemento(V['codici'], J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'service')), V['ora'], False]]), slice((-15), None, None)):
        _o.extend(('|', J.testo(J.elemento(v_e_1, 0)), '@', J.testo(J.elemento(v_e_1, 1)), J.testo(('@' if J.elemento(v_e_1, 2) else ''))))
    return ''.join(_o)


def m0371(c, V):
    # {{ {'vmc_master_velocita_0': 0, 'vmc_master_velocita_1': 1, 'vmc_master_velocita_2': 2,...
    _o = []
    _o.append(J.testo({c.N('vmc_master_velocita_0'): 0, c.N('vmc_master_velocita_1'): 1, c.N('vmc_master_velocita_2'): 2, c.N('vmc_master_velocita_3'): 3, c.N('vmc_master_velocita_4'): 4, c.N('vmc_master_iperventilazione'): 5, c.N('vmc_master_notturna'): 6, c.N('vmc_master_freecooling'): 7}))
    return ''.join(_o)


def m0372(c, V):
    # {{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.append(J.testo(J.f_round(J.as_timestamp(c.now()), 1)))
    return ''.join(_o)


def m0373(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    _o.append(J.testo(J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))))
    return ''.join(_o)


def m0374(c, V):
    # {%- set r = states('input_text.vmc_master_ultime_letture_velocita').split('|') -%} {{ (...
    v_r = J.MANCANTE
    _o = []
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    _o.append(J.testo(J.f_list(J.f_map((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))))
    return ''.join(_o)


def m0375(c, V):
    # {%- set ns = namespace(i=-1, ts=0) -%} {%- for t in letture -%}{%- if t > ns.ts -%}{%- ...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(i=(-1), ts=0)
    for v_t_1, v_loop_1 in J.LoopContext(V['letture'], J.Indefinito):
        if (v_t_1 > J.attributo(J.leggi(v_ns, 'ns'), 'ts')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', v_t_1)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'i')))
    return ''.join(_o)


def m0376(c, V):
    # {{ states('input_text.vmc_master_comandi_in_viaggio').split('|')[0] | float(-1) }}
    _o = []
    _o.append(J.testo(J.f_float(J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0), (-1))))
    return ''.join(_o)


def m0377(c, V):
    # {%- set ns = namespace(l=[]) -%} {%- for e in states('input_text.vmc_master_comandi_in_...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(l=[])
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if ((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '1', '2', '3', '4', '5', '6', '7'])) and (J.f_round((V['ora'] - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)), 1) < 20)) and (((J.f_length(J.leggi(v_x_1, 'x')) == 2) or (V['latenza'] < 0)) or (J.f_round((V['ora'] - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)), 1) < J.f_round((V['latenza'] + 10), 1)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [[J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0)), J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0), (J.f_length(J.leggi(v_x_1, 'x')) == 3)]]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0378(c, V):
    # {%- set a = trigger.to_state.state.split(',') if trigger.id == 'lettura' and trigger.to...
    v_a = v_ns = J.MANCANTE
    _o = []
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_ns = J.namespace(l=[])
    for v_e_1 in V['in_viaggio']:
        if (((((J.f_length(J.leggi(v_a, 'a')) > 1) and (J.f_int(J.elemento(J.leggi(v_a, 'a'), 1), (-1)) == J.elemento(v_e_1, 0))) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) < 0.05)) and (V['latenza'] >= 0)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) < J.f_round((V['latenza'] - 1), 1))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [v_e_1]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0379(c, V):
    # {%- set a = trigger.to_state.state.split(',') if trigger.id == 'lettura' and trigger.to...
    v_a = v_ns = J.MANCANTE
    _o = []
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_ns = J.namespace(i=(-1), eseguito=False)
    for v_e_1, v_loop_1 in J.LoopContext(V['in_viaggio'], J.Indefinito):
        if (((J.attributo(J.leggi(v_ns, 'ns'), 'i') < 0) and (J.f_length(J.leggi(v_a, 'a')) > 1)) and (J.f_int(J.elemento(J.leggi(v_a, 'a'), 1), (-1)) == J.elemento(v_e_1, 0))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', (v_e_1 in V['troppo_presto']))
            if ((J.elemento(v_e_1, 2) and (V['latenza'] >= 0)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] + 1), 1))):
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if ((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) >= J.f_round(V['latenza'], 1))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if ((V['latenza'] < 0) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= 10)):
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if ((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) > 0)):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if (not J.attributo(J.leggi(v_ns, 'ns'), 'eseguito')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'i')))
    return ''.join(_o)


def m0380(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {%- set...
    v_s = v_ns = v_riportata_dopo = v_cong = v_t_cong = v_zero_nel_congelamento = J.MANCANTE
    _o = []
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_ns = J.namespace(t=False)
    v_riportata_dopo = ((((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.f_length(J.leggi(v_s, 's')) > 2)) and (J.f_round((J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_reported'), 0) - J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)), 2) >= 0.05))
    v_cong = c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_cong = (J.f_round(J.as_timestamp(J.attributo(J.leggi(v_cong, 'cong'), 'last_changed'), 0), 1) if (not J.t_none(J.leggi(v_cong, 'cong'))) else 0)
    v_zero_nel_congelamento = ((((J.f_length(J.leggi(v_s, 's')) > 2) and (J.elemento(J.leggi(v_s, 's'), 0) == '00000')) and (not J.t_none(J.leggi(v_cong, 'cong')))) and (((J.attributo(J.leggi(v_cong, 'cong'), 'state') == 'on') and (J.leggi(v_t_cong, 't_cong') <= J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0))) or ((J.attributo(J.leggi(v_cong, 'cong'), 'state') == 'off') and (J.leggi(v_t_cong, 't_cong') > J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)))))
    if (((((J.f_length(J.leggi(v_s, 's')) > 2) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (V['latenza'] >= 0)) and (not J.leggi(v_riportata_dopo, 'riportata_dopo'))) and (not J.leggi(v_zero_nel_congelamento, 'zero_nel_congelamento'))):
        for v_e_1 in V['in_viaggio']:
            if (((J.concat('0000', J.elemento(v_e_1, 0)) == J.elemento(J.leggi(v_s, 's'), 0)) and (J.f_abs((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0))) < 0.05)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) < J.f_round(V['latenza'], 1))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', True)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 't')))
    return ''.join(_o)


def m0381(c, V):
    # {%- set a = trigger.to_state.state.split(',') if trigger.id == 'lettura' and trigger.to...
    v_i = V.get('i', J.MANCANTE)
    v_t = V.get('t', J.MANCANTE)
    v_ts = V.get('ts', J.MANCANTE)
    v_a = v_s = J.MANCANTE
    _o = []
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    if ((((J.f_length(J.leggi(v_a, 'a')) > 1) and (J.elemento(J.leggi(v_a, 'a'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_length(J.leggi(v_s, 's')) > 2)) and (J.elemento(J.leggi(v_s, 's'), 0) != J.elemento(J.leggi(v_a, 'a'), 1))):
        v_i = J.f_int(J.elemento(J.leggi(v_a, 'a'), 1))
        v_t = J.elemento(V['comandi'], J.leggi(v_i, 'i'))
        v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
        _o.append(J.testo((((((J.leggi(v_t, 't') > 0) and (0 < J.f_round((V['ora'] - J.leggi(v_t, 't')), 1) <= 6)) and (J.f_round((J.elemento(V['letture'], J.leggi(v_i, 'i')) - J.leggi(v_t, 't')), 2) >= 0.05)) and (J.leggi(v_ts, 'ts') >= J.elemento(V['letture'], J.leggi(v_i, 'i')))) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_t, 't')), 1) <= 13))))
    else:
        _o.append(J.testo(False))
    return ''.join(_o)


def m0382(c, V):
    # {%- set p = (trigger.from_state.state if trigger.from_state is not none else '').split(...
    v_p = v_chiavi = v_inizio = v_t_inizio = v_ora = v_r = v_ns = v_memorie_pdr = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_inizio = (J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_inizio, 'inizio'))) else 0)
    v_ora = J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_ns = J.namespace(memoria='', letta=False, memoria_pdr='', t_memoria_pdr=0)
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    v_memorie_pdr = [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]
    for v_m_1, v_loop_1 in J.LoopContext(J.leggi(v_memorie_pdr, 'memorie_pdr'), J.Indefinito):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria_pdr', J.elemento(J.leggi(v_chiavi, 'chiavi'), J.attributo(v_loop_1, 'index0')))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't_memoria_pdr', J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0))
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if (J.leggi(v_ora, 'ora') <= J.f_float(v_x_1, 0) < J.leggi(v_t_inizio, 't_inizio')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'letta', True)
    if (((((((((V['codice'] == '00000') and (V['allerta_scelta'] == 'congelamento')) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria') != '')) and (V['ts_scelta'] >= J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1))) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (((J.leggi(v_ora, 'ora') > J.leggi(v_t_inizio, 't_inizio')) and (J.elemento(J.leggi(v_p, 'p'), 0) != '00000')) or (((((J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda') and ((J.elemento(J.leggi(v_p, 'p'), 0) != '00000') or (J.leggi(v_ora, 'ora') < J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1)))) and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.leggi(v_ora, 'ora')) <= 12)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'letta'))))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    elif (((((((((V['codice'] == '00000') and (V['allerta_scelta'] == 'pdr')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria_pdr') != '')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria_pdr'))) and ((J.leggi(v_ora, 'ora') > J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 't_memoria_pdr'), 1)) or (J.elemento(J.leggi(v_p, 'p'), 3) == 'pdr'))) and (c.is_state(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), "Se ne sconsiglia l'impiego") or ((V['ts_scelta'] - J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')), 'last_changed'), 0)) < J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16)))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    return ''.join(_o)


def m0383(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_scelta_prima_dello_zero ~ '_congelam...
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_congelamento')))
    return ''.join(_o)


def m0384(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_congelamento')), ',')))
    return ''.join(_o)


def m0385(c, V):
    # {{ qc1_scelta_prima_dello_zero != '' and allerta_scelta == 'congelamento' }}
    _o = []
    _o.append(J.testo(((V['qc1_scelta_prima_dello_zero'] != '') and (V['allerta_scelta'] == 'congelamento'))))
    return ''.join(_o)


def m0386(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_scelta_prima_dello_zero ~ '_un_solo_...
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_un_solo_avvio')))
    return ''.join(_o)


def m0387(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_un_solo_avvio', 'input_boolean.vmc_master...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_un_solo_avvio')), ',')))
    return ''.join(_o)


def m0388(c, V):
    # {{ qc1_scelta_prima_dello_zero != '' and allerta_scelta == 'pdr' }}
    _o = []
    _o.append(J.testo(((V['qc1_scelta_prima_dello_zero'] != '') and (V['allerta_scelta'] == 'pdr'))))
    return ''.join(_o)


def m0389(c, V):
    # {{ in_viaggio | length == 0 or nell_attesa_alla_scelta }}
    _o = []
    _o.append(J.testo(((J.f_length(V['in_viaggio']) == 0) or V['nell_attesa_alla_scelta'])))
    return ''.join(_o)


def m0390(c, V):
    # {%- set p = (trigger.from_state.state if trigger.from_state is not none else '').split(...
    v_p = v_chiavi = v_inizio = v_t_inizio = v_ora = v_r = v_ns = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_inizio = (J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_inizio, 'inizio'))) else 0)
    v_ora = J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_ns = J.namespace(memoria='', letta=False)
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if (J.leggi(v_ora, 'ora') <= J.f_float(v_x_1, 0) < J.leggi(v_t_inizio, 't_inizio')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'letta', True)
    if ((((((((((((((((V['qc1_scelta_prima_dello_zero'] == '') and (V['codice'] == '00000')) and (V['allerta_scelta'] == '')) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria') != '')) and (V['ts_scelta'] >= J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1))) and ((J.leggi(v_t_inizio, 't_inizio') - V['ts_scelta']) <= 1)) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and ((J.elemento(J.leggi(v_p, 'p'), 0) != '00000') or (J.leggi(v_ora, 'ora') < J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1)))) and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.leggi(v_ora, 'ora')) <= 12)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'letta'))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    return ''.join(_o)


def m0391(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_zero_all_inizio ~ '_congelamento' }}
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_zero_all_inizio'], '_congelamento')))
    return ''.join(_o)


def m0392(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['qc1_zero_all_inizio'], '_congelamento')), ',')))
    return ''.join(_o)


def m0393(c, V):
    # {{ qc1_zero_all_inizio != '' }}
    _o = []
    _o.append(J.testo((V['qc1_zero_all_inizio'] != '')))
    return ''.join(_o)


def m0394(c, V):
    # {%- set fonte = trigger.to_state.state.split('|')[2] -%} {%- set inquinanti = is_state(...
    v_fonte = v_inquinanti = v_umidita = v_avvio = J.MANCANTE
    _o = []
    v_fonte = J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2)
    v_inquinanti = (c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))
    v_umidita = (c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on'))
    v_avvio = (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0) if J.leggi(v_inquinanti, 'inquinanti') else (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) if J.leggi(v_umidita, 'umidita') else 0))
    _o.append(J.testo((((((V['codice'] == '00000') and (V['allerta_scelta'] == '')) and (J.leggi(v_avvio, 'avvio') > 0)) and (J.f_round((J.f_round(J.leggi(v_avvio, 'avvio'), 1) - V['ts_scelta']), 1) == 0)) and ((J.leggi(v_fonte, 'fonte') == 'lettura') or ((J.leggi(v_fonte, 'fonte') == 'scheda') and ((J.leggi(v_avvio, 'avvio') - J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed'), 0)) >= 0.05))))))
    return ''.join(_o)


def m0395(c, V):
    # {%- set fh = states.input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_pe...
    v_fh = v_fc = J.MANCANTE
    _o = []
    v_fh = c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'))
    v_fc = c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'))
    _o.append(J.testo((((((((V['codice'] == '00000') and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'lettura')) and (not J.t_none(J.leggi(v_fh, 'fh')))) and (not J.t_none(J.leggi(v_fc, 'fc')))) and (J.attributo(J.leggi(v_fh, 'fh'), 'state') == 'off')) and (J.attributo(J.leggi(v_fc, 'fc'), 'state') == 'off')) and (0 <= J.f_round((J.f_round(J.f_max([J.as_timestamp(J.attributo(J.leggi(v_fh, 'fh'), 'last_changed'), 0), J.as_timestamp(J.attributo(J.leggi(v_fc, 'fc'), 'last_changed'), 0)]), 1) - V['ts_scelta']), 1) <= 0.1))))
    return ''.join(_o)


def m0396(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_finestra = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_finestra = (8 if (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda') else 13)
    v_ns = J.namespace(l=[], senza=[])
    if (J.f_length(V['in_viaggio']) > 0):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', V['in_viaggio'])
    else:
        for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else []), J.Indefinito):
            if ((J.attributo(v_loop_1, 'index0') != V['indice']) and (0 <= J.f_round((V['ts_scelta'] - J.f_float(v_t_1, 0)), 1) <= J.leggi(v_finestra, 'finestra'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    for v_i_1 in J.attributo(J.leggi(v_ns, 'ns'), 'l'):
        if ((not ((V['zero_in_uso_all_avvio'] and (J.f_length(J.leggi(v_c, 'c')) == 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(v_i_1)), 0) - V['ts_scelta']), 1) == 0))) and (not (((V['zero_vista_dalla_ripresa_free'] and (J.f_int(v_i_1) == 7)) and (J.f_length(J.leggi(v_c, 'c')) == 8)) and (0 <= J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(v_i_1)), 0) - V['ts_scelta']), 1) <= 0.1)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'senza', (J.attributo(J.leggi(v_ns, 'ns'), 'senza') + [v_i_1]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'senza')))
    return ''.join(_o)


def m0397(c, V):
    # {{ codice == '00000' and allerta_scelta == '' and (is_state('input_boolean.vmc_master_s...
    _o = []
    _o.append(J.testo(((((V['codice'] == '00000') and (V['allerta_scelta'] == '')) and (c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') or (c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on')))) and (not ((J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1) or (J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1))))))
    return ''.join(_o)


def m0398(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if ((J.f_length(J.leggi(v_c, 'c')) == 8) and (not V['zero_vista'])) else []), J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.f_float(v_t_1, 0) >= V['ts_scelta'])):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0399(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(ultimo=(J.f_float(J.elemento((J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), '|') + ['', '0']), 1), 0) if (J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0) else 0))
    for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else []), J.Indefinito):
        if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')))
    return ''.join(_o)


def m0400(c, V):
    # {{ in_viaggio | length > 0 or tasto_prima_in_viaggio | int(-1) >= 0 or qc5_dopo_lo_scad...
    _o = []
    _o.append(J.testo((((J.f_length(V['in_viaggio']) > 0) or (J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0)) or (V['qc5_dopo_lo_scadere'] != ''))))
    return ''.join(_o)


def m0401(c, V):
    # {%- set avvio = states('input_select.vmc_master_speed_umidita') -%} {%- set nomi = ['Ve...
    v_memorie = V.get('memorie', J.MANCANTE)
    v_avvio = v_nomi = v_avvio_umidita = v_ns = v_ripristino_nello_stesso_decimo = J.MANCANTE
    _o = []
    v_avvio = c.states(c.N('select.vmc_master_speed_umidita'))
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_avvio_umidita = ((((c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (V['ts_scelta'] >= J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita')), 'last_changed'), 0))) and (J.elemento(J.leggi(v_nomi, 'nomi'), V['indice']) in (['Free Cooling', 'Velocità 1'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.leggi(v_avvio, 'avvio')]))) and ((c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on') and (not (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'on') and (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))))) or ((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)))))
    if (V['allerta_scelta'] == 'delta'):
        v_memorie = [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'))]
    elif (V['allerta_scelta'] == 'pdr'):
        v_memorie = [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]
    else:
        v_memorie = []
    v_ns = J.namespace(accesa=False, spenta=0)
    for v_m_1 in J.leggi(v_memorie, 'memorie'):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'accesa', True)
        if (not J.t_none(v_m_1)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spenta', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
    v_ripristino_nello_stesso_decimo = ((((J.f_length(J.leggi(v_memorie, 'memorie')) > 0) and (not J.attributo(J.leggi(v_ns, 'ns'), 'accesa'))) and (J.f_round((J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), 1) - V['ts_scelta']), 1) == 0)) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda'))
    _o.append(J.testo(((V['qc5_dopo_lo_scadere'] != '') or (not ((((((V['allerta_scelta'] == 'delta') and (V['codice'] == '00001')) and (not c.is_state(c.N('sensor.vmc_master_delta_temp_verifica_soglia'), 'Si'))) or (((V['allerta_scelta'] == 'pdr') and (V['codice'] == '00000')) and (not c.is_state(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), "Se ne sconsiglia l'impiego")))) and (not J.leggi(v_ripristino_nello_stesso_decimo, 'ripristino_nello_stesso_decimo'))) or J.leggi(v_avvio_umidita, 'avvio_umidita'))))))
    return ''.join(_o)


def m0402(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if ((J.f_length(J.leggi(v_c, 'c')) == 8) and (J.attributo(V['repeat'], 'index') == 1)) else []), J.Indefinito):
        if (((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['in_viaggio'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) == 0)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0403(c, V):
    # {{ zero_vista and not (((as_timestamp(states.input_boolean.vmc_master_congelamento_veri...
    _o = []
    _o.append(J.testo((V['zero_vista'] and (not ((J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1) or (J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1))))))
    return ''.join(_o)


def m0404(c, V):
    # {{ in_viaggio + ([] if zero_vista or zero_in_uso_all_avvio else nello_stesso_istante) }}
    _o = []
    _o.append(J.testo((V['in_viaggio'] + ([] if (V['zero_vista'] or V['zero_in_uso_all_avvio']) else V['nello_stesso_istante']))))
    return ''.join(_o)


def m0405(c, V):
    # {{ pari_alla_scelta + ([] if zero_vista or zero_in_uso_all_avvio else nello_stesso_ista...
    _o = []
    _o.append(J.testo((V['pari_alla_scelta'] + ([] if (V['zero_vista'] or V['zero_in_uso_all_avvio']) else V['nello_stesso_istante']))))
    return ''.join(_o)


def m0406(c, V):
    # {{ [invio_in_viaggio | float(0), ts_scelta] | max if nello_stesso_istante | length > 0 ...
    _o = []
    _o.append(J.testo((J.f_max([J.f_float(V['invio_in_viaggio'], 0), V['ts_scelta']]) if (((J.f_length(V['nello_stesso_istante']) > 0) and (not V['zero_vista'])) and (not V['zero_in_uso_all_avvio'])) else V['invio_in_viaggio'])))
    return ''.join(_o)


def m0407(c, V):
    # {%- set ns = namespace(t=0, accesa=false, spenta=0) -%} {%- if qc5_dopo_lo_scadere == '...
    v_s = V.get('s', J.MANCANTE)
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(t=0, accesa=False, spenta=0)
    if (V['qc5_dopo_lo_scadere'] == 'delta'):
        v_s = c.oggetto(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'))
        if ((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') == 'off')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0))
    elif (V['qc5_dopo_lo_scadere'] == 'pdr'):
        for v_m_1 in [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]:
            if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'accesa', True)
            if (not J.t_none(v_m_1)):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'spenta', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
        if (not J.attributo(J.leggi(v_ns, 'ns'), 'accesa')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.attributo(J.leggi(v_ns, 'ns'), 'spenta'))
    elif (V['qc5_dopo_lo_scadere'] in ['umidita_fine', 'umidita_avvio']):
        v_s = c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'))
        if ((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') == ('off' if (V['qc5_dopo_lo_scadere'] == 'umidita_fine') else 'on'))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 't')))
    return ''.join(_o)


def m0408(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if ((J.f_length(J.leggi(v_c, 'c')) == 8) and (V['qc5_dopo_lo_scadere'] != '')) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['in_viaggio'])) and (J.f_float(v_t_1, 0) > (V['ts_scelta'] - 0.05))) and ((J.f_float(V['qc5_ora_dell_evento'], 0) == 0) or (J.f_float(v_t_1, 0) <= (J.f_float(V['qc5_ora_dell_evento'], 0) + 0.15)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0409(c, V):
    # {{ in_viaggio + qc5_comandi_dell_evento }}
    _o = []
    _o.append(J.testo((V['in_viaggio'] + V['qc5_comandi_dell_evento'])))
    return ''.join(_o)


def m0410(c, V):
    # {{ pari_alla_scelta + qc5_comandi_dell_evento }}
    _o = []
    _o.append(J.testo((V['pari_alla_scelta'] + V['qc5_comandi_dell_evento'])))
    return ''.join(_o)


def m0411(c, V):
    # {{ [invio_in_viaggio | float(0), as_timestamp(now())] | max if qc5_dopo_lo_scadere != '...
    _o = []
    _o.append(J.testo((J.f_max([J.f_float(V['invio_in_viaggio'], 0), J.as_timestamp(c.now())]) if (((V['qc5_dopo_lo_scadere'] != '') and (J.f_float(V['qc5_ora_dell_evento'], 0) == 0)) and (J.attributo(V['repeat'], 'index') <= 15)) else V['invio_in_viaggio'])))
    return ''.join(_o)


def m0412(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = v_lettura = v_letta_dalle = v_nomi = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(ultimo=V['invio_in_viaggio'], nuovo=False)
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else []), J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (not ((J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0'))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['pari_alla_scelta'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) > (1 if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']) else 0))) and (not (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'nuovo', True)
    _o.append(J.testo(((J.attributo(J.leggi(v_ns, 'ns'), 'nuovo') or ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')) >= 8)) or (J.attributo(V['repeat'], 'index') >= 30))))
    return ''.join(_o)
