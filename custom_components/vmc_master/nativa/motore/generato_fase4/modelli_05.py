"""Modelli Jinja del package, tradotti in Python (parte 5 di 12).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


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
    v_avvio = c.states(c.N('select.vmc_master_speed_umidita'))
    v_umidita_da_0 = (c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on') or ((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))))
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
