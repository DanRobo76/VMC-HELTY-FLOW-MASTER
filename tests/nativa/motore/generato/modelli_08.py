"""Modelli Jinja del package, tradotti in Python (parte 8 di 9).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0865(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m0866(c, V):
    # {{states('input_boolean.vmc_master_spia_umidita_velocita_0')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'on')))
    return ''.join(_o)


def m0867(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'N...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])))
    return ''.join(_o)


def m0868(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_1') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_1')) == 'on')))
    return ''.join(_o)


def m0869(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 3', 'Velocità 4', 'N...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])))
    return ''.join(_o)


def m0870(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 2'))))
    return ''.join(_o)


def m0871(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_2') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_2')) == 'on')))
    return ''.join(_o)


def m0872(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 4', 'N...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])))
    return ''.join(_o)


def m0873(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 3'))))
    return ''.join(_o)


def m0874(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_3') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_3')) == 'on')))
    return ''.join(_o)


def m0875(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'N...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Notturna', 'Iperventilazione', 'Free Cooling'])))
    return ''.join(_o)


def m0876(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 4'))))
    return ''.join(_o)


def m0877(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_4') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_4')) == 'on')))
    return ''.join(_o)


def m0878(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'V...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Free Cooling'])))
    return ''.join(_o)


def m0879(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Notturna'))))
    return ''.join(_o)


def m0880(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_notturna') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')) == 'on')))
    return ''.join(_o)


def m0881(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'V...
    _o = []
    _o.append(J.testo((((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione']) and (not ((V['vel_prima_del_comando'] == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))) and (not ((V['vel_prima_del_comando'] == 'Velocità 1') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))))
    return ''.join(_o)


def m0882(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Velocità...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 0' if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0883(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['velocita_fine_allerta']))))
    return ''.join(_o)


def m0884(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_freecooling') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')) == 'on')))
    return ''.join(_o)


def m0885(c, V):
    # {{ vel_prima_del_comando in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'V...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Free Cooling'])))
    return ''.join(_o)


def m0886(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Iperventilazione'))))
    return ''.join(_o)


def m0887(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')) == 'on')))
    return ''.join(_o)


def m0888(c, V):
    # {{ {'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'notturna', 'Iperventilazione': 'iperventilazione', 'Free Cool./Heat.': 'freecooling'}, 'get'), V['vel_avvio'], 'velocita_1')))
    return ''.join(_o)


def m0889(c, V):
    # shell_command.vmc_master_{{ comando_avvio }}
    _o = []
    _o.extend((c.N('shell_command.vmc_master_'), J.testo(V['comando_avvio'])))
    return ''.join(_o)


def m0890(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)) - J.as_timestamp(c.now()))]), 2) if (((not (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', ''])) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0891(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') not in [vel_p...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0892(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on') and is_state('inp...
    _o = []
    _o.append(J.testo(((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off')) and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0893(c, V):
    # {{ not (trigger.from_state is defined and trigger.from_state is not none and trigger.fr...
    _o = []
    _o.append(J.testo((not ((J.t_defined(J.attributo(V['trigger'], 'from_state')) and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') in ['Non disponibile', 'sconosciuto', 'unknown', 'unavailable', '', 'OFF-Line'])))))
    return ''.join(_o)


def m0894(c, V):
    # {{ (states('input_select.vmc_master_speed_umidita') == 'Free Cool./Heat.' and ( states(...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento Arrestato)', 'Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)', 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)', 'Allerta Raffrescamento in atto', 'Allerta Riscaldamento in atto', 'Allerta Riscaldamento in atto, Presenza di Inquinanti', 'Allerta Raffrescamento in atto, Presenza di Inquinanti', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)'])) and (c.states(c.N('input_select.vmc_master_speed_umidita')) != c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')) and (c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Free Heating', 'Free Cooling']))))
    return ''.join(_o)


def m0895(c, V):
    # {{states('input_select.vmc_master_speed_umidita')!=states('sensor.vmc_master_status_ven...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_select.vmc_master_speed_umidita')) != c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) or (not c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')))))
    return ''.join(_o)


def m0896(c, V):
    # {{states('input_select.vmc_master_speed_umidita')==states('sensor.vmc_master_status_ven...
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))))
    return ''.join(_o)


def m0897(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') i...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) in ['Free Cooling', 'Free Heating', 'Free Cool./Heat.']) and (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.')) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on'))))
    return ''.join(_o)


def m0898(c, V):
    # {{ trigger.id not in ['delta_temp_ON', 'spia_velocita_1_delta_temp'] and is_state('inpu...
    _o = []
    _o.append(J.testo((((J.attributo(V['trigger'], 'id') not in ['delta_temp_ON', 'spia_velocita_1_delta_temp']) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on'))))
    return ''.join(_o)


def m0899(c, V):
    # {{ trigger.id == 'spia_velocita_0_delta_temp' and (is_state('input_boolean.vmc_master_s...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'spia_velocita_0_delta_temp') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m0900(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0'))))
    return ''.join(_o)


def m0901(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))))
    return ''.join(_o)


def m0902(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00001'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0903(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00001'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0904(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1'))))
    return ''.join(_o)


def m0905(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00002'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0906(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00002'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0907(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2'))))
    return ''.join(_o)


def m0908(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00003'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0909(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00003'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0910(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3'))))
    return ''.join(_o)


def m0911(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00004'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0912(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00004'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0913(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4'))))
    return ''.join(_o)


def m0914(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00005'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0915(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00005'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0916(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione'))))
    return ''.join(_o)


def m0917(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00006'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0918(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00006'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0919(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna'))))
    return ''.join(_o)


def m0920(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00007'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0921(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00007'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0922(c, V):
    # {{ trigger.id == 'delta_temp_ON' and states('sensor.vmc_master_status_ventola_lettura_c...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling'))))
    return ''.join(_o)


def m0923(c, V):
    # {{ {'Velocità 0': 'input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'Velocità 2': '...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'Velocità 2': c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'Velocità 3': c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'Velocità 4': c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'Notturna': c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'Iperventilazione': c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'Free Cooling': c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')}, 'get'), V['vel_fine_delta'], '')))
    return ''.join(_o)


def m0924(c, V):
    # {{ memoria_inquinanti_fine_delta }}
    _o = []
    _o.append(J.testo(V['memoria_inquinanti_fine_delta']))
    return ''.join(_o)


def m0925(c, V):
    # {{ (['input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'input_boolean.vmc_master_sp...
    _o = []
    _o.append(J.testo(J.f_join((J.f_list(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')], c.test('eq'), V['memoria_inquinanti_fine_delta'])) + [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]), ',')))
    return ''.join(_o)


def m0926(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state(memoria_i...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(V['memoria_inquinanti_fine_delta'], 'on')))))
    return ''.join(_o)


def m0927(c, V):
    # {{ vel_fine_delta == 'Velocità 0' and (is_state('input_boolean.vmc_master_spia_velocita...
    _o = []
    _o.append(J.testo(((V['vel_fine_delta'] == 'Velocità 0') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m0928(c, V):
    # {%- set non_eseguito = states('input_text.vmc_master_comando_non_eseguito') -%} {%- set...
    v_non_eseguito = v_vel = J.MANCANTE
    _o = []
    v_non_eseguito = c.states(c.N('input_text.vmc_master_comando_non_eseguito'))
    v_vel = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    _o.append(J.testo(((V['vel_fine_delta'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']) and (not ((((J.leggi(v_non_eseguito, 'non_eseguito') not in ['', 'unknown', 'unavailable']) and ('|' in J.leggi(v_non_eseguito, 'non_eseguito'))) and (not J.t_none(J.leggi(v_vel, 'vel')))) and (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed'), 0) <= J.f_float(J.elemento(J.chiama(J.attributo(J.leggi(v_non_eseguito, 'non_eseguito'), 'split'), '|'), 1), 0)))))))
    return ''.join(_o)


def m0929(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0930(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0931(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0932(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0933(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0934(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_s...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0935(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_va...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0936(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m0937(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_cambio') | int(16) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio')), 16)))
    return ''.join(_o)


def m0938(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_cambio_inquinanti') | int(12) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti')), 12)))
    return ''.join(_o)


def m0939(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_ripristino') | int(16) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16)))
    return ''.join(_o)


def m0940(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_ripristino_inquinanti') | int(12) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino_inquinanti')), 12)))
    return ''.join(_o)


def m0941(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsig...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0942(c, V):
    # {{ states('input_number.vmc_master_attesa_free_sospensione') | int(24) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_sospensione')), 24)))
    return ''.join(_o)


def m0943(c, V):
    # {{ states('input_number.vmc_master_attesa_free_sospensione_inquinanti') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_sospensione_inquinanti')), 20)))
    return ''.join(_o)


def m0944(c, V):
    # {{ states('input_number.vmc_master_attesa_free_ripristino') | int(24) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_ripristino')), 24)))
    return ''.join(_o)


def m0945(c, V):
    # {{ states('input_number.vmc_master_attesa_free_ripristino_inquinanti') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_ripristino_inquinanti')), 20)))
    return ''.join(_o)


def m0946(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc') == 'off...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off') and (((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0947(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr') == 'off' and ...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0948(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr') == 'off' and ...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0949(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Cooling']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0950(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Cooling']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0951(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Heating']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0952(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Heating']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0953(c, V):
    # {{ ( ( ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') ==...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off') and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0954(c, V):
    # {{ ( ( ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') ==...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off') and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0955(c, V):
    # {{ states('input_number.vmc_master_attesa_blackout_rilevazione') | int(32) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))
    return ''.join(_o)


def m0956(c, V):
    # {{ ( states('sensor.vmc_master_status_ip_interfaccia') == "OFF-Line" and states('sensor...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0957(c, V):
    # {{ ( states('sensor.vmc_master_status_ip_interfaccia') == "OFF-Line" and states('sensor...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0958(c, V):
    # {{ ( states('sensor.vmc_master_status_ip_interfaccia') == "OFF-Line" and states('sensor...
    _o = []
    _o.append(J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling')) and (((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0959(c, V):
    # {{ states('input_number.vmc_master_attesa_blackout_ripristino') | int(32) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_ripristino')), 32)))
    return ''.join(_o)


def m0960(c, V):
    # {{ ( states('input_boolean.vmc_master_spia_calendario_comando_non_eseguito') == 'on' an...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', ''])) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0961(c, V):
    # {{ ( states('input_text.vmc_master_comando_non_eseguito') not in ['', 'unknown', 'unava...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_text.vmc_master_comando_non_eseguito')) not in ['', 'unknown', 'unavailable']) and (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', ''])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((c.states(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')) == 'off') or (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0962(c, V):
    # {{ states('input_number.vmc_master_attesa_calendario_inizio') | int(3) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_calendario_inizio')), 3)))
    return ''.join(_o)


def m0963(c, V):
    # {{ states('input_number.vmc_master_attesa_calendario_fine') | int(3) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_calendario_fine')), 3)))
    return ''.join(_o)


def m0964(c, V):
    # {{ ( states('input_text.vmc_master_nome_da_inserire') is match('^[A-Za-z0-9_-]{1,10}$')...
    _o = []
    _o.append(J.testo(((((((((((J.t_match(c.states(c.N('input_text.vmc_master_nome_da_inserire')), '^[A-Za-z0-9_-]{1,10}$') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0965(c, V):
    # {{ states('input_number.vmc_master_attesa_avvisi') | int(5) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_avvisi')), 5)))
    return ''.join(_o)


def m0966(c, V):
    # {%- set _i = states('sensor.vmc_master_versione_corrente') | trim | regex_replace('^[^0...
    v__i = v__r = v__nuova = v__valida = J.MANCANTE
    _o = []
    v__i = J.f_regex_replace(J.f_trim(c.states(c.N('sensor.vmc_master_versione_corrente'))), '^[^0-9]*', '')
    v__r = J.f_regex_replace(J.f_trim(c.states(c.N('sensor.vmc_master_versione_repository'))), '^[^0-9]*', '')
    v__nuova = ((J.t_match(J.leggi(v__i, '_i'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$') and J.t_match(J.leggi(v__r, '_r'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$')) and (((J.f_list(J.f_map(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 0), 'split'), '.'), 'int')) + J.elemento([0, 0], slice(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 0), 'count'), '.'), None, None))) + ([0, J.f_int(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 1))] if ('b' in J.leggi(v__r, '_r')) else [1, 0])) > ((J.f_list(J.f_map(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 0), 'split'), '.'), 'int')) + J.elemento([0, 0], slice(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 0), 'count'), '.'), None, None))) + ([0, J.f_int(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 1))] if ('b' in J.leggi(v__i, '_i')) else [1, 0]))))
    v__valida = (J.t_match(J.leggi(v__i, '_i'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$') and J.t_match(J.leggi(v__r, '_r'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$'))
    _o.append(J.testo(((((((((((((J.leggi(v__valida, '_valida') and (not J.leggi(v__nuova, '_nuova'))) and (c.states(c.N('sensor.vmc_master_versione_repository')) != 'Errore Connessione')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0967(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_avvio') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio')), 8)))
    return ''.join(_o)


def m0968(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr')), 8)))
    return ''.join(_o)


def m0969(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_fine') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8)))
    return ''.join(_o)


def m0970(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_memoria') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)))
    return ''.join(_o)


def m0971(c, V):
    # {{ ( states('sensor.vmc_master_congelamento_verifica_soglia') == 'Si' and states('senso...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0972(c, V):
    # {{ ( states('sensor.vmc_master_congelamento_verifica_soglia') != 'Si' and states('senso...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia')) != 'Si') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'on'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0973(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocit...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0974(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00001', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0975(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0976(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0977(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0978(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperve...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0979(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nottur...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0980(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free C...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m0981(c, V):
    # {{ ( ( ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione'])) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'off') or (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0')) or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0982(c, V):
    # {{ states('input_number.vmc_master_attesa_free_annullamento') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_annullamento')), 20)))
    return ''.join(_o)


def m0983(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsigli...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and ((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Velocità 1', 'Free Cooling'])) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta'))) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))))
    return ''.join(_o)


def m0984(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsigli...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)')) or ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Nessuna Allerta Free Heating Programmato', 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')))) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Free Cooling']) or (((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')))) and (not (((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) != 'on') or (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0'))) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')))) and (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Nessuna Allerta') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Nessuna Allerta')) or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m0985(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne sconsig...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and ((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Velocità 1', 'Free Cooling'])) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta'))) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))))
    return ''.join(_o)


def m0986(c, V):
    # {{ states('sensor.vmc_master_temperatura_esterna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_temperatura_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0987(c, V):
    # {{ states('sensor.vmc_master_temperatura_interna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_temperatura_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0988(c, V):
    # {{ states('sensor.vmc_master_umidita_esterna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0989(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_umidita_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0990(c, V):
    # {{ states('sensor.vmc_master_co2_interna_selezionata') == '-100' and not states('input_...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_co2_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_co2_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0991(c, V):
    # {{ not states('input_select.vmc_master_selected_notification_device').startswith('Aggio...
    _o = []
    _o.append(J.testo((((((((((((((not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_notification_device')), 'startswith'), 'Aggiorna Elenco')) and (c.states(c.N('input_select.vmc_master_selected_notification_device')) not in ['unknown', 'unavailable', ''])) and (c.states(c.N('input_select.vmc_master_selected_notification_device')) not in J.f_list(J.f_map(J.f_select(J.f_map(J.f_reject(J.f_select(c.integration_entities('mobile_app'), 'match', 'device_tracker'), c.test('is_state'), 'unavailable'), c.filtro('device_attr'), 'name'), c.test('string')), 'slugify')))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0992(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0993(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Velocità ...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0994(c, V):
    # {{ states('sensor.vmc_master_temperatura_esterna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_temperatura_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0995(c, V):
    # {{ states('sensor.vmc_master_temperatura_interna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_temperatura_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0996(c, V):
    # {{ states('sensor.vmc_master_umidita_esterna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0997(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_umidita_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0998(c, V):
    # {{ states('sensor.vmc_master_co2_interna_selezionata') == '-100' and not states('input_...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_co2_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_co2_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m0999(c, V):
    # {{ states('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale') in ['unknown', '...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale')) in ['unknown', 'unavailable', '', 'sconosciuto', 'Non disponibile', None]) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1000(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita') == 'on' a...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1001(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_avvio') | int(28) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_avvio')), 28)))
    return ''.join(_o)


def m1002(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita') == 'on' a...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1003(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_fine') | int(28) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_fine')), 28)))
    return ''.join(_o)


def m1004(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta') or (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or (c.states(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')) == 'on')))))
    return ''.join(_o)


def m1005(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_memoria') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)))
    return ''.join(_o)


def m1006(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1007(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1008(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)
