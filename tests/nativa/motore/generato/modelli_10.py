"""Modelli Jinja del package, tradotti in Python (parte 10 di 12).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0979(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0980(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 2' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 2')))
    return ''.join(_o)


def m0981(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0982(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 2' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 2')))
    return ''.join(_o)


def m0983(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0984(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 3' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 3')))
    return ''.join(_o)


def m0985(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0986(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 4' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 4')))
    return ''.join(_o)


def m0987(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0988(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Notturna' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Notturna')))
    return ''.join(_o)


def m0989(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0990(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Free Cool./Heat.' and not ( stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (not (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento Arrestato)', 'Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)', 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)', 'Allerta Raffrescamento in atto', 'Allerta Riscaldamento in atto', 'Allerta Riscaldamento in atto, Presenza di Inquinanti', 'Allerta Raffrescamento in atto, Presenza di Inquinanti', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)'])))))
    return ''.join(_o)


def m0991(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0992(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Iperventilazione' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Iperventilazione')))
    return ''.join(_o)


def m0993(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0')))
    return ''.join(_o)


def m0994(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 1')))
    return ''.join(_o)


def m0995(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 2')))
    return ''.join(_o)


def m0996(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 3')))
    return ''.join(_o)


def m0997(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 4')))
    return ''.join(_o)


def m0998(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Notturna')))
    return ''.join(_o)


def m0999(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Free Cooling')))
    return ''.join(_o)


def m1000(c, V):
    # {{ (qc5_lettura_dell_evento or states('sensor.vmc_master_status_ventola_lettura_codice_...
    _o = []
    _o.append(J.testo(((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Iperventilazione')))
    return ''.join(_o)


def m1001(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))))
    return ''.join(_o)


def m1002(c, V):
    # {{ (is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') or is_state('input_boolea...
    _o = []
    _o.append(J.testo(((((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on')) and (not (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) != 'Allerta') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) != 'Allerta')) and ((J.as_timestamp(c.now()) - J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])) >= (J.f_float(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8) - 0.05))))) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == c.states(c.N('input_select.vmc_master_speed_umidita'))) or ((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Free Cooling', 'Velocità 1'])))) and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off'))))
    return ''.join(_o)


def m1003(c, V):
    # {{ not (states('input_select.vmc_master_speed_umidita') == 'Velocità 0' and is_state('i...
    _o = []
    _o.append(J.testo((not ((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off')))))
    return ''.join(_o)


def m1004(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = v_avvio = v_escluse = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_escluse = (['00000', '00001', '00007'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else ['00000', J.chiama(J.attributo({'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006'}, 'get'), J.leggi(v_avvio, 'avvio'), '00000')])
    _o.append(J.testo((J.elemento(J.leggi(v_s, 's'), 0) if (((J.elemento(J.leggi(v_s, 's'), 0) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007']) and (J.elemento(J.leggi(v_s, 's'), 0) not in J.leggi(v_escluse, 'escluse'))) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round((J.as_timestamp(c.now()) - J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)), 1))) else '')))
    return ''.join(_o)


def m1005(c, V):
    # {{ vel_prima_del_comando in ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'N...
    _o = []
    _o.append(J.testo((((V['vel_prima_del_comando'] in ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']) and (V['vel_prima_del_comando'] not in (['Free Cooling', 'Velocità 1'] if (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') else [c.states(c.N('input_select.vmc_master_speed_umidita'))]))) or ((V['vel_prima_del_comando'] in (['Free Cooling', 'Velocità 1'] if (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') else [c.states(c.N('input_select.vmc_master_speed_umidita'))])) and (V['scelta_negli_ultimi_secondi'] != '')))))
    return ''.join(_o)


def m1006(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m1007(c, V):
    # {{states('input_boolean.vmc_master_spia_umidita_velocita_0')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'on')))
    return ''.join(_o)


def m1008(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']))))
    return ''.join(_o)


def m1009(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_1') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_1')) == 'on')))
    return ''.join(_o)


def m1010(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']))))
    return ''.join(_o)


def m1011(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 2'))))
    return ''.join(_o)


def m1012(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_2') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_2')) == 'on')))
    return ''.join(_o)


def m1013(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']))))
    return ''.join(_o)


def m1014(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 3'))))
    return ''.join(_o)


def m1015(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_3') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_3')) == 'on')))
    return ''.join(_o)


def m1016(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Notturna', 'Iperventilazione', 'Free Cooling']))))
    return ''.join(_o)


def m1017(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 4'))))
    return ''.join(_o)


def m1018(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_4') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_4')) == 'on')))
    return ''.join(_o)


def m1019(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Free Cooling']))))
    return ''.join(_o)


def m1020(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Notturna'))))
    return ''.join(_o)


def m1021(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_notturna') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')) == 'on')))
    return ''.join(_o)


def m1022(c, V):
    # {%- set ripresa = [as_timestamp(states.input_boolean.vmc_master_spia_velocita_freecooli...
    v_ripresa = v_scelta = J.MANCANTE
    _o = []
    v_ripresa = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')), 'last_changed'), 0)])
    v_scelta = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo(((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')) or ((J.leggi(v_ripresa, 'ripresa') > J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')), 'last_changed'), 0)) and (not ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00001') and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.leggi(v_ripresa, 'ripresa'))))))))
    return ''.join(_o)


def m1023(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione'])) and (not ((V['vel_prima_del_comando'] == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))) and (not (((V['vel_prima_del_comando'] == 'Velocità 1') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) and V['velocita_1_della_free_sospesa'])))))
    return ''.join(_o)


def m1024(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Velocità...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 0' if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m1025(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['velocita_fine_allerta']))))
    return ''.join(_o)


def m1026(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_freecooling') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')) == 'on')))
    return ''.join(_o)


def m1027(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' and vel_prima_del_comando in ['Velocità 0', 'Ve...
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') and (V['vel_prima_del_comando'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Free Cooling']))))
    return ''.join(_o)


def m1028(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None))))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Iperventilazione'))))
    return ''.join(_o)


def m1029(c, V):
    # {{ states('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione') == 'on' }}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')) == 'on')))
    return ''.join(_o)


def m1030(c, V):
    # {{ not (is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on') and (is_stat...
    _o = []
    _o.append(J.testo((not ((((((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and (((((((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on'))) and (not (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) != 'Allerta') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) != 'Allerta')) and ((J.as_timestamp(c.now()) - J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])) >= (J.f_float(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8) - 0.05))))) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == c.states(c.N('input_select.vmc_master_speed_umidita'))) or ((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Free Cooling', 'Velocità 1'])))) and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')))))
    return ''.join(_o)


def m1031(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '', ...
    v_s = v_c = v_letta = v_ns = v_ts = v_finestra = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '', ''])
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_letta = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_ns = J.namespace(i=(-1))
    for v_n_1, v_loop_1 in J.LoopContext(['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling'], J.Indefinito):
        if (v_n_1 == J.leggi(v_letta, 'letta')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_finestra = (8 if (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') else 13)
    _o.append(J.testo((not (((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (J.elemento(J.leggi(v_s, 's'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_int(J.elemento(J.leggi(v_s, 's'), 0), (-1)) != J.attributo(J.leggi(v_ns, 'ns'), 'i'))) and (0 <= J.f_round((J.leggi(v_ts, 'ts') - J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), 0)), 1) <= J.leggi(v_finestra, 'finestra'))) and (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) >= J.leggi(v_ts, 'ts'))))))
    return ''.join(_o)


def m1032(c, V):
    # {%- set t = states('input_number.vmc_master_attesa_umidita_memoria') | int(4) -%} {%- s...
    v_trigger = V.get('trigger', J.MANCANTE)
    v_t = J.MANCANTE
    _o = []
    v_t = J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)
    v_trigger = (J.leggi(v_trigger, 'trigger') if J.t_defined(J.leggi(v_trigger, 'trigger')) else {})
    _o.append(J.testo((J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) or ((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0)) >= ((J.f_min([J.leggi(v_t, 't'), J.chiama(J.attributo(J.attributo(J.leggi(v_trigger, 'trigger'), 'for'), 'total_seconds'))]) if (J.t_defined(J.attributo(J.leggi(v_trigger, 'trigger'), 'for')) and (not J.t_none(J.attributo(J.leggi(v_trigger, 'trigger'), 'for')))) else J.leggi(v_t, 't')) - 0.5)))))
    return ''.join(_o)


def m1033(c, V):
    # {{ {'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'notturna', 'Iperventilazione': 'iperventilazione', 'Free Cool./Heat.': 'freecooling'}, 'get'), V['vel_avvio'], 'velocita_1')))
    return ''.join(_o)


def m1034(c, V):
    # shell_command.vmc_master_{{ comando_avvio }}
    _o = []
    _o.extend((c.N('shell_command.vmc_master_'), J.testo(V['comando_avvio'])))
    return ''.join(_o)


def m1035(c, V):
    # {%- set ns_v = namespace(n=0) -%}{%- for e in states('input_text.vmc_master_comandi_in_...
    v_ns_v = J.MANCANTE
    _o = []
    v_ns_v = J.namespace(n=0)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if ((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['1', '2', '3', '4', '5', '6', '7'])) and (J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) >= J.f_float(V['ora_prima_del_comando'], 0))) and ((J.as_timestamp(c.now()) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)) < 20)):
            J.imposta_ns(J.leggi(v_ns_v, 'ns_v'), 'n', (J.attributo(J.leggi(v_ns_v, 'ns_v'), 'n') + 1))
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)) - J.as_timestamp(c.now()))]), 2) if ((((not (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', ''])) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) and ((J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '', '']), 2) == 'scheda') or (J.attributo(J.leggi(v_ns_v, 'ns_v'), 'n') == 0))) else 0)))
    return ''.join(_o)


def m1036(c, V):
    # {{ (as_timestamp(now()) - ora_invio_comando) | round(2) > 5.1 }}
    _o = []
    _o.append(J.testo((J.f_round((J.as_timestamp(c.now()) - V['ora_invio_comando']), 2) > 5.1)))
    return ''.join(_o)


def m1037(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') not in [vel_p...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m1038(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on') and is_state('inp...
    _o = []
    _o.append(J.testo(((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off')) and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m1039(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', ''] ...
    v_ca = V.get('ca', J.MANCANTE)
    v_ta = V.get('ta', J.MANCANTE)
    v_nc = V.get('nc', J.MANCANTE)
    v_s = v_r = v_c = v_avvio = v_codici_avvio = v_t0 = v_ts = v_ns = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', ''])
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_codici_avvio = J.chiama(J.attributo({'Velocità 1': [1], 'Velocità 2': [2], 'Velocità 3': [3], 'Velocità 4': [4], 'Iperventilazione': [5], 'Notturna': [6], 'Free Cool./Heat.': [1, 7]}, 'get'), J.leggi(v_avvio, 'avvio'), [])
    v_t0 = J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0)
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_ns = J.namespace(t=0, i=(-1))
    if (((J.elemento(J.leggi(v_s, 's'), 0) == '00000') and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_length(J.leggi(v_c, 'c')) >= 8)):
        for v_x_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
            if ((((J.attributo(v_loop_1, 'index0') != 0) and (J.f_float(v_x_1, 0) <= J.leggi(v_ts, 'ts'))) and ((J.attributo(J.leggi(v_ns, 'ns'), 't') < J.f_float(v_x_1, 0)) or ((J.attributo(J.leggi(v_ns, 'ns'), 't') == J.f_float(v_x_1, 0)) and (J.attributo(J.leggi(v_ns, 'ns'), 'i') in J.leggi(v_codici_avvio, 'codici_avvio'))))) and (not (((J.attributo(v_loop_1, 'index0') == 1) and (J.f_float(V['lettura_ripartenza_black_out'], 0) > 0)) and (J.f_abs((J.f_float(v_x_1, 0) - J.f_float(V['lettura_ripartenza_black_out'], 0))) < 0.05)))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_x_1, 0))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
    if ((J.attributo(J.leggi(v_ns, 'ns'), 'i') in J.leggi(v_codici_avvio, 'codici_avvio')) and (0 <= (J.attributo(J.leggi(v_ns, 'ns'), 't') - J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), 0)) <= 13)):
        v_ca = J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), 0)
        v_ta = J.attributo(J.leggi(v_ns, 'ns'), 't')
        v_nc = J.namespace(t=0, i=(-1))
        for v_x_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
            if ((((J.attributo(v_loop_1, 'index0') != 0) and (J.attributo(v_loop_1, 'index0') not in J.leggi(v_codici_avvio, 'codici_avvio'))) and (J.leggi(v_ca, 'ca') <= J.f_float(v_x_1, 0) < J.leggi(v_ta, 'ta'))) and (J.f_float(v_x_1, 0) > J.attributo(J.leggi(v_nc, 'nc'), 't'))):
                J.imposta_ns(J.leggi(v_nc, 'nc'), 't', J.f_float(v_x_1, 0))
                J.imposta_ns(J.leggi(v_nc, 'nc'), 'i', J.attributo(v_loop_1, 'index0'))
        if (J.attributo(J.leggi(v_nc, 'nc'), 'i') > 0):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.attributo(J.leggi(v_nc, 'nc'), 't'))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(J.leggi(v_nc, 'nc'), 'i'))
    _o.append(J.testo((not (((((J.attributo(J.leggi(v_ns, 'ns'), 'i') > 0) and (J.attributo(J.leggi(v_ns, 'ns'), 'i') not in J.leggi(v_codici_avvio, 'codici_avvio'))) and (J.attributo(J.leggi(v_ns, 'ns'), 't') > J.leggi(v_t0, 't0'))) and (J.f_round((J.leggi(v_ts, 'ts') - J.attributo(J.leggi(v_ns, 'ns'), 't')), 1) >= (J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4) + (0 if (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') else 1)))) and (not (((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), 0) > 0) and (0 <= (J.attributo(J.leggi(v_ns, 'ns'), 't') - J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), 0)) <= 13)) or (J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(J.leggi(v_ns, 'ns'), 'i'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i'))), 0) > J.attributo(J.leggi(v_ns, 'ns'), 't'))))))))
    return ''.join(_o)


def m1040(c, V):
    # {{ not (trigger.from_state is defined and trigger.from_state is not none and trigger.fr...
    _o = []
    _o.append(J.testo((not ((J.t_defined(J.attributo(V['trigger'], 'from_state')) and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') in ['Non disponibile', 'sconosciuto', 'unknown', 'unavailable', '', 'OFF-Line'])))))
    return ''.join(_o)


def m1041(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_0', 'on') and (is_state('in...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'on') or c.is_state(c.N('input_select.vmc_master_speed_umidita'), 'Velocità 0')))))
    return ''.join(_o)


def m1042(c, V):
    # {{ not memoria_umidita_gia_uguale }}
    _o = []
    _o.append(J.testo((not V['memoria_umidita_gia_uguale'])))
    return ''.join(_o)


def m1043(c, V):
    # {{ qc2_velocita_scelta_prima | int(-1) >= 0 or not (states('input_select.vmc_master_spe...
    _o = []
    _o.append(J.testo(((J.f_int(V['qc2_velocita_scelta_prima'], (-1)) >= 0) or (not (((((c.states(c.N('input_select.vmc_master_speed_umidita')) == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'off')) and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)))))))
    return ''.join(_o)


def m1044(c, V):
    # {{ umidita_velocita_di_avvio != 'nulla' or qc2_velocita_scelta_prima | int(-1) >= 0 }}
    _o = []
    _o.append(J.testo(((V['umidita_velocita_di_avvio'] != 'nulla') or (J.f_int(V['qc2_velocita_scelta_prima'], (-1)) >= 0))))
    return ''.join(_o)


def m1045(c, V):
    # {{ (states('input_select.vmc_master_speed_umidita') == 'Free Cool./Heat.' and ( states(...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento Arrestato)', 'Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)', 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)', 'Allerta Raffrescamento in atto', 'Allerta Riscaldamento in atto', 'Allerta Riscaldamento in atto, Presenza di Inquinanti', 'Allerta Raffrescamento in atto, Presenza di Inquinanti', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Raffrescamento, Presenza di Inquinanti)', 'Se Avviata in Velocità Free Cool./Heat. (Allerta Riscaldamento, Presenza di Inquinanti)'])) and (c.states(c.N('input_select.vmc_master_speed_umidita')) != c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')) and (c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Free Heating', 'Free Cooling']))))
    return ''.join(_o)


def m1046(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_1', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), 'on')))
    return ''.join(_o)


def m1047(c, V):
    # {{ umidita_velocita_di_avvio not in ['avvio_da_0', 'nulla'] }}
    _o = []
    _o.append(J.testo((V['umidita_velocita_di_avvio'] not in ['avvio_da_0', 'nulla'])))
    return ''.join(_o)


def m1048(c, V):
    # {{ 'input_boolean.vmc_master_spia_umidita_velocita_' ~ ['0', '1', '2', '3', '4', 'iperv...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_umidita_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_max([J.f_int(V['qc2_velocita_scelta_prima'], (-1)), 0])), (c.N(',input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0') if ((V['umidita_velocita_di_avvio'] == 'nulla') and (J.f_int(V['qc2_velocita_scelta_prima'], (-1)) == 0)) else ''))))
    return ''.join(_o)


def m1049(c, V):
    # {{ ['input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0', 'input_boolean.vmc_ma...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject(J.f_reject([c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), c.N('input_boolean.vmc_master_spia_umidita_velocita_1'), c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_umidita_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_max([J.f_int(V['qc2_velocita_scelta_prima'], (-1)), 0])))), c.test('eq'), (c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0') if ((V['umidita_velocita_di_avvio'] == 'nulla') and (J.f_int(V['qc2_velocita_scelta_prima'], (-1)) == 0)) else '')), ',')))
    return ''.join(_o)


def m1050(c, V):
    # {{states('input_select.vmc_master_speed_umidita')==states('sensor.vmc_master_status_ven...
    _o = []
    _o.append(J.testo((c.states(c.N('input_select.vmc_master_speed_umidita')) == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))))
    return ''.join(_o)


def m1051(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_2', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_2'), 'on')))
    return ''.join(_o)


def m1052(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_3', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_3'), 'on')))
    return ''.join(_o)


def m1053(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_4', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_4'), 'on')))
    return ''.join(_o)


def m1054(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_notturna', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna'), 'on')))
    return ''.join(_o)


def m1055(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione'), 'on')))
    return ''.join(_o)


def m1056(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') i...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) in ['Free Cooling', 'Free Heating', 'Free Cool./Heat.']) and (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.')) and (V['umidita_velocita_di_avvio'] in ['avvio_da_0', 'nulla']))))
    return ''.join(_o)


def m1057(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_umidita_velocita_freecooling', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'), 'on')))
    return ''.join(_o)


def m1058(c, V):
    # {{ trigger.id not in ['delta_temp_ON', 'spia_velocita_1_delta_temp'] and is_state('inpu...
    _o = []
    _o.append(J.testo((((J.attributo(V['trigger'], 'id') not in ['delta_temp_ON', 'spia_velocita_1_delta_temp']) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on'))))
    return ''.join(_o)


def m1059(c, V):
    # {{ trigger.id == 'spia_velocita_0_delta_temp' and (is_state('input_boolean.vmc_master_s...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'spia_velocita_0_delta_temp') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m1060(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00000', '00001']))) or (((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0))) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1061(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not ((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00000', '00001']))) or (((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0))) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1062(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and (J.elemento(J.leggi(v_s, 's'), 0) == '00000')) and ((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or (J.f_round((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0))) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m1063(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 0'))))
    return ''.join(_o)


def m1064(c, V):
    # {{ qc2_velocita_scelta_prima | int(-1) == 0 and (is_state('input_boolean.vmc_master_spi...
    _o = []
    _o.append(J.testo(((J.f_int(V['qc2_velocita_scelta_prima'], (-1)) == 0) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m1065(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ ['0', '1', '2', '3', '4', 'iperventilazi...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_int(V['qc2_velocita_scelta_prima'])), '_delta_temp_verifica_soglia_valore')))
    return ''.join(_o)


def m1066(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore', 'inpu...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_int(V['qc2_velocita_scelta_prima'])), '_delta_temp_verifica_soglia_valore')), ',')))
    return ''.join(_o)


def m1067(c, V):
    # {{ trigger.id == 'spia_velocita_1_delta_temp' and qc2_velocita_scelta_prima | int(-1) >...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'spia_velocita_1_delta_temp') and (J.f_int(V['qc2_velocita_scelta_prima'], (-1)) >= 0))))
    return ''.join(_o)


def m1068(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))))
    return ''.join(_o)


def m1069(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00001', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1070(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00001', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1071(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 1'))))
    return ''.join(_o)


def m1072(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00002', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1073(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00002', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1074(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 2'))))
    return ''.join(_o)


def m1075(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00003', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1076(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00003', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1077(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 3'))))
    return ''.join(_o)


def m1078(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00004', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1079(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00004', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1080(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Velocità 4'))))
    return ''.join(_o)


def m1081(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00005', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1082(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00005', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1083(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Iperventilazione'))))
    return ''.join(_o)


def m1084(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00006', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1085(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00006', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1086(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Notturna'))))
    return ''.join(_o)


def m1087(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00007', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m1088(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00007', '00001']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m1089(c, V):
    # {{ trigger.id == 'delta_temp_ON' and (qc5_lettura_dell_evento or states('sensor.vmc_mas...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'delta_temp_ON') and ((V['qc5_lettura_dell_evento'] or c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) == 'Free Cooling'))))
    return ''.join(_o)


def m1090(c, V):
    # {%- set giorni = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica...
    v_inizio = V.get('inizio', J.MANCANTE)
    v_da = V.get('da', J.MANCANTE)
    v_giorni = v_g = v_G = v_n = v_sp = v_ns = J.MANCANTE
    _o = []
    v_giorni = ['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica']
    v_g = J.elemento(J.leggi(v_giorni, 'giorni'), J.chiama(J.attributo(c.now(), 'weekday')))
    v_G = J.elemento(['Lunedi', 'Martedi', 'Mercoledi', 'Giovedi', 'Venerdi', 'Sabato', 'Domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    v_n = J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M')
    v_sp = c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'))
    v_ns = J.namespace(spie=[], in_corso=False)
    if (((not J.t_none(J.leggi(v_sp, 'sp'))) and (J.attributo(J.leggi(v_sp, 'sp'), 'state') == 'on')) and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')):
        v_inizio = (c.now() - (c.now() - J.attributo(J.leggi(v_sp, 'sp'), 'last_changed')))
        v_da = (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%H:%M') if (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%Y-%m-%d') == J.chiama(J.attributo(c.now(), 'strftime'), '%Y-%m-%d')) else '00:00')
        for v_f_1 in ['1', '2']:
            v_suf_1 = v_acc_1 = v_spe_1 = J.MANCANTE
            v_suf_1 = ('' if (v_f_1 == '1') else '_2')
            v_acc_1 = J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.leggi(v_g, 'g'), J.leggi(v_suf_1, 'suf'))), slice(0, 5, None))
            v_spe_1 = J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.leggi(v_g, 'g'), J.leggi(v_suf_1, 'suf'))), slice(0, 5, None))
            if ((((c.states(J.concat(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario'), J.leggi(v_suf_1, 'suf'))) == J.leggi(v_G, 'G')) and c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_', v_f_1), 'off')) and (J.leggi(v_acc_1, 'acc') >= J.leggi(v_da, 'da'))) and (J.leggi(v_spe_1, 'spe') <= J.leggi(v_n, 'n'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'spie', (J.attributo(J.leggi(v_ns, 'ns'), 'spie') + [J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_', v_f_1)]))
            if (((c.states(J.concat(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario'), J.leggi(v_suf_1, 'suf'))) == J.leggi(v_G, 'G')) and (J.leggi(v_n, 'n') >= J.leggi(v_acc_1, 'acc'))) and (J.leggi(v_n, 'n') < J.leggi(v_spe_1, 'spe'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'in_corso', True)
        for v_k_1 in [1, 2, 3, 4, 5, 6, 7]:
            v_gd_1 = V.get('gd', J.MANCANTE)
            v_a1_1 = V.get('a1', J.MANCANTE)
            v_s1_1 = V.get('s1', J.MANCANTE)
            v_a2_1 = V.get('a2', J.MANCANTE)
            v_s2_1 = V.get('s2', J.MANCANTE)
            v_dd_1 = V.get('dd', J.MANCANTE)
            v_d_1 = J.MANCANTE
            v_d_1 = (c.now() - J.timedelta(days=v_k_1))
            if ((not J.attributo(J.leggi(v_ns, 'ns'), 'in_corso')) and (J.chiama(J.attributo(J.leggi(v_d_1, 'd'), 'strftime'), '%Y-%m-%d') >= J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%Y-%m-%d'))):
                v_gd_1 = J.elemento(J.leggi(v_giorni, 'giorni'), J.chiama(J.attributo(J.leggi(v_d_1, 'd'), 'weekday')))
                v_a1_1 = c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.leggi(v_gd_1, 'gd')))
                v_s1_1 = c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.leggi(v_gd_1, 'gd')))
                v_a2_1 = c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.leggi(v_gd_1, 'gd'), '_2'))
                v_s2_1 = c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.leggi(v_gd_1, 'gd'), '_2'))
                v_dd_1 = (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%H:%M') if (J.chiama(J.attributo(J.leggi(v_d_1, 'd'), 'strftime'), '%Y-%m-%d') == J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%Y-%m-%d')) else '00:00')
                if ((((((((((J.leggi(v_a1_1, 'a1') < J.leggi(v_s1_1, 's1')) and (J.leggi(v_a1_1, 'a1') != J.leggi(v_s1_1, 's1'))) and (J.leggi(v_a2_1, 'a2') < J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a2_1, 'a2') != J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a1_1, 'a1') < J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_s1_1, 's1') < J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a1_1, 'a1') != J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_s1_1, 's1') != J.leggi(v_s2_1, 's2'))) and (J.leggi(v_s1_1, 's1') != J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_a2_1, 'a2') > J.leggi(v_s1_1, 's1'))):
                    for v_f_2 in ['1', '2']:
                        v_acc_2 = v_spia_2 = J.MANCANTE
                        v_acc_2 = J.elemento((J.leggi(v_a1_1, 'a1') if (v_f_2 == '1') else J.leggi(v_a2_1, 'a2')), slice(0, 5, None))
                        v_spia_2 = J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), J.leggi(v_gd_1, 'gd'), '_', v_f_2)
                        if (((J.leggi(v_acc_2, 'acc') >= J.leggi(v_dd_1, 'dd')) and c.is_state(J.leggi(v_spia_2, 'spia'), 'off')) and (J.leggi(v_spia_2, 'spia') not in J.attributo(J.leggi(v_ns, 'ns'), 'spie'))):
                            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spie', (J.attributo(J.leggi(v_ns, 'ns'), 'spie') + [J.leggi(v_spia_2, 'spia')]))
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'spie'), ',')))
    return ''.join(_o)


def m1091(c, V):
    # {{ {'Velocità 0': 'input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'Velocità 2': '...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'Velocità 2': c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'Velocità 3': c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'Velocità 4': c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'Notturna': c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'Iperventilazione': c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'Free Cooling': c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')}, 'get'), V['vel_fine_delta'], '')))
    return ''.join(_o)


def m1092(c, V):
    # {{ memoria_inquinanti_fine_delta }}
    _o = []
    _o.append(J.testo(V['memoria_inquinanti_fine_delta']))
    return ''.join(_o)


def m1093(c, V):
    # {{ (['input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'input_boolean.vmc_master_sp...
    _o = []
    _o.append(J.testo(J.f_join((J.f_list(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')], c.test('eq'), V['memoria_inquinanti_fine_delta'])) + [c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')]), ',')))
    return ''.join(_o)


def m1094(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state(memoria_i...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(V['memoria_inquinanti_fine_delta'], 'on')))))
    return ''.join(_o)


def m1095(c, V):
    # {{ vel_fine_delta == 'Velocità 0' and (is_state('input_boolean.vmc_master_spia_velocita...
    _o = []
    _o.append(J.testo(((V['vel_fine_delta'] == 'Velocità 0') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m1096(c, V):
    # {%- set non_eseguito = states('input_text.vmc_master_comando_non_eseguito') -%} {%- set...
    v_non_eseguito = v_vel = J.MANCANTE
    _o = []
    v_non_eseguito = c.states(c.N('input_text.vmc_master_comando_non_eseguito'))
    v_vel = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    _o.append(J.testo(((V['vel_fine_delta'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling']) and (not ((((J.leggi(v_non_eseguito, 'non_eseguito') not in ['', 'unknown', 'unavailable']) and ('|' in J.leggi(v_non_eseguito, 'non_eseguito'))) and (not J.t_none(J.leggi(v_vel, 'vel')))) and (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed'), 0) <= J.f_float(J.elemento(J.chiama(J.attributo(J.leggi(v_non_eseguito, 'non_eseguito'), 'split'), '|'), 1), 0)))))))
    return ''.join(_o)


def m1097(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1098(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1099(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1100(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1101(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')=...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1102(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_s...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1103(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_va...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1104(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on')))
    return ''.join(_o)


def m1105(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00001', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1106(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_cambio') | int(16) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio')), 16)))
    return ''.join(_o)


def m1107(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1108(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1109(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1110(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1111(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1112(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne scons...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'pdr']))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1113(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_cambio_inquinanti') | int(12) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_cambio_inquinanti')), 12)))
    return ''.join(_o)


def m1114(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_ripristino') | int(16) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16)))
    return ''.join(_o)


def m1115(c, V):
    # {{ states('input_number.vmc_master_attesa_pdr_ripristino_inquinanti') | int(12) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino_inquinanti')), 12)))
    return ''.join(_o)


def m1116(c, V):
    # {{ ( ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsig...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1117(c, V):
    # {{ states('input_number.vmc_master_attesa_free_sospensione') | int(24) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_sospensione')), 24)))
    return ''.join(_o)


def m1118(c, V):
    # {{ ( ( states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_...
    _o = []
    _o.append(J.testo((((((((((((((((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)']) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 0) == '00007')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 2) == 'scheda')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 1), 0) > J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')), 'last_changed'), 0), 1))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1119(c, V):
    # {{ ( ( states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_...
    _o = []
    _o.append(J.testo((((((((((((((((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)']) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 0) == '00007')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 2) == 'scheda')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 1), 0) > J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')), 'last_changed'), 0), 1))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1120(c, V):
    # {{ states('input_number.vmc_master_attesa_free_sospensione_inquinanti') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_sospensione_inquinanti')), 20)))
    return ''.join(_o)


def m1121(c, V):
    # {{ ( ( states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_...
    _o = []
    _o.append(J.testo((((((((((((((((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)']) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 0) == '00007')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 2) == 'scheda')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 1), 0) > J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')), 'last_changed'), 0), 1))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1122(c, V):
    # {{ ( ( states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_...
    _o = []
    _o.append(J.testo((((((((((((((((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)']) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 0) == '00007')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 2) == 'scheda')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), 1), 0) > J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')), 'last_changed'), 0), 1))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1123(c, V):
    # {{ states('input_number.vmc_master_attesa_free_ripristino') | int(24) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_ripristino')), 24)))
    return ''.join(_o)


def m1124(c, V):
    # {{ states('input_number.vmc_master_attesa_free_ripristino_inquinanti') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_ripristino_inquinanti')), 20)))
    return ''.join(_o)


def m1125(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc') == 'off...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off') and (((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1126(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr') == 'off' and ...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1127(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr') == 'off' and ...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1128(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Cooling']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1129(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Cooling']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1130(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Heating']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1131(c, V):
    # {{ ( states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') in ['Di...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) in ['Disabilitata', 'Free Heating']) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m1132(c, V):
    # {{ ( ( ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') ==...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off') and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1133(c, V):
    # {{ ( ( ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') ==...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off') and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1134(c, V):
    # {{ states('input_number.vmc_master_attesa_blackout_rilevazione') | int(32) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))
    return ''.join(_o)


def m1135(c, V):
    # {{ ( states('sensor.vmc_master_status_ip_interfaccia') == "OFF-Line" and states('sensor...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1136(c, V):
    # {{ ( states('sensor.vmc_master_status_ip_interfaccia') == "OFF-Line" and states('sensor...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)
