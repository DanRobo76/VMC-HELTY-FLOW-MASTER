"""Modelli Jinja del package, tradotti in Python (parte 11 di 12).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m1141(c, V):
    # {{ ( states('input_text.vmc_master_nome_da_inserire') is match('^[A-Za-z0-9_-]{1,10}$')...
    _o = []
    _o.append(J.testo(((((((((((J.t_match(c.states(c.N('input_text.vmc_master_nome_da_inserire')), '^[A-Za-z0-9_-]{1,10}$') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1142(c, V):
    # {{ states('input_number.vmc_master_attesa_avvisi') | int(5) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_avvisi')), 5)))
    return ''.join(_o)


def m1143(c, V):
    # {%- set _i = states('sensor.vmc_master_versione_corrente') | trim | regex_replace('^[^0...
    v__i = v__r = v__nuova = v__valida = J.MANCANTE
    _o = []
    v__i = J.f_regex_replace(J.f_trim(c.states(c.N('sensor.vmc_master_versione_corrente'))), '^[^0-9]*', '')
    v__r = J.f_regex_replace(J.f_trim(c.states(c.N('sensor.vmc_master_versione_repository'))), '^[^0-9]*', '')
    v__nuova = ((J.t_match(J.leggi(v__i, '_i'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$') and J.t_match(J.leggi(v__r, '_r'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$')) and (((J.f_list(J.f_map(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 0), 'split'), '.'), 'int')) + J.elemento([0, 0], slice(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 0), 'count'), '.'), None, None))) + ([0, J.f_int(J.elemento(J.chiama(J.attributo(J.leggi(v__r, '_r'), 'split'), 'b'), 1))] if ('b' in J.leggi(v__r, '_r')) else [1, 0])) > ((J.f_list(J.f_map(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 0), 'split'), '.'), 'int')) + J.elemento([0, 0], slice(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 0), 'count'), '.'), None, None))) + ([0, J.f_int(J.elemento(J.chiama(J.attributo(J.leggi(v__i, '_i'), 'split'), 'b'), 1))] if ('b' in J.leggi(v__i, '_i')) else [1, 0]))))
    v__valida = (J.t_match(J.leggi(v__i, '_i'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$') and J.t_match(J.leggi(v__r, '_r'), '^[0-9]+([.][0-9]+)*(b[0-9]+)?$'))
    _o.append(J.testo(((((((((((((J.leggi(v__valida, '_valida') and (not J.leggi(v__nuova, '_nuova'))) and (c.states(c.N('sensor.vmc_master_versione_repository')) != 'Errore Connessione')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1144(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_avvio') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio')), 8)))
    return ''.join(_o)


def m1145(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio_spia_pdr')), 8)))
    return ''.join(_o)


def m1146(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_fine') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8)))
    return ''.join(_o)


def m1147(c, V):
    # {{ states('input_number.vmc_master_attesa_inquinanti_memoria') | int(8) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)))
    return ''.join(_o)


def m1148(c, V):
    # {{ ( states('sensor.vmc_master_congelamento_verifica_soglia') == 'Si' and states('senso...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1149(c, V):
    # {{ ( states('sensor.vmc_master_congelamento_verifica_soglia') != 'Si' and states('senso...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia')) != 'Si') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'on'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1150(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocit...
    _o = []
    _o.append(J.testo((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1151(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00001', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1152(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1153(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1154(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Veloci...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1155(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperve...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1156(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nottur...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1157(c, V):
    # {{ ( (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free C...
    _o = []
    _o.append(J.testo((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'congelamento'])) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1158(c, V):
    # {{ ( ( ( (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione'])) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'off') or (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0')) or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1159(c, V):
    # {{ states('input_number.vmc_master_attesa_free_annullamento') | int(20) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_free_annullamento')), 20)))
    return ''.join(_o)


def m1160(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsigli...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and ((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Velocità 1', 'Free Cooling'])) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta'))) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))))
    return ''.join(_o)


def m1161(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsigli...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)')) or ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Nessuna Allerta Free Heating Programmato', 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')))) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Free Cooling']) or (((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('input_select.vmc_master_speed_umidita')) != 'Velocità 0')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')))) and (not (((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and ((c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) != 'on') or (c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Velocità 0'))) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')))) and (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Nessuna Allerta') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Nessuna Allerta')) or (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1162(c, V):
    # {{ ( (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto') == "Se ne sconsig...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and ((((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Velocità 0', 'Velocità 1', 'Free Cooling'])) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta'))) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))))
    return ''.join(_o)


def m1163(c, V):
    # {{ states('sensor.vmc_master_temperatura_esterna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_temperatura_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1164(c, V):
    # {{ states('sensor.vmc_master_temperatura_interna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_temperatura_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1165(c, V):
    # {{ states('sensor.vmc_master_umidita_esterna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1166(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_umidita_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1167(c, V):
    # {{ states('sensor.vmc_master_co2_interna_selezionata') == '-100' and not states('input_...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_co2_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_co2_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1168(c, V):
    # {{ not states('input_select.vmc_master_selected_notification_device').startswith('Aggio...
    _o = []
    _o.append(J.testo((((((((((((((not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_notification_device')), 'startswith'), 'Aggiorna Elenco')) and (c.states(c.N('input_select.vmc_master_selected_notification_device')) not in ['unknown', 'unavailable', ''])) and (c.states(c.N('input_select.vmc_master_selected_notification_device')) not in J.f_list(J.f_map(J.f_select(J.f_map(J.f_reject(J.f_select(c.integration_entities('mobile_app'), 'match', 'device_tracker'), c.test('is_state'), 'unavailable'), c.filtro('device_attr'), 'name'), c.test('string')), 'slugify')))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1169(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1170(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') != 'Velocità ...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1171(c, V):
    # {{ states('sensor.vmc_master_temperatura_esterna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_temperatura_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1172(c, V):
    # {{ states('sensor.vmc_master_temperatura_interna_selezionata') == '-100' and not states...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_temperatura_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_temp_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1173(c, V):
    # {{ states('sensor.vmc_master_umidita_esterna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_external_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1174(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_selezionata') == '-100' and not states('in...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_umidita_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1175(c, V):
    # {{ states('sensor.vmc_master_co2_interna_selezionata') == '-100' and not states('input_...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('sensor.vmc_master_co2_interna_selezionata')) == '-100') and (not J.chiama(J.attributo(c.states(c.N('input_select.vmc_master_selected_co2_internal_entity')), 'startswith'), 'Aggiorna Elenco'))) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1176(c, V):
    # {{ states('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale') in ['unknown', '...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_spia_pannello_alert_monitoraggio_totale')) in ['unknown', 'unavailable', '', 'sconosciuto', 'Non disponibile', None]) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off'))))
    return ''.join(_o)


def m1177(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita') == 'on' a...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1178(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_avvio') | int(28) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_avvio')), 28)))
    return ''.join(_o)


def m1179(c, V):
    # {{ ( states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita') == 'on' a...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) or (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'off')) or (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == c.states(c.N('input_select.vmc_master_speed_umidita'))) or ((c.states(c.N('input_select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) in ['Free Cooling', 'Velocità 1']))) and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1180(c, V):
    # {{ states('input_number.vmc_master_attesa_umidita_fine') | int(28) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_fine')), 28)))
    return ''.join(_o)


def m1181(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) == 'Allerta') or (c.states(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and (((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)) or (c.states(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')) == 'on')))))
    return ''.join(_o)


def m1182(c, V):
    # {%- set t = states('input_number.vmc_master_attesa_umidita_memoria') | int(4) -%} {%- s...
    v_t = v_avvio = v_nomi = v_k = v_uguale = v_t0 = v_r = v_c = v_memorie = v_z = v_t_z = v_m0 = v_t_m0 = v_nq = v_mai_a_0 = v_da_0 = v_in_moto = v_s = v_p = v_x = v_dx = J.MANCANTE
    _o = []
    v_t = J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_memoria')), 4)
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_nomi = ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cool./Heat.']
    v_k = J.chiama(J.attributo({'Velocità 1': 1, 'Velocità 2': 2, 'Velocità 3': 3, 'Velocità 4': 4, 'Iperventilazione': 5, 'Notturna': 6, 'Free Cool./Heat.': 7}, 'get'), J.leggi(v_avvio, 'avvio'), (-1))
    v_uguale = ((J.leggi(v_avvio, 'avvio') == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) or ((J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) in ['Free Cooling', 'Free Heating', 'Free Cool./Heat.'])))
    v_t0 = J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_r = (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0'])
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_memorie = [c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_1')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_2')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_3')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_4')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_iperventilazione')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_notturna')), c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_freecooling'))]
    v_z = J.elemento(J.leggi(v_memorie, 'memorie'), 0)
    v_t_z = (J.as_timestamp(J.attributo(J.leggi(v_z, 'z'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_z, 'z'))) else 0)
    v_m0 = c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'))
    v_t_m0 = (J.as_timestamp(J.attributo(J.leggi(v_m0, 'm0'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_m0, 'm0'))) else 0)
    v_nq = J.namespace(qc2=False, moto=False, avvio=False, da=J.leggi(v_t0, 't0'), mem=(-1), viaggio=False)
    for v_m_1, v_loop_1 in J.LoopContext(J.elemento(J.leggi(v_memorie, 'memorie'), slice(1, None, None)), J.Indefinito):
        if (((((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')) and (J.f_abs((J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) - J.leggi(v_t_z, 't_z'))) <= 0.5)) and (J.f_abs((J.leggi(v_t_m0, 't_m0') - J.leggi(v_t_z, 't_z'))) <= 0.5)) and (not ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index')), 0) - J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0))) <= 0.5)))):
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'qc2', True)
        if ((not J.t_none(v_m_1)) and (((J.attributo(v_m_1, 'state') == 'on') and (J.f_abs((J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) - J.leggi(v_t0, 't0'))) <= 1)) or ((J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) >= (J.leggi(v_t0, 't0') - 1)) and ((((J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')) == J.leggi(v_avvio, 'avvio')) or ((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index')), 0) < J.leggi(v_t0, 't0')) and ((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index')), 0) > 0) or (J.f_max(J.f_map(J.leggi(v_r, 'r'), 'float', 0)) == 0)))) or ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index')), 0) - J.leggi(v_t0, 't0'))) <= 1))) or ((J.attributo(v_loop_1, 'index0') == 6) and (J.f_abs((J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) - J.leggi(v_t0, 't0'))) <= 1)))))):
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'moto', True)
    for v_j_1 in ([J.leggi(v_k, 'k'), 1] if (J.leggi(v_k, 'k') == 7) else [J.leggi(v_k, 'k')]):
        if ((J.f_length(J.leggi(v_c, 'c')) < 8) or ((J.f_float(J.elemento(J.leggi(v_c, 'c'), v_j_1), 0) >= (J.leggi(v_t0, 't0') - 1)) and (not (((((((J.f_length(J.leggi(v_c, 'c')) == 16) and (J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), v_j_1), 0) - J.leggi(v_t0, 't0')), 1) > 1)) and (J.f_float(J.elemento(J.leggi(v_c, 'c'), (8 + v_j_1)), 0) <= 0)) and (not J.t_none(J.leggi(v_z, 'z')))) and (J.attributo(J.leggi(v_z, 'z'), 'state') == 'off')) and (J.leggi(v_t_z, 't_z') > (J.leggi(v_t0, 't0') + 1))) and (J.leggi(v_t_m0, 't_m0') >= (J.leggi(v_t0, 't0') + 1)))))):
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'avvio', True)
    v_mai_a_0 = (((not J.t_none(J.leggi(v_z, 'z'))) and (J.attributo(J.leggi(v_z, 'z'), 'state') == 'off')) and (J.leggi(v_t_z, 't_z') <= (J.leggi(v_t0, 't0') + 1)))
    v_da_0 = ((((not J.t_none(J.leggi(v_z, 'z'))) and (J.attributo(J.leggi(v_z, 'z'), 'state') == 'off')) and (J.leggi(v_t_z, 't_z') > (J.leggi(v_t0, 't0') + 1))) and ((J.leggi(v_t_m0, 't_m0') < (J.leggi(v_t0, 't0') + 1)) or (J.attributo(J.leggi(v_nq, 'nq'), 'qc2') and (not ((J.leggi(v_t0, 't0') > 0) and (J.f_abs((J.f_float(c.states(c.N('input_text.vmc_master_avvio_umidita_in_moto')), 0) - J.leggi(v_t0, 't0'))) <= 1))))))
    v_in_moto = (J.leggi(v_mai_a_0, 'mai_a_0') or (((J.attributo(J.leggi(v_nq, 'nq'), 'moto') or (((J.leggi(v_t0, 't0') > 0) and (J.leggi(v_k, 'k') > 0)) and (not J.attributo(J.leggi(v_nq, 'nq'), 'avvio')))) or ((J.leggi(v_t0, 't0') > 0) and (J.f_abs((J.f_float(c.states(c.N('input_text.vmc_master_avvio_umidita_in_moto')), 0) - J.leggi(v_t0, 't0'))) <= 1))) and (not J.leggi(v_da_0, 'da_0'))))
    for v_m_1, v_loop_1 in J.LoopContext(J.leggi(v_memorie, 'memorie'), J.Indefinito):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'da', J.f_max([J.attributo(J.leggi(v_nq, 'nq'), 'da'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'mem', J.attributo(v_loop_1, 'index0'))
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', ''])
    v_p = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|') + ['', '0', ''])
    v_x = (J.leggi(v_p, 'p') if (J.elemento(J.leggi(v_s, 's'), 0) == J.concat('0000', J.leggi(v_k, 'k'))) else J.leggi(v_s, 's'))
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_y_1 = J.MANCANTE
        v_y_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if ((((J.f_length(J.leggi(v_y_1, 'y')) in [2, 3]) and (J.elemento(J.leggi(v_y_1, 'y'), 0) == J.f_string(J.leggi(v_k, 'k')))) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.leggi(v_k, 'k')), 0) - J.f_float(J.elemento(J.leggi(v_y_1, 'y'), 1), 0))) < 0.05)):
            J.imposta_ns(J.leggi(v_nq, 'nq'), 'viaggio', True)
    v_dx = J.f_round((J.as_timestamp(c.now()) - J.f_float(J.elemento(J.leggi(v_x, 'x'), 1), 0)), 2)
    if ((((((((((((J.leggi(v_k, 'k') > 0) and J.leggi(v_uguale, 'uguale')) and (not J.leggi(v_in_moto, 'in_moto'))) and (not J.attributo(J.leggi(v_nq, 'nq'), 'viaggio'))) and (J.elemento(J.leggi(v_x, 'x'), 2) in ['scheda', 'lettura'])) and (J.elemento(J.leggi(v_x, 'x'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_x, 'x'), 0) != J.concat('0000', J.leggi(v_k, 'k')))) and (J.f_int(J.elemento(J.leggi(v_x, 'x'), 0)) != J.attributo(J.leggi(v_nq, 'nq'), 'mem'))) and (J.f_float(J.elemento(J.leggi(v_x, 'x'), 1), 0) > J.attributo(J.leggi(v_nq, 'nq'), 'da'))) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (J.f_float(J.elemento(J.leggi(v_c, 'c'), J.leggi(v_k, 'k')), 0) < J.f_float(J.elemento(J.leggi(v_x, 'x'), 1), 0))) and (0 <= J.leggi(v_dx, 'dx'))):
        _o.append(J.testo(J.f_round(J.f_max([(J.leggi(v_t, 't') - J.leggi(v_dx, 'dx')), 0]), 2)))
    else:
        _o.append(J.testo(J.leggi(v_t, 't')))
    return ''.join(_o)


def m1183(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1184(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1185(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1186(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Velocità...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1187(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Notturna...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1188(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Ipervent...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1189(c, V):
    # {{ ( states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')== 'Free Coo...
    _o = []
    _o.append(J.testo(((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and (c.states(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (((((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))) and ((((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 4)))))
    return ''.join(_o)


def m1190(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo(((((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1191(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_avvio') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4)))
    return ''.join(_o)


def m1192(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') != 'Si' and ( states('input...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si') and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'on'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1193(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_fine') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_fine')), 4)))
    return ''.join(_o)


def m1194(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00000', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1195(c, V):
    # {{ states('input_number.vmc_master_attesa_delta_memoria') | int(4) }}
    _o = []
    _o.append(J.testo(J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_memoria')), 4)))
    return ''.join(_o)


def m1196(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and states('sensor....
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1197(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00002', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1198(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00003', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1199(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00004', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1200(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00006', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1201(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00005', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1202(c, V):
    # {{ ( states('sensor.vmc_master_delta_temp_verifica_soglia') == 'Si' and (states('sensor...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') or (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), slice(None, None, 3)) == ['00007', 'delta']))) and ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) > (-18)) and (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) > (-18)))) and (c.states(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile')) and ((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))) and (((((((((c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))) and ((J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) == 0) or (J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0) >= 2)))))
    return ''.join(_o)


def m1203(c, V):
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


def m1204(c, V):
    # {{ states('input_text.vmc_master_last_temp_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))))
    return ''.join(_o)


def m1205(c, V):
    # {% set last_temperatura_esterna_entity = states('input_text.vmc_master_last_temp_extern...
    v_last_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_esterna_entity = c.states(c.N('input_text.vmc_master_last_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1206(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_temp_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Esterna'))) > 0))))
    return ''.join(_o)


def m1207(c, V):
    # {% set last_temperatura_esterna_entity = states('input_text.vmc_master_last_temp_extern...
    v_last_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_esterna_entity = c.states(c.N('input_text.vmc_master_last_temp_external_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_temp_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Esterna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_temperatura_esterna_entity, 'last_temperatura_esterna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1208(c, V):
    # {{ states('input_select.vmc_master_selected_temp_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_temp_external_entity'))))
    return ''.join(_o)


def m1209(c, V):
    # {% set selected_temperatura_esterna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_esterna_entity = c.states(c.N('input_select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') not in ['Aggiorna Elenco Entità Temperatura Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1210(c, V):
    # {% set selected_temperatura_esterna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_esterna_entity = c.states(c.N('input_select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_temperatura_esterna_entity, 'selected_temperatura_esterna_entity') in ['Aggiorna Elenco Entità Temperatura Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1211(c, V):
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


def m1212(c, V):
    # {{ states('input_text.vmc_master_last_temp_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))))
    return ''.join(_o)


def m1213(c, V):
    # {% set last_temperatura_interna_entity = states('input_text.vmc_master_last_temp_intern...
    v_last_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_interna_entity = c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1214(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_temp_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Interna'))) > 0))))
    return ''.join(_o)


def m1215(c, V):
    # {% set last_temperatura_interna_entity = states('input_text.vmc_master_last_temp_intern...
    v_last_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_temperatura_interna_entity = c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_temp_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Temperatura Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_temperatura_interna_entity, 'last_temperatura_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1216(c, V):
    # {{ states('input_select.vmc_master_selected_temp_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_temp_internal_entity'))))
    return ''.join(_o)


def m1217(c, V):
    # {% set selected_temperatura_interna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_interna_entity = c.states(c.N('input_select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') not in ['Aggiorna Elenco Entità Temperatura Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1218(c, V):
    # {% set selected_temperatura_interna_entity = states('input_select.vmc_master_selected_t...
    v_selected_temperatura_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_temperatura_interna_entity = c.states(c.N('input_select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_temp_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_temperatura_interna_entity, 'selected_temperatura_interna_entity') in ['Aggiorna Elenco Entità Temperatura Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1219(c, V):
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


def m1220(c, V):
    # {{ states('input_text.vmc_master_last_humidity_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))))
    return ''.join(_o)


def m1221(c, V):
    # {% set last_umidita_esterna_entity = states('input_text.vmc_master_last_humidity_extern...
    v_last_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_esterna_entity = c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1222(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_humidity_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Esterna'))) > 0))))
    return ''.join(_o)


def m1223(c, V):
    # {% set last_umidita_esterna_entity = states('input_text.vmc_master_last_humidity_extern...
    v_last_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_esterna_entity = c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_humidity_external_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Esterna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_umidita_esterna_entity, 'last_umidita_esterna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1224(c, V):
    # {{ states('input_select.vmc_master_selected_humidity_external_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_humidity_external_entity'))))
    return ''.join(_o)


def m1225(c, V):
    # {% set selected_umidita_esterna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_esterna_entity = c.states(c.N('input_select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') not in ['Aggiorna Elenco Entità Umidità Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1226(c, V):
    # {% set selected_umidita_esterna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_esterna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_esterna_entity = c.states(c.N('input_select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_external_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_umidita_esterna_entity, 'selected_umidita_esterna_entity') in ['Aggiorna Elenco Entità Umidità Esterna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1227(c, V):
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


def m1228(c, V):
    # {{ states('input_text.vmc_master_last_humidity_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))))
    return ''.join(_o)


def m1229(c, V):
    # {% set last_umidita_interna_entity = states('input_text.vmc_master_last_humidity_intern...
    v_last_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_interna_entity = c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1230(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_humidity_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Interna'))) > 0))))
    return ''.join(_o)


def m1231(c, V):
    # {% set last_umidita_interna_entity = states('input_text.vmc_master_last_humidity_intern...
    v_last_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_umidita_interna_entity = c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_humidity_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità Umidità Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_umidita_interna_entity, 'last_umidita_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1232(c, V):
    # {{ states('input_select.vmc_master_selected_humidity_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity'))))
    return ''.join(_o)


def m1233(c, V):
    # {% set selected_umidita_interna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_interna_entity = c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') not in ['Aggiorna Elenco Entità Umidità Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1234(c, V):
    # {% set selected_umidita_interna_entity = states('input_select.vmc_master_selected_humid...
    v_selected_umidita_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_umidita_interna_entity = c.states(c.N('input_select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_humidity_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_umidita_interna_entity, 'selected_umidita_interna_entity') in ['Aggiorna Elenco Entità Umidità Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1235(c, V):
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


def m1236(c, V):
    # {{ states('input_text.vmc_master_last_co2_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))))
    return ''.join(_o)


def m1237(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1238(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))) > 0))))
    return ''.join(_o)


def m1239(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1240(c, V):
    # {{ states('input_select.vmc_master_selected_co2_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_co2_internal_entity'))))
    return ''.join(_o)


def m1241(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('input_select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1242(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('input_select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1243(c, V):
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


def m1244(c, V):
    # {{ states('input_text.vmc_master_last_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_notification_device'))))
    return ''.join(_o)


def m1245(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_notification_device, 'last_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_notification_device, 'last_notification_device') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1246(c, V):
    # {{ state_attr('input_select.vmc_master_selected_notification_device', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))) > 0)))
    return ''.join(_o)


def m1247(c, V):
    # {{ not (senza_avvisi | default(false)) }}
    _o = []
    _o.append(J.testo((not J.f_default(V['senza_avvisi'], False))))
    return ''.join(_o)


def m1248(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_notification_device, 'last_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_notification_device, 'last_notification_device') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1249(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_notification_device'))))
    return ''.join(_o)


def m1250(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('input_select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_notification_device, 'selected_notification_device') not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1251(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('input_select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_notification_device, 'selected_notification_device') in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1252(c, V):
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


def m1253(c, V):
    # {{ states('input_text.vmc_master_last_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_media_player_entity'))))
    return ''.join(_o)


def m1254(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_mp, 'last_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_mp, 'last_mp') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1255(c, V):
    # {{ state_attr('input_select.vmc_master_selected_media_player_entity', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))) > 0)))
    return ''.join(_o)


def m1256(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('input_select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))
    _o.extend(('\n', J.testo(((((J.leggi(v_last_mp, 'last_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_mp, 'last_mp') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('input_boolean.vmc_master_notifica_audio')) == 'on')))))
    return ''.join(_o)


def m1257(c, V):
    # {{ states('input_select.vmc_master_selected_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_select.vmc_master_selected_media_player_entity'))))
    return ''.join(_o)


def m1258(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('input_select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_mp, 'selected_mp') not in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1259(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('input_select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('input_select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_mp, 'selected_mp') in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1260(c, V):
    # notify.mobile_app_{{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.extend(('notify.mobile_app_', J.testo(c.states(c.N('input_select.vmc_master_selected_notification_device')))))
    return ''.join(_o)


def m1261(c, V):
    # VMC {{ states('sensor.vmc_master_nome_status') }}
    _o = []
    _o.extend(('VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status')))))
    return ''.join(_o)


def m1262(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_external_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1263(c, V):
    # {% set device = states('input_select.vmc_master_selected_notification_device') %} {% se...
    v_device = v_invalid_device = J.MANCANTE
    _o = []
    v_device = c.states(c.N('input_select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_invalid_device = ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.extend((' ', J.testo((J.leggi(v_device, 'device') not in J.leggi(v_invalid_device, 'invalid_device')))))
    return ''.join(_o)


def m1264(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_internal_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1265(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_external_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1266(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_internal_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)
