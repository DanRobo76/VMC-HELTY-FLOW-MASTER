"""Modelli Jinja del package, tradotti in Python (parte 7 di 9).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0634(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0635(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0636(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0637(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0638(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0639(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0640(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0641(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0642(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0643(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0644(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0645(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')))
    return ''.join(_o)


def m0646(c, V):
    # {{ ( ( states('input_boolean.vmc_master_spia_co2_o_voc')== 'on'and states('input_boolea...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))))
    return ''.join(_o)


def m0647(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'off') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')))
    return ''.join(_o)


def m0648(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') not in ['Velo...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in ['Velocità 0', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0649(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != vel_prima_...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0650(c, V):
    # {{ not (is_state('sensor.vmc_master_status_ventola', 'unavailable') and is_state('input...
    _o = []
    _o.append(J.testo((not ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0651(c, V):
    # {{ not( ( states('input_boolean.vmc_master_spia_co2_o_voc')== 'on'and states('input_boo...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or ((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on'))))))
    return ''.join(_o)


def m0652(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0653(c, V):
    # {{ (states('input_boolean.vmc_master_spia_co2_o_voc')=='on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0654(c, V):
    # {{ (states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_boolean....
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0655(c, V):
    # {{ ( states('input_boolean.vmc_master_spia_co2_o_voc')=='on' and states('input_boolean....
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0656(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario') == 'on' ...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))))
    return ''.join(_o)


def m0657(c, V):
    # {{ (states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia') == 'on'...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'on') or (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on')))))
    return ''.join(_o)


def m0658(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_1') == 'on' or states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on'))))
    return ''.join(_o)


def m0659(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_2') == 'on' or states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))))
    return ''.join(_o)


def m0660(c, V):
    # {{ states('sensor.vmc_master_status_ventola') in ['unavailable', 'unknown', ''] and ( s...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola')) in ['unavailable', 'unknown', '']) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on')))))
    return ''.join(_o)


def m0661(c, V):
    # {{ states('input_number.vmc_master_fase_riallineamento_al_riavvio') | float(0) >= 1 and...
    _o = []
    _o.append(J.testo((((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 1) and (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) <= 3)) and (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed') - J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))))
    return ''.join(_o)


def m0662(c, V):
    # {{ as_timestamp(states.input_boolean.vmc_master_spia_calendario_comando_non_eseguito.la...
    _o = []
    _o.append(J.testo((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')))) else 0)))
    return ''.join(_o)


def m0663(c, V):
    # {{ states('sensor.vmc_master_status_ip_interfaccia') == 'ON-Line' and states('input_boo...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))))
    return ''.join(_o)


def m0664(c, V):
    # {{ comando_non_eseguito_dalle }}
    _o = []
    _o.append(J.testo(V['comando_non_eseguito_dalle']))
    return ''.join(_o)


def m0665(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_1') == 'off' and states('inp...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))))
    return ''.join(_o)


def m0666(c, V):
    # {{ states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia') == 'off'...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))))
    return ''.join(_o)


def m0667(c, V):
    # {% set codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '...
    v_codici = v_lettura = J.MANCANTE
    _o = []
    v_codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Cooling'}
    _o.append(' ')
    v_lettura = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',')
    _o.extend((' ', J.testo(((((J.f_length(J.leggi(v_lettura, 'lettura')) > 1) and (J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.elemento(J.leggi(v_lettura, 'lettura'), 1), 'Non disponibile') == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) <= J.f_float(V['comando_non_eseguito_dalle'], 0))))))
    return ''.join(_o)


def m0668(c, V):
    # {{ not (states('input_boolean.vmc_master_spia_co2_o_voc') == 'on' and (states('input_bo...
    _o = []
    _o.append(J.testo((not ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on') or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off'))))))
    return ''.join(_o)


def m0669(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc') == 'on' and (states('input_boolean...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on') or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario')) == 'off')))))
    return ''.join(_o)


def m0670(c, V):
    # {{ (states('input_text.vmc_master_comando_non_eseguito') ~ '|0').split('|') }}
    _o = []
    _o.append(J.testo(J.chiama(J.attributo(J.concat(c.states(c.N('input_text.vmc_master_comando_non_eseguito')), '|0'), 'split'), '|')))
    return ''.join(_o)


def m0671(c, V):
    # {{ comando_non_eseguito[0] }}
    _o = []
    _o.append(J.testo(J.elemento(V['comando_non_eseguito'], 0)))
    return ''.join(_o)


def m0672(c, V):
    # {{ comando_non_eseguito[1] | float(0) }}
    _o = []
    _o.append(J.testo(J.f_float(J.elemento(V['comando_non_eseguito'], 1), 0)))
    return ''.join(_o)


def m0673(c, V):
    # {{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'notturna', 'Iperventilazione': 'iperventilazione', 'Free Cooling': 'freecooling'}, 'get'), J.elemento(V['comando_non_eseguito'], 0), '')))
    return ''.join(_o)


def m0674(c, V):
    # {%- set vel = states.sensor.vmc_master_status_ventola_lettura_codice_interpretato -%} {...
    v_vel = J.MANCANTE
    _o = []
    v_vel = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    _o.append(J.testo((((((((V['comando_vmc'] != '') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (not J.t_none(J.leggi(v_vel, 'vel')))) and (J.attributo(J.leggi(v_vel, 'vel'), 'state') != V['velocita_del_comando'])) and (J.as_timestamp(J.attributo(J.leggi(v_vel, 'vel'), 'last_changed'), 0) <= V['comando_non_eseguito_dalle']))))
    return ''.join(_o)


def m0675(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == velocita_d...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_del_comando']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0676(c, V):
    # {{ velocita_del_comando }}|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend((J.testo(V['velocita_del_comando']), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0677(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == veloc...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_del_comando']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0678(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_calendario_black_out', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'on')))
    return ''.join(_o)


def m0679(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Lun...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Lunedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Lunedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_lunedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_lunedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0680(c, V):
    # {{ (states('sensor.vmc_master_alert_monitoraggio_co2') == 'Allerta' or states('sensor.v...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (not V['black_out_durante_la_fascia']))))
    return ''.join(_o)


def m0681(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Mar...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Martedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Martedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_martedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_martedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0682(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Mer...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Mercoledi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Mercoledi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_mercoledi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_mercoledi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0683(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Gio...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Giovedi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Giovedi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_giovedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_giovedi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0684(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Ven...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Venerdi') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Venerdi')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_venerdi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_venerdi_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0685(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Sab...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Sabato') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Sabato')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_sabato_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_sabato_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0686(c, V):
    # {{ not ( states('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2') == "Dom...
    _o = []
    _o.append(J.testo((not ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == 'Domenica') and (c.states(c.N('sensor.vmc_master_status_spegnimento_vmc_tramite_calendario_2')) == 'Domenica')) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_accensione_domenica_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.chiama(J.attributo(J.strptime(c.states(c.N('input_datetime.vmc_master_spegnimento_domenica_2')), '%H:%M:%S'), 'strftime'), '%H:%M'))))))
    return ''.join(_o)


def m0687(c, V):
    # {{ states('sensor.vmc_master_nome_status') not in ["sconosciuto", "unknown", "", none, ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_nome_status')) not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m0688(c, V):
    # {%- set evento = [as_timestamp(states.input_boolean.vmc_master_congelamento_verifica_so...
    v_evento = v_scelta = J.MANCANTE
    _o = []
    v_evento = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_calendario_black_out')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed'), 0)])
    v_scelta = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.leggi(v_evento, 'evento'))) and ((J.as_timestamp(c.now()) - J.leggi(v_evento, 'evento')) <= 120)) and (not ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00001') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))))))
    return ''.join(_o)


def m0689(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')=='on' and states...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0690(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne sconsiglia...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")))
    return ''.join(_o)


def m0691(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0692(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')=='on' and states('...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0693(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0694(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')=='on' and states...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0695(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0696(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')=='on' and states...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0697(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0698(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')=='on' and...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0699(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'on' and states('input_boolean.v...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == ('on' if (c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on') and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego")) else 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0700(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')==...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0701(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on' ...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Free Cooling'])) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0702(c, V):
    # {{ ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')=='on' ...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Free Cooling'])) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0703(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')!='Velocità 0'...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off'))))
    return ''.join(_o)


def m0704(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')!='Velocità 0'...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0705(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Velocità ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')))))
    return ''.join(_o)


def m0706(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Free Cool...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Free Cooling')))
    return ''.join(_o)


def m0707(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Velocità ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on'))) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0708(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Free Cool./Heat.'))))
    return ''.join(_o)


def m0709(c, V):
    # {{(states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('inp...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0710(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))))
    return ''.join(_o)


def m0711(c, V):
    # {{ (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[0] == ...
    _o = []
    _o.append(J.testo(((J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 0) == '00001') and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) >= J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])))))
    return ''.join(_o)


def m0712(c, V):
    # {{ 'Velocità 0' if (is_state('input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'on'...
    _o = []
    _o.append(J.testo(('Velocità 0' if (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) else ('Velocità 1' if ((((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ('Velocità 2' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on') else ('Velocità 3' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on') else ('Velocità 4' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on') else ('Notturna' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on') else ('Iperventilazione' if c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on') else ('Free Cooling' if ((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ''))))))))))
    return ''.join(_o)


def m0713(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo((J.elemento(J.leggi(v_s, 's'), 0) if ((J.elemento(J.leggi(v_s, 's'), 0) in ['00002', '00003', '00004', '00005', '00006', '00007']) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round((J.as_timestamp(c.now()) - J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8)), 1))) else '')))
    return ''.join(_o)


def m0714(c, V):
    # {{ vel_ripristino_inquinanti == 'Velocità 0' }}
    _o = []
    _o.append(J.testo((V['vel_ripristino_inquinanti'] == 'Velocità 0')))
    return ''.join(_o)


def m0715(c, V):
    # {{ vel_fine_inquinanti == 'Velocità 0' and (is_state('input_boolean.vmc_master_spia_vel...
    _o = []
    _o.append(J.testo(((((V['vel_fine_inquinanti'] == 'Velocità 0') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))
    return ''.join(_o)


def m0716(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'off')...
    _o = []
    _o.append(J.testo(((c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off') and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((((V['vel_ripristino_inquinanti'] != '') and (V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])) and (V['vel_fine_inquinanti'] != V['vel_ripristino_inquinanti'])) and (V['velocita_1_scelta_nell_attesa'] or ((not ((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1'))) and (not ((V['vel_fine_inquinanti'] == 'Velocità 1') and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')))))) or (((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1')) and (V['scelta_nell_attesa'] != ''))) or ((((V['vel_fine_inquinanti'] == 'Velocità 0') and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))))
    return ''.join(_o)


def m0717(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='on' or states('input_b...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on'))))
    return ''.join(_o)


def m0718(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')=='on' and states('input_...
    _o = []
    _o.append(J.testo((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0719(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0720(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0721(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0722(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0723(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0724(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0'))))
    return ''.join(_o)


def m0725(c, V):
    # {{ is_state('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia', 'on') and s...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0726(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Velocit...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0727(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.extend((J.testo((('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0728(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Ve...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0729(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.append(J.testo((('Velocità 1' if ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')))
    return ''.join(_o)


def m0730(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')=='on' or (stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on') or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0731(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0732(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0733(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0734(c, V):
    # {{( states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'on' or states('inpu...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0735(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='off' and states('i...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0736(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('in...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0737(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0738(c, V):
    # {{ states.sensor.vmc_master_status_ventola_lettura_codice_interpretato is not none and ...
    _o = []
    _o.append(J.testo((((not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (not J.t_none(c.oggetto(c.N('input_boolean.vmc_master_spia_co2_o_voc'))))) and (J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed') <= J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_co2_o_voc')), 'last_changed')))))
    return ''.join(_o)


def m0739(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'on' or states('inpu...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and (((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0740(c, V):
    # {{( states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('in...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and (((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0741(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0742(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0743(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0744(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0745(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0746(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0747(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0748(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0749(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0750(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0751(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0752(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0753(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0754(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0755(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0756(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0757(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0758(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0759(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0760(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0761(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nott...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0762(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0763(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0764(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0765(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0766(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iper...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0767(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0768(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0769(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) else 0)))
    return ''.join(_o)


def m0770(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0771(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0772(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0773(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='off' and states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0774(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))
    return ''.join(_o)


def m0775(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='off' and states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0776(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))
    return ''.join(_o)


def m0777(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0778(c, V):
    # {{ ((states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progr...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0779(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0780(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0781(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0782(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0783(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0784(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0785(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0786(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0787(c, V):
    # {{ trigger.id not in ['Congelamento ON', 'spia_velocita_0_congelamento'] and is_state('...
    _o = []
    _o.append(J.testo((((J.attributo(V['trigger'], 'id') not in ['Congelamento ON', 'spia_velocita_0_congelamento']) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on'))))
    return ''.join(_o)


def m0788(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_congelamento')== 'off' and states('i...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))))
    return ''.join(_o)


def m0789(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0790(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0791(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0'))))
    return ''.join(_o)


def m0792(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')=='on' or states('input_boolean.vmc...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on'))))
    return ''.join(_o)


def m0793(c, V):
    # {{ not(states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='on' or states...
    _o = []
    _o.append(J.testo((not ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0794(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='on' or states('in...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))
    return ''.join(_o)


def m0795(c, V):
    # {{ not(states('input_boolean.vmc_master_spia_co2_o_voc')=='on' or states('input_boolean...
    _o = []
    _o.append(J.testo((not (((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))))
    return ''.join(_o)


def m0796(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off'))))
    return ''.join(_o)


def m0797(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on'))))
    return ''.join(_o)


def m0798(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1'))))
    return ''.join(_o)


def m0799(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2'))))
    return ''.join(_o)


def m0800(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3'))))
    return ''.join(_o)


def m0801(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4'))))
    return ''.join(_o)


def m0802(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione'))))
    return ''.join(_o)


def m0803(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna'))))
    return ''.join(_o)


def m0804(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling'))))
    return ''.join(_o)


def m0805(c, V):
    # {%- set g = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica'][no...
    v_inizio = V.get('inizio', J.MANCANTE)
    v_da = V.get('da', J.MANCANTE)
    v_g = v_G = v_n = v_sp = v_ns = J.MANCANTE
    _o = []
    v_g = J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    v_G = J.elemento(['Lunedi', 'Martedi', 'Mercoledi', 'Giovedi', 'Venerdi', 'Sabato', 'Domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    v_n = J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M')
    v_sp = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_ns = J.namespace(spie=[])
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
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'spie'), ',')))
    return ''.join(_o)


def m0806(c, V):
    # {{ fasce_dentro_l_allerta }}
    _o = []
    _o.append(J.testo(V['fasce_dentro_l_allerta']))
    return ''.join(_o)


def m0807(c, V):
    # {{ fasce_dentro_l_allerta != '' }}
    _o = []
    _o.append(J.testo((V['fasce_dentro_l_allerta'] != '')))
    return ''.join(_o)


def m0808(c, V):
    # {% set g = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica'][now...
    v_g = v_G = v_n = v_in1 = v_in2 = v_sp1 = v_sp2 = v_cal = v_ok1 = v_ok2 = v_altro = J.MANCANTE
    _o = []
    v_g = J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    _o.append(' ')
    v_G = J.elemento(['Lunedi', 'Martedi', 'Mercoledi', 'Giovedi', 'Venerdi', 'Sabato', 'Domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    _o.append(' ')
    v_n = J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M')
    _o.append(' ')
    v_in1 = ((J.leggi(v_n, 'n') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.leggi(v_g, 'g'))), slice(0, 5, None))) and (J.leggi(v_n, 'n') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.leggi(v_g, 'g'))), slice(0, 5, None))))
    _o.append(' ')
    v_in2 = ((J.leggi(v_n, 'n') >= J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_accensione_'), J.leggi(v_g, 'g'), '_2')), slice(0, 5, None))) and (J.leggi(v_n, 'n') < J.elemento(c.states(J.concat(c.N('input_datetime.vmc_master_spegnimento_'), J.leggi(v_g, 'g'), '_2')), slice(0, 5, None))))
    _o.append(' ')
    v_sp1 = c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_1'), 'on')
    _o.append(' ')
    v_sp2 = c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_2'), 'on')
    _o.append(' ')
    v_cal = c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')
    _o.append(' ')
    v_ok1 = (c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.leggi(v_G, 'G'))
    _o.append(' ')
    v_ok2 = (c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.leggi(v_G, 'G'))
    _o.append(' ')
    v_altro = J.namespace(sp=False)
    _o.append(' ')
    for v_d_1 in (_x for _x in ['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'] for v_d_1 in [_x] if (v_d_1 != J.leggi(v_g, 'g'))):
        J.imposta_ns(J.leggi(v_altro, 'altro'), 'sp', ((J.attributo(J.leggi(v_altro, 'altro'), 'sp') or c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), v_d_1, '_1'), 'on')) or c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_calendario_'), v_d_1, '_2'), 'on')))
    _o.extend((' ', J.testo(((((J.attributo(J.leggi(v_altro, 'altro'), 'sp') or (J.leggi(v_sp1, 'sp1') and (not J.leggi(v_in1, 'in1')))) or (J.leggi(v_sp2, 'sp2') and (not J.leggi(v_in2, 'in2')))) or (((J.leggi(v_cal, 'cal') and J.leggi(v_ok1, 'ok1')) and J.leggi(v_in1, 'in1')) and (not J.leggi(v_sp1, 'sp1')))) or (((J.leggi(v_cal, 'cal') and J.leggi(v_ok2, 'ok2')) and J.leggi(v_in2, 'in2')) and (not J.leggi(v_sp2, 'sp2')))))))
    return ''.join(_o)


def m0809(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = v_chiavi = v_inizio = v_fine = v_ora = v_ns = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_fine = c.oggetto(c.N('sensor.vmc_master_congelamento_verifica_soglia'))
    v_ora = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_ns = J.namespace(memoria='')
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    if ((((((J.elemento(J.leggi(v_s, 's'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and (J.leggi(v_ora, 'ora') > J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0))) and ((J.elemento(J.leggi(v_s, 's'), 0) != '00000') or ((not J.t_none(J.leggi(v_fine, 'fine'))) and (J.leggi(v_ora, 'ora') > J.as_timestamp(J.attributo(J.leggi(v_fine, 'fine'), 'last_changed'), 0))))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0)))))
    return ''.join(_o)


def m0810(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ scelta_fine_congelamento ~ '_congelament...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['scelta_fine_congelamento'], '_congelamento')))
    return ''.join(_o)


def m0811(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['scelta_fine_congelamento'], '_congelamento')), ',')))
    return ''.join(_o)


def m0812(c, V):
    # {{ scelta_fine_congelamento != '' }}
    _o = []
    _o.append(J.testo((V['scelta_fine_congelamento'] != '')))
    return ''.join(_o)


def m0813(c, V):
    # {{ states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))))
    return ''.join(_o)


def m0814(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'on')))
    return ''.join(_o)


def m0815(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on'))) and (not c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))) and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')))))
    return ''.join(_o)


def m0816(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'on')))
    return ''.join(_o)


def m0817(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0818(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'on')))
    return ''.join(_o)


def m0819(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0820(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'on')))
    return ''.join(_o)


def m0821(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0822(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'on')))
    return ''.join(_o)


def m0823(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0824(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'on')))
    return ''.join(_o)


def m0825(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0826(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'on')))
    return ''.join(_o)


def m0827(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0828(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'on')))
    return ''.join(_o)


def m0829(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programm...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))
    return ''.join(_o)


def m0830(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programm...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0831(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))
    return ''.join(_o)


def m0832(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))
    return ''.join(_o)


def m0833(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))
    return ''.join(_o)


def m0834(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')))
    return ''.join(_o)


def m0835(c, V):
    # {{ trigger.from_state is not none and trigger.to_state is not none and trigger.from_sta...
    _o = []
    _o.append(J.testo(((((not J.t_none(J.attributo(V['trigger'], 'from_state'))) and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) and (J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'attributes'), 'options') != J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'attributes'), 'options'))) and (J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'context'), 'id') in J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')), 'split'))))))
    return ''.join(_o)


def m0836(c, V):
    # {{ repeat.item }}
    _o = []
    _o.append(J.testo(J.attributo(V['repeat'], 'item')))
    return ''.join(_o)


def m0837(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0838(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0839(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0840(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0841(c, V):
    # VMC "{{ states('sensor.vmc_master_nome_status') }}"
    _o = []
    _o.extend(('VMC "', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '"'))
    return ''.join(_o)


def m0842(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_external_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))), ' °C\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0843(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_internal_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))), ' °C\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0844(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_external_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0845(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_internal_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0846(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_co2_internal_entity') }} Impiega...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_co2_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_co2_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_co2_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0847(c, V):
    # Non Disponibile: {{ states('input_select.vmc_master_selected_notification_device') }} I...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_select.vmc_master_selected_notification_device'))), "\nImpiegato per l'Invio delle Notifiche sul cellulare: le notifiche non vengono inviate. Scegliere di nuovo il dispositivo in Opzioni - Sensori da Selezionare, voce «Seleziona Dispositivo per Invio Notifica».\nData ", J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0848(c, V):
    # Avviso ogni 24 ore: Verificare Filtro, data {{ now().strftime('%d-%m-%Y') }}, ore {{ no...
    _o = []
    _o.extend(('Avviso ogni 24 ore: Verificare Filtro, data ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ', ore ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0849(c, V):
    # {{ ( states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')=='Veri...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Verificare Filtro') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line'))))
    return ''.join(_o)


def m0850(c, V):
    # {{ states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')=='Verifi...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Verificare Filtro') and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on'))))
    return ''.join(_o)


def m0851(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)
