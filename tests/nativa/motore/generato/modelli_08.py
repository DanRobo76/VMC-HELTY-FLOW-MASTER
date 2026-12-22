"""Modelli Jinja del package, tradotti in Python (parte 8 di 11).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0676(c, V):
    # {{ ( states('input_boolean.vmc_master_spia_co2_o_voc') == 'off' and states('input_boole...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')))))
    return ''.join(_o)


def m0677(c, V):
    # {{ states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' and (...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and ((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) != 'ON-Line') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Non disponibile')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'on')))))
    return ''.join(_o)


def m0678(c, V):
    # {{ [0, 5.05 - (as_timestamp(now()) - ora_invio_comando)] | max | round(2) }}
    _o = []
    _o.append(J.testo(J.f_round(J.f_max([0, (5.05 - (J.as_timestamp(c.now()) - V['ora_invio_comando']))]), 2)))
    return ''.join(_o)


def m0679(c, V):
    # {{ states('sensor.vmc_master_status_ip_interfaccia') == 'ON-Line' and states('sensor.vm...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')))))
    return ''.join(_o)


def m0680(c, V):
    # {{ states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')))
    return ''.join(_o)


def m0681(c, V):
    # {{ not (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' ...
    _o = []
    _o.append(J.testo((not ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and ((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) != 'ON-Line') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Non disponibile')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'on'))))))
    return ''.join(_o)


def m0682(c, V):
    # {{ (trigger.id == 'Black-Out Scelta Vel. 0' or (trigger.id == 'Black-Out Scelta Lettura...
    _o = []
    _o.append(J.testo(((((((((((((J.attributo(V['trigger'], 'id') == 'Black-Out Scelta Vel. 0') or (((J.attributo(V['trigger'], 'id') == 'Black-Out Scelta Lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) and (J.attributo(J.attributo(V['trigger'], 'to_state'), 'state') == 'Velocità 0'))) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off'))))
    return ''.join(_o)


def m0683(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and (is_state('sensor.vmc_...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta')))))
    return ''.join(_o)


def m0684(c, V):
    # {%- set da = trigger.from_state.state.split(',') if trigger.platform == 'state' and tri...
    v_da = v_a = v_spie = v_codici_lettura = v_codici_tasto = v_x = v_fase = v_c = v_inizio = v_k = v_att = J.MANCANTE
    _o = []
    v_da = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'platform') == 'state') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) else [])
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'platform') == 'state') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_spie = {'00000': '0', '00001': '1', '00002': '2', '00003': '3', '00004': '4', '00005': 'iperventilazione', '00006': 'notturna', '00007': 'freecooling'}
    v_codici_lettura = {'Velocità 0': '00000', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006', 'Free Cooling': '00007'}
    v_codici_tasto = {'Black-Out Scelta Vel. 0': '00000', 'Black-Out Scelta Vel. 1': '00001', 'Black-Out Scelta Vel. 2': '00002', 'Black-Out Scelta Vel. 3': '00003', 'Black-Out Scelta Vel. 4': '00004', 'Black-Out Scelta Iperventilazione': '00005', 'Black-Out Scelta Notturna': '00006'}
    v_x = (J.chiama(J.attributo(J.leggi(v_codici_tasto, 'codici_tasto'), 'get'), J.attributo(V['trigger'], 'id'), '') if (J.attributo(V['trigger'], 'platform') == 'event') else (J.chiama(J.attributo(J.leggi(v_codici_lettura, 'codici_lettura'), 'get'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '') if (J.attributo(V['trigger'], 'id') == 'Black-Out Scelta Lettura') else ('00001' if ((J.f_length(J.leggi(v_a, 'a')) > 1) and (J.elemento(J.leggi(v_a, 'a'), 1) == '00001')) else '')))
    v_fase = c.oggetto(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio'))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_inizio = J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)
    v_k = (J.f_int(J.leggi(v_x, 'x'), (-1)) if ((J.leggi(v_x, 'x') in J.leggi(v_spie, 'spie')) and (J.leggi(v_x, 'x') != '00001')) else (-1))
    v_att = J.namespace(n=0)
    for v_e_1 in [c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]:
        if c.is_state(v_e_1, 'on'):
            J.imposta_ns(J.leggi(v_att, 'att'), 'n', (J.attributo(J.leggi(v_att, 'att'), 'n') + 1))
    _o.append(J.testo((((((J.leggi(v_x, 'x') in J.leggi(v_spie, 'spie')) and ((((J.attributo(V['trigger'], 'platform') == 'event') and (not J.t_none(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'context'), 'user_id')))) or (((((J.attributo(V['trigger'], 'id') == 'Black-Out Scelta Vel. 1') and (J.attributo(V['trigger'], 'platform') == 'state')) and (J.f_length(J.leggi(v_da, 'da')) > 1)) and (J.f_length(J.leggi(v_a, 'a')) > 1)) and (J.elemento(J.leggi(v_da, 'da'), 1) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007']))) or ((((((J.attributo(V['trigger'], 'id') == 'Black-Out Scelta Lettura') and (J.attributo(V['trigger'], 'platform') == 'state')) and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') != J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'))) and (J.t_none(J.leggi(v_fase, 'fase')) or (J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')) > J.as_timestamp(J.attributo(J.leggi(v_fase, 'fase'), 'last_changed'))))) and (not (((((J.leggi(v_k, 'k') >= 0) and (J.f_length(J.leggi(v_c, 'c')) == 8)) and (J.leggi(v_inizio, 'inizio') > 0)) and (J.leggi(v_inizio, 'inizio') < J.f_float(J.elemento(J.leggi(v_c, 'c'), J.leggi(v_k, 'k')), 0) < J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')))) and (J.attributo(J.leggi(v_att, 'att'), 'n') > 0)))))) and (((J.attributo(V['trigger'], 'platform') == 'event') or c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) or (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', '']))) and ((((J.leggi(v_x, 'x') == '00001') or (J.attributo(V['trigger'], 'platform') != 'event')) or c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) or (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', '']))) and (((((((((((((((((c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), J.elemento(J.leggi(v_spie, 'spie'), J.leggi(v_x, 'x'))), 'off') and (((((((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2))) or ((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'on') and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))))
    return ''.join(_o)


def m0685(c, V):
    # {{ is_state('sensor.vmc_master_status_ventola_lettura_codice_interpretato', 'Velocità 0...
    _o = []
    _o.append(J.testo(((((((((((c.is_state(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'), 'Velocità 0') and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off'))))
    return ''.join(_o)


def m0686(c, V):
    # {%- set vel = states.sensor.vmc_master_status_ventola_lettura_codice_interpretato -%} {...
    v_vel = v_rete = v_fase = v_k = v_c = v_inizio = v_att = J.MANCANTE
    _o = []
    v_vel = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_rete = c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia'))
    v_fase = c.oggetto(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio'))
    v_k = J.chiama(J.attributo({'Velocità 0': 0, 'Velocità 2': 2, 'Velocità 3': 3, 'Velocità 4': 4, 'Iperventilazione': 5, 'Notturna': 6, 'Free Cooling': 7}, 'get'), c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), (-1))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_inizio = J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)
    v_att = J.namespace(n=0)
    for v_e_1 in [c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_co2_o_voc'), c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')]:
        if c.is_state(v_e_1, 'on'):
            J.imposta_ns(J.leggi(v_att, 'att'), 'n', (J.attributo(J.leggi(v_att, 'att'), 'n') + 1))
    _o.append(J.testo(((((((not J.t_none(J.leggi(v_vel, 'vel'))) and (not J.t_none(J.leggi(v_rete, 'rete')))) and (J.attributo(J.leggi(v_vel, 'vel'), 'state') not in ['Velocità 1', 'Non disponibile', 'unknown', 'unavailable', ''])) and (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed')) > (J.as_timestamp(J.attributo(J.leggi(v_rete, 'rete'), 'last_changed')) - 20))) and (J.t_none(J.leggi(v_fase, 'fase')) or (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed')) > J.as_timestamp(J.attributo(J.leggi(v_fase, 'fase'), 'last_changed'))))) and (not (((((J.leggi(v_k, 'k') >= 0) and (J.f_length(J.leggi(v_c, 'c')) == 8)) and (J.leggi(v_inizio, 'inizio') > 0)) and (J.leggi(v_inizio, 'inizio') < J.f_float(J.elemento(J.leggi(v_c, 'c'), J.leggi(v_k, 'k')), 0) < J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed')))) and (J.attributo(J.leggi(v_att, 'att'), 'n') > 0))))))
    return ''.join(_o)


def m0687(c, V):
    # {%- set ora = as_timestamp(now()) -%} {%- set chiavi = ['0', '1', '2', '3', '4', 'nottu...
    v_s = V.get('s', J.MANCANTE)
    v_c = V.get('c', J.MANCANTE)
    v_v = V.get('v', J.MANCANTE)
    v_rientro = V.get('rientro', J.MANCANTE)
    v_ora = v_chiavi = v_comandi = v_ns = v_mem = v_nomi_bo = v_bo = v_free = J.MANCANTE
    _o = []
    v_ora = J.as_timestamp(c.now())
    v_chiavi = ['0', '1', '2', '3', '4', 'notturna', 'iperventilazione', 'freecooling']
    v_comandi = ['velocita_0', 'velocita_1', 'velocita_2', 'velocita_3', 'velocita_4', 'notturna', 'iperventilazione', '']
    v_ns = J.namespace(attive=0, finite=0, k=(-1), altro=False)
    v_mem = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_umidita_velocita_'), v_k_1), 'on'):
            J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(v_loop_1, 'index0'))
    v_nomi_bo = {'Velocità 0': 0, 'Velocità 1': 1, 'Velocità 2': 2, 'Velocità 3': 3, 'Velocità 4': 4, 'Notturna': 5, 'Iperventilazione': 6, 'Free Cool./Heat.': 7}
    v_bo = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1), 'on'):
            J.imposta_ns(J.leggi(v_bo, 'bo'), 'k', J.attributo(v_loop_1, 'index0'))
    if ((((J.attributo(J.leggi(v_mem, 'mem'), 'k') < 0) and c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on')) and (J.attributo(J.leggi(v_bo, 'bo'), 'k') >= 0)) and (J.attributo(J.leggi(v_bo, 'bo'), 'k') != J.chiama(J.attributo(J.leggi(v_nomi_bo, 'nomi_bo'), 'get'), c.states(c.N('input_select.vmc_master_speed_umidita')), (-1)))):
        J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(J.leggi(v_bo, 'bo'), 'k'))
    if (c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') or (J.attributo(J.leggi(v_mem, 'mem'), 'k') >= 0)):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'attive', (J.attributo(J.leggi(v_ns, 'ns'), 'attive') + 1))
        v_s = c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita'))
        if (((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') not in ['Allerta', 'unknown', 'unavailable'])) and ((J.leggi(v_ora, 'ora') - J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0)) >= J.f_float(c.states(c.N('input_number.vmc_master_attesa_umidita_fine')), 28))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'finite', (J.attributo(J.leggi(v_ns, 'ns'), 'finite') + 1))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'k', J.attributo(J.leggi(v_mem, 'mem'), 'k'))
    v_mem = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_co2_o_voc'), 'on'):
            J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(v_loop_1, 'index0'))
    if c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'):
        J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', 0)
    if ((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') or (J.attributo(J.leggi(v_mem, 'mem'), 'k') >= 0)) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'attive', (J.attributo(J.leggi(v_ns, 'ns'), 'attive') + 1))
        v_c = c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2'))
        v_v = c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc'))
        v_rientro = J.f_max([(J.as_timestamp(J.attributo(J.leggi(v_c, 'c'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_c, 'c'))) else 0), (J.as_timestamp(J.attributo(J.leggi(v_v, 'v'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_v, 'v'))) else 0)])
        if (((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) != 'Allerta') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) != 'Allerta')) and (J.leggi(v_rientro, 'rientro') > 0)) and ((J.leggi(v_ora, 'ora') - J.leggi(v_rientro, 'rientro')) >= J.f_float(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8))) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'finite', (J.attributo(J.leggi(v_ns, 'ns'), 'finite') + 1))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'k', J.attributo(J.leggi(v_mem, 'mem'), 'k'))
    v_mem = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_un_solo_avvio'), 'on'):
            J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(v_loop_1, 'index0'))
    if (J.attributo(J.leggi(v_mem, 'mem'), 'k') >= 0):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'attive', (J.attributo(J.leggi(v_ns, 'ns'), 'attive') + 1))
        v_s = c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'))
        if (((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') not in ["Se ne sconsiglia l'impiego", 'unknown', 'unavailable'])) and ((J.leggi(v_ora, 'ora') - J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0)) >= J.f_float(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'finite', (J.attributo(J.leggi(v_ns, 'ns'), 'finite') + 1))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'k', J.attributo(J.leggi(v_mem, 'mem'), 'k'))
    v_mem = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(v_loop_1, 'index0'))
    if (c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on') or (J.attributo(J.leggi(v_mem, 'mem'), 'k') >= 0)):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'attive', (J.attributo(J.leggi(v_ns, 'ns'), 'attive') + 1))
        v_s = c.oggetto(c.N('sensor.vmc_master_congelamento_verifica_soglia'))
        if ((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') not in ['Si', 'unknown', 'unavailable'])):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'finite', (J.attributo(J.leggi(v_ns, 'ns'), 'finite') + 1))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'k', J.attributo(J.leggi(v_mem, 'mem'), 'k'))
    v_mem = J.namespace(k=(-1))
    for v_k_1, v_loop_1 in J.LoopContext(J.leggi(v_chiavi, 'chiavi'), J.Indefinito):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_delta_temp_verifica_soglia_valore'), 'on'):
            J.imposta_ns(J.leggi(v_mem, 'mem'), 'k', J.attributo(v_loop_1, 'index0'))
    if (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.attributo(J.leggi(v_mem, 'mem'), 'k') >= 0)):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'attive', (J.attributo(J.leggi(v_ns, 'ns'), 'attive') + 1))
        v_s = c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia'))
        if (((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') not in ['Si', 'unknown', 'unavailable'])) and ((J.leggi(v_ora, 'ora') - J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0)) >= J.f_float(c.states(c.N('input_number.vmc_master_attesa_delta_fine')), 4))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'finite', (J.attributo(J.leggi(v_ns, 'ns'), 'finite') + 1))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'k', J.attributo(J.leggi(v_mem, 'mem'), 'k'))
    v_free = (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))
    _o.append(J.testo((J.elemento(J.leggi(v_comandi, 'comandi'), J.attributo(J.leggi(v_ns, 'ns'), 'k')) if ((((J.attributo(J.leggi(v_ns, 'ns'), 'attive') == 1) and (J.attributo(J.leggi(v_ns, 'ns'), 'finite') == 1)) and (J.attributo(J.leggi(v_ns, 'ns'), 'k') >= 0)) and (not J.leggi(v_free, 'free'))) else '')))
    return ''.join(_o)


def m0688(c, V):
    # {{ {'velocita_0': 'Velocità 0', 'velocita_1': 'Velocità 1', 'velocita_2': 'Velocità 2',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'velocita_0': 'Velocità 0', 'velocita_1': 'Velocità 1', 'velocita_2': 'Velocità 2', 'velocita_3': 'Velocità 3', 'velocita_4': 'Velocità 4', 'notturna': 'Notturna', 'iperventilazione': 'Iperventilazione'}, 'get'), V['comando_fine_allerta'], '')))
    return ''.join(_o)


def m0689(c, V):
    # shell_command.vmc_master_{{ comando_fine_allerta }}
    _o = []
    _o.extend((c.N('shell_command.vmc_master_'), J.testo(V['comando_fine_allerta'])))
    return ''.join(_o)


def m0690(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == nome_fine_...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['nome_fine_allerta']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0691(c, V):
    # {{ not (is_state('sensor.vmc_master_status_ventola', 'unavailable') and is_state('input...
    _o = []
    _o.append(J.testo((not ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0692(c, V):
    # {{ nome_fine_allerta != '' }}
    _o = []
    _o.append(J.testo((V['nome_fine_allerta'] != '')))
    return ''.join(_o)


def m0693(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0694(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0695(c, V):
    # {{ not (states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr') == 'on' an...
    _o = []
    _o.append(J.testo((not ((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")))))
    return ''.join(_o)


def m0696(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0697(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0698(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0699(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0700(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0701(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0702(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0703(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0704(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0705(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0706(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0707(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0708(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0709(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0710(c, V):
    # {{ ( ( states('input_boolean.vmc_master_spia_co2_o_voc')== 'on'and states('input_boolea...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))))
    return ''.join(_o)


def m0711(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'off') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')))
    return ''.join(_o)


def m0712(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') not in ['Velo...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in ['Velocità 0', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0713(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != vel_prima_...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0714(c, V):
    # {{ not( ( states('input_boolean.vmc_master_spia_co2_o_voc')== 'on'and states('input_boo...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on'))))))
    return ''.join(_o)


def m0715(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0716(c, V):
    # {{ (states('input_boolean.vmc_master_spia_co2_o_voc')=='on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0717(c, V):
    # {{ (states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_boolean....
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0718(c, V):
    # {{ ( states('input_boolean.vmc_master_spia_co2_o_voc')=='on' and states('input_boolean....
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0719(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') == 'on' ...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))))
    return ''.join(_o)


def m0720(c, V):
    # {{ (states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia') == 'on'...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'on') or (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on')))))
    return ''.join(_o)


def m0721(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_1') == 'on' or states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on'))))
    return ''.join(_o)


def m0722(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_2') == 'on' or states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))))
    return ''.join(_o)


def m0723(c, V):
    # {{ states('sensor.vmc_master_status_ventola') in ['unavailable', 'unknown', ''] and ( s...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola')) in ['unavailable', 'unknown', '']) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on')))))
    return ''.join(_o)


def m0724(c, V):
    # {{ states('input_number.vmc_master_fase_riallineamento_al_riavvio') | float(0) >= 1 and...
    _o = []
    _o.append(J.testo((((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 1) and (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) <= 3)) and (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed') - J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))))
    return ''.join(_o)


def m0725(c, V):
    # {{ as_timestamp(states.input_boolean.vmc_master_spia_calendario_comando_non_eseguito.la...
    _o = []
    _o.append(J.testo((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')))) else 0)))
    return ''.join(_o)


def m0726(c, V):
    # {{ states('sensor.vmc_master_status_ip_interfaccia') == 'ON-Line' and states('input_boo...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))))
    return ''.join(_o)


def m0727(c, V):
    # {{ comando_non_eseguito_dalle }}
    _o = []
    _o.append(J.testo(V['comando_non_eseguito_dalle']))
    return ''.join(_o)


def m0728(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_1') == 'off' and states('inp...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))))
    return ''.join(_o)


def m0729(c, V):
    # {{ states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia') == 'off'...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))))
    return ''.join(_o)


def m0730(c, V):
    # {% set codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '...
    v_codici = v_lettura = J.MANCANTE
    _o = []
    v_codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Cooling'}
    _o.append(' ')
    v_lettura = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',')
    _o.extend((' ', J.testo(((((J.f_length(J.leggi(v_lettura, 'lettura')) > 1) and (J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.elemento(J.leggi(v_lettura, 'lettura'), 1), 'Non disponibile') == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) <= J.f_float(V['comando_non_eseguito_dalle'], 0))))))
    return ''.join(_o)


def m0731(c, V):
    # {{ not (states('input_boolean.vmc_master_spia_co2_o_voc') == 'on' and (states('input_bo...
    _o = []
    _o.append(J.testo((not ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on') or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off'))))))
    return ''.join(_o)


def m0732(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc') == 'on' and (states('input_boolean...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on') or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off')))))
    return ''.join(_o)


def m0733(c, V):
    # {{ (states('input_text.vmc_master_comando_non_eseguito') ~ '|0').split('|') }}
    _o = []
    _o.append(J.testo(J.chiama(J.attributo(J.concat(c.states(c.N('input_text.vmc_master_comando_non_eseguito')), '|0'), 'split'), '|')))
    return ''.join(_o)


def m0734(c, V):
    # {{ comando_non_eseguito[0] }}
    _o = []
    _o.append(J.testo(J.elemento(V['comando_non_eseguito'], 0)))
    return ''.join(_o)


def m0735(c, V):
    # {{ comando_non_eseguito[1] | float(0) }}
    _o = []
    _o.append(J.testo(J.f_float(J.elemento(V['comando_non_eseguito'], 1), 0)))
    return ''.join(_o)


def m0736(c, V):
    # {{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'notturna', 'Iperventilazione': 'iperventilazione', 'Free Cooling': 'freecooling'}, 'get'), J.elemento(V['comando_non_eseguito'], 0), '')))
    return ''.join(_o)


def m0737(c, V):
    # {%- set vel = states.sensor.vmc_master_status_ventola_lettura_codice_interpretato -%} {...
    v_vel = J.MANCANTE
    _o = []
    v_vel = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    _o.append(J.testo((((((((V['comando_vmc'] != '') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (not J.t_none(J.leggi(v_vel, 'vel')))) and (J.attributo(J.leggi(v_vel, 'vel'), 'state') != V['velocita_del_comando'])) and (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed'), 0) <= V['comando_non_eseguito_dalle']))))
    return ''.join(_o)


def m0738(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == velocita_d...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_del_comando']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0739(c, V):
    # {{ velocita_del_comando }}|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend((J.testo(V['velocita_del_comando']), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0740(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == veloc...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_del_comando']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0741(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_calendario_black_out', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'on')))
    return ''.join(_o)


def m0742(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Lun...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Lunedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Lunedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_lunedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_lunedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0743(c, V):
    # {{ (states('input_text.vmc_master_ultima_scelta_utente').split('|')[0:3] | join('|')) ~...
    _o = []
    _o.append(J.testo(J.concat(J.f_join(J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(0, 3, None)), '|'), '|calendario')))
    return ''.join(_o)


def m0744(c, V):
    # {%- set p = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {{ qe4_...
    v_p = J.MANCANTE
    _o = []
    v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    _o.append(J.testo(((V['qe4_qe6'] == 'A') and ((J.f_length(J.leggi(v_p, 'p')) == 3) or ((J.f_length(J.leggi(v_p, 'p')) == 4) and (J.elemento(J.leggi(v_p, 'p'), 3) in ['congelamento', 'delta', 'pdr']))))))
    return ''.join(_o)


def m0745(c, V):
    # {{ (states('sensor.vmc_master_alert_monitoraggio_co2') == 'Allerta' or states('sensor.v...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (not V['black_out_durante_la_fascia']))))
    return ''.join(_o)


def m0746(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Mar...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Martedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Martedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_martedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_martedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0747(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Mer...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Mercoledi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Mercoledi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_mercoledi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_mercoledi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0748(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Gio...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Giovedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Giovedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_giovedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_giovedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0749(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Ven...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Venerdi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Venerdi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_venerdi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_venerdi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0750(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Sab...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Sabato') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Sabato')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_sabato_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_sabato_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0751(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Dom...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Domenica') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Domenica')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_domenica_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_domenica_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0752(c, V):
    # {{ states('sensor.vmc_master_nome_status') not in ["sconosciuto", "unknown", "", none, ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_nome_status')) not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m0753(c, V):
    # {%- set ora = as_timestamp(now()) -%} {%- set spente = [as_timestamp(states.input_boole...
    v_ora = v_spente = v_attesa = v_scelta = v_resto = J.MANCANTE
    _o = []
    v_ora = J.as_timestamp(c.now())
    v_spente = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed'), 0)])
    v_attesa = J.f_float(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio')), 8)
    v_scelta = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_resto = ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) + J.leggi(v_attesa, 'attesa')) - J.leggi(v_ora, 'ora'))
    _o.append(J.testo((J.f_round(J.leggi(v_resto, 'resto'), 2) if (((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) >= J.leggi(v_spente, 'spente') > 0)) and ((J.leggi(v_ora, 'ora') - J.leggi(v_spente, 'spente')) <= (J.leggi(v_attesa, 'attesa') + 1))) and c.is_state(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'), 'Velocità 0')) and (J.leggi(v_resto, 'resto') > 0)) else 0)))
    return ''.join(_o)


def m0754(c, V):
    # {{ attesa_dalla_scelta }}
    _o = []
    _o.append(J.testo(V['attesa_dalla_scelta']))
    return ''.join(_o)


def m0755(c, V):
    # {{ (is_state('sensor.vmc_master_alert_monitoraggio_co2', 'Allerta') or is_state('sensor...
    _o = []
    _o.append(J.testo((((((((((((c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta')) and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), 'on')) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 'off'))))
    return ''.join(_o)


def m0756(c, V):
    # {{ attesa_dalla_scelta | float(0) > 0 }}
    _o = []
    _o.append(J.testo((J.f_float(V['attesa_dalla_scelta'], 0) > 0)))
    return ''.join(_o)


def m0757(c, V):
    # {%- set evento = [as_timestamp(states.input_boolean.vmc_master_congelamento_verifica_so...
    v_evento = v_ritorno = v_interruzione = v_dopo = v_scelta = J.MANCANTE
    _o = []
    v_evento = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_black_out')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed'), 0)])
    v_ritorno = J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed'), 0)
    v_interruzione = J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)
    v_dopo = (J.leggi(v_interruzione, 'interruzione') if ((J.leggi(v_evento, 'evento') == J.leggi(v_ritorno, 'ritorno')) and (0 < J.leggi(v_interruzione, 'interruzione') < J.leggi(v_ritorno, 'ritorno'))) else J.leggi(v_evento, 'evento'))
    v_scelta = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.leggi(v_dopo, 'dopo')) or ((J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda') and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) >= J.f_round(J.leggi(v_dopo, 'dopo'), 1))))) and ((J.as_timestamp(c.now()) - J.leggi(v_evento, 'evento')) <= 120)) and (not ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00001') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))))))
    return ''.join(_o)


def m0758(c, V):
    # {{ is_state('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr', 'off') and is...
    _o = []
    _o.append(J.testo((((((((((((((((c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'off') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off')) and (((((((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 'off'))))
    return ''.join(_o)


def m0759(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0760(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0761(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')=='on' and (qc5_l...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0762(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne sconsiglia...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")))
    return ''.join(_o)


def m0763(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0764(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0765(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0766(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')=='on' and (qc5_let...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0767(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0768(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0769(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0770(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')=='on' and (qc5_l...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0771(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0772(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0773(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0774(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')=='on' and (qc5_l...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0775(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0776(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0777(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nott...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0778(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')=='on' and...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0779(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0780(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0781(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iper...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0782(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')==...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0783(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0784(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0785(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on' ...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) in ['Velocità 0', 'Free Cooling'])) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0786(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on' ...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) in ['Velocità 0', 'Free Cooling'])) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0787(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((((((((((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off'))))
    return ''.join(_o)


def m0788(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo((((((((((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0789(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) != 'Velocità 0') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')))))
    return ''.join(_o)


def m0790(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Free Cool...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Free Cooling')))
    return ''.join(_o)


def m0791(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) != 'Velocità 0') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0792(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo((((((((((((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Free Cool./Heat.'))))
    return ''.join(_o)


def m0793(c, V):
    # {{(states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('inp...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0794(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'inquinanti_co2_voc_on') and (J.elemento(J.leggi(v_s, 's'), 0) == '00000')) and ((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or (J.f_round((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0))) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m0795(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo((((((((((((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0796(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = v_ts = v_r = v_chiavi = v_nomi = v_free = v_ns = v_ru = v_c = v_q6 = v_fine = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_free = (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))
    v_ns = J.namespace(da=0, tenuta='Velocità 1', da_zero=True)
    if c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')), 'last_changed'), 0))
    if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')), 'last_changed'), 0)]))
    if (J.attributo(J.leggi(v_ns, 'ns'), 'da') == 0):
        for v_m_1, v_loop_1 in J.LoopContext([c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'))], J.Indefinito):
            if ((((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')) and (not ((J.attributo(v_loop_1, 'index0') == 0) and (J.leggi(v_free, 'free') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on'))))) and (not ((J.attributo(v_loop_1, 'index0') == 6) and J.leggi(v_free, 'free')))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'tenuta', J.elemento(J.leggi(v_nomi, 'nomi'), (J.attributo(v_loop_1, 'index0') + 1)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'da_zero', False)
    v_ru = J.namespace(t=0)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if (J.leggi(v_ts, 'ts') >= J.f_float(v_x_1, 0) > J.attributo(J.leggi(v_ru, 'ru'), 't')):
            J.imposta_ns(J.leggi(v_ru, 'ru'), 't', J.f_float(v_x_1, 0))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_q6 = J.namespace(cambiata=False)
    v_fine = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])
    if (((((((V['qc6'] == 'A') and J.attributo(J.leggi(v_ns, 'ns'), 'da_zero')) and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0) < J.leggi(v_ts, 'ts'))) and (J.leggi(v_ts, 'ts') < J.f_min([J.leggi(v_fine, 'fine'), J.f_round(J.leggi(v_fine, 'fine'), 1)]))) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')):
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if (((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '2', '3', '4', '5', '6', '7'])) and (J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.attributo(J.leggi(v_ru, 'ru'), 't')]) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) < J.leggi(v_ts, 'ts'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) and (not ((J.f_length(J.leggi(v_c, 'c')) == 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) < 0.05)))):
                J.imposta_ns(J.leggi(v_q6, 'q6'), 'cambiata', True)
    _o.append(J.testo((J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) if (((((((J.attributo(J.leggi(v_ns, 'ns'), 'da') > 0) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.attributo(J.leggi(v_q6, 'q6'), 'cambiata') or (((J.elemento(J.leggi(v_s, 's'), 0) in (['00002', '00003', '00004', '00005', '00006', '00007'] if J.attributo(J.leggi(v_ns, 'ns'), 'da_zero') else ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'tenuta'))) and ((J.f_length(J.leggi(v_r, 'r')) != 8) or ((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) < J.leggi(v_ts, 'ts')) and (not (0 < J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) == J.attributo(J.leggi(v_ru, 'ru'), 't')))))))) and (J.leggi(v_ts, 'ts') > J.attributo(J.leggi(v_ns, 'ns'), 'da'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == J.attributo(J.leggi(v_ns, 'ns'), 'tenuta'))) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) else '')))
    return ''.join(_o)


def m0797(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ tasto_mai_letto_inquinanti ~ '_co2_o_voc...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['tasto_mai_letto_inquinanti'], '_co2_o_voc')))
    return ''.join(_o)


def m0798(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'input_boolean.vmc_master_spi...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['tasto_mai_letto_inquinanti'], '_co2_o_voc')), ',')))
    return ''.join(_o)


def m0799(c, V):
    # {{ tasto_mai_letto_inquinanti != '' }}
    _o = []
    _o.append(J.testo((V['tasto_mai_letto_inquinanti'] != '')))
    return ''.join(_o)


def m0800(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0',...
    v_s = v_fine = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', ''])
    v_fine = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])
    _o.append(J.testo(((J.elemento(J.leggi(v_s, 's'), 0) == '00001') and ((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.leggi(v_fine, 'fine')) or ((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round(J.leggi(v_fine, 'fine'), 1)))))))
    return ''.join(_o)


def m0801(c, V):
    # {{ 'Velocità 0' if (is_state('input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'on'...
    _o = []
    _o.append(J.testo(('Velocità 0' if (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) else ('Velocità 1' if ((((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ('Velocità 2' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on') else ('Velocità 3' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on') else ('Velocità 4' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on') else ('Notturna' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on') else ('Iperventilazione' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on') else ('Free Cooling' if ((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ''))))))))))
    return ''.join(_o)


def m0802(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo((J.elemento(J.leggi(v_s, 's'), 0) if ((J.elemento(J.leggi(v_s, 's'), 0) in ['00002', '00003', '00004', '00005', '00006', '00007']) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round((J.as_timestamp(c.now()) - J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8)), 1))) else '')))
    return ''.join(_o)


def m0803(c, V):
    # {{ vel_ripristino_inquinanti == 'Velocità 0' }}
    _o = []
    _o.append(J.testo((V['vel_ripristino_inquinanti'] == 'Velocità 0')))
    return ''.join(_o)


def m0804(c, V):
    # {{ vel_fine_inquinanti in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Not...
    _o = []
    _o.append(J.testo(((((V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione']) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))
    return ''.join(_o)


def m0805(c, V):
    # {{ tasto_mai_letto_inquinanti == '' and is_state('input_boolean.vmc_master_congelamento...
    _o = []
    _o.append(J.testo(((((V['tasto_mai_letto_inquinanti'] == '') and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((((V['vel_ripristino_inquinanti'] != '') and (V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])) and (V['vel_fine_inquinanti'] != V['vel_ripristino_inquinanti'])) and (V['velocita_1_scelta_nell_attesa'] or ((not ((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1'))) and (not ((V['vel_fine_inquinanti'] == 'Velocità 1') and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')))))) or (((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1')) and (V['scelta_nell_attesa'] != ''))) or ((((V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione']) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))))
    return ''.join(_o)


def m0806(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='on' or states('input_b...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on'))))
    return ''.join(_o)


def m0807(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')=='on' and states('input_...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0808(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0809(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0810(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0811(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0812(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0813(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0'))))
    return ''.join(_o)


def m0814(c, V):
    # {{ is_state('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia', 'on') and s...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0815(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Velocit...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0816(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.extend((J.testo((('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0817(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Ve...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0818(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.append(J.testo((('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')))
    return ''.join(_o)


def m0819(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')=='on' or (stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on') or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0820(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0821(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0822(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0823(c, V):
    # {{( states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'on' or states('inpu...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)
