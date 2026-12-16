"""Modelli Jinja del package, tradotti in Python (parte 5 di 11).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0449(c, V):
    # {{ states('binary_sensor.vmc_master_black_out_rilevato') != 'on' and states('input_bool...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('binary_sensor.vmc_master_black_out_rilevato')) != 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0450(c, V):
    # {{ states('input_text.vmc_master_comando_non_eseguito') in ['', 'unknown', 'unavailable...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_text.vmc_master_comando_non_eseguito')) in ['', 'unknown', 'unavailable']) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')) != 'on'))))
    return ''.join(_o)


def m0451(c, V):
    # {{ (states('sensor.vmc_master_status_ventola_memorizzata').split(',') + ['', ''])[1] | ...
    _o = []
    _o.append(J.testo(J.f_int(J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',') + ['', '']), 1), (-1))))
    return ''.join(_o)


def m0452(c, V):
    # {{ ((state_attr('sensor.vmc_master_status_ventola_memorizzata', 'lettura_prima_dell_int...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo(J.f_string((c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'lettura_prima_dell_interruzione') or '')), 'split'), '|')))
    return ''.join(_o)


def m0453(c, V):
    # {{ prima[0] | int(-1) if prima | length == 2 and prima[0] in ['00000', '00001', '00002'...
    _o = []
    _o.append(J.testo((J.f_int(J.elemento(V['prima'], 0), (-1)) if ((J.f_length(V['prima']) == 2) and (J.elemento(V['prima'], 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) else (-1))))
    return ''.join(_o)


def m0454(c, V):
    # {{ prima[1] | float(0) if prima | length == 2 else 0 }}
    _o = []
    _o.append(J.testo((J.f_float(J.elemento(V['prima'], 1), 0) if (J.f_length(V['prima']) == 2) else 0)))
    return ''.join(_o)


def m0455(c, V):
    # {{ (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0', ''])[:3...
    _o = []
    _o.append(J.testo(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))))
    return ''.join(_o)


def m0456(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra',...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0457(c, V):
    # {{ trigger.to_state is not none and is_state(trigger.entity_id, trigger.to_state.state) }}
    _o = []
    _o.append(J.testo(((not J.t_none(J.attributo(V['trigger'], 'to_state'))) and c.is_state(J.attributo(V['trigger'], 'entity_id'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'state')))))
    return ''.join(_o)


def m0458(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzione_finestra_prossime_letture', ]) | selectat...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzione_finestra_prossime_letture')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0459(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0460(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzione_finestra_tempi_attesa', ]) | selectattr('...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzione_finestra_tempi_attesa')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0461(c, V):
    # {{ trigger.platform == 'homeassistant' or is_state('input_boolean.vmc_master_attese_ini...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'platform') == 'homeassistant') or c.is_state(c.N('input_boolean.vmc_master_attese_inizializzate'), 'off'))))
    return ''.join(_o)


def m0462(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_trigger = V.get('trigger', J.MANCANTE)
    v_scelta = v_c = v_r = v_ns = v_evento = v_avvio = v_umidita_da_0 = v_codici_allerta = v_tasto_nello_stesso_decimo = v_letta = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_r = J.f_list(J.f_map((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ns = J.namespace(i=(-1), ts=0)
    for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_c, 'c'), J.Indefinito):
        if (v_t_1 > J.attributo(J.leggi(v_ns, 'ns'), 'ts')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', v_t_1)
    v_trigger = (J.leggi(v_trigger, 'trigger') if J.t_defined(J.leggi(v_trigger, 'trigger')) else {})
    v_evento = (J.f_string(J.attributo(J.leggi(v_trigger, 'trigger'), 'id')) if J.t_defined(J.attributo(J.leggi(v_trigger, 'trigger'), 'id')) else '')
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_umidita_da_0 = (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') or ((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))))
    v_codici_allerta = (['00001'] if (J.leggi(v_evento, 'evento') == 'delta_temp_OFF') else (['00000'] if (J.leggi(v_evento, 'evento') in ['Rip. Vel. 0 No PdR -> Spia PdR Velocità 0 OFF', 'Rip. Vel. 1 No PdR', 'Rip. Vel. 2 No PdR', 'Rip. Vel. 3 No PdR', 'Rip. Vel. 4 No PdR', 'Rip. Notturno No PdR', 'Rip. Iperventilazione No PdR', 'Rip. Free Cool./Heat. No PdR']) else (['00000', '00001'] if (J.leggi(v_evento, 'evento') in ['Rip. Vel. 1 No PdR se Spia Inquinanti ON', 'Rip. Vel. 2 No PdR se Spia Inquinanti ON', 'Rip. Vel. 3 No PdR  se Spia Inquinanti ON', 'Rip. Vel. 4 No PdR se Spia Inquinanti ON', 'Rip. Notturno No PdR se Spia Inquinanti ON', 'Rip. Iperventilazione No PdR se Spia Inquinanti ON', 'Rip. Free Cool./Heat. No PdR se Spia Inquinanti ON']) else ((['00007', '00001'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.chiama(J.attributo({'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006'}, 'get'), J.leggi(v_avvio, 'avvio'), '')]) if ((J.leggi(v_evento, 'evento') == 'spia_umidita_off') and J.leggi(v_umidita_da_0, 'umidita_da_0')) else []))))
    v_tasto_nello_stesso_decimo = ((((J.f_length(J.leggi(v_codici_allerta, 'codici_allerta')) > 0) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) in J.leggi(v_codici_allerta, 'codici_allerta'))) and (J.f_round((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.f_round(J.as_timestamp(c.now()), 1)), 1) == 0))
    if ((((J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda') and (not J.leggi(v_tasto_nello_stesso_decimo, 'tasto_nello_stesso_decimo'))) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'ts')) or ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.f_round((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) == 0)))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_scelta, 'scelta'), 0)))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0))
    v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
    _o.append(J.testo(((((((J.attributo(V['repeat'], 'index') <= 6) and (J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0)) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) != J.leggi(v_letta, 'letta'))) and (J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) < J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) and ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) < 12)) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line'))))
    return ''.join(_o)


def m0463(c, V):
    # {{ trigger.platform == 'template' and trigger.for is not none and states('sensor.vmc_ma...
    _o = []
    _o.append(J.testo(((((J.attributo(V['trigger'], 'platform') == 'template') and (not J.t_none(J.attributo(V['trigger'], 'for')))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', '']))))
    return ''.join(_o)
