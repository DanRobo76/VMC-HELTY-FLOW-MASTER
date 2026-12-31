"""Modelli Jinja del package, tradotti in Python (parte 6 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0528(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_trigger = V.get('trigger', J.MANCANTE)
    v_scelta = v_c = v_r = v_ns = v_evento = v_avvio = v_umidita_da_0 = v_codici_allerta = v_tasto_nello_stesso_decimo = v_zero_all_avvio = v_ora_scadere = v_letta_prima = v_codici_imposti = v_codici_fine = v_tasto_dopo_lo_scadere = v_letta = v_memoria_della_scelta = v_scelta_letta_dopo_il_comando = v_nv = v_eseguito_senza_cambio = v_spente = v_nr = v_ripristino_confermato = v_codici_avvio = v_tasto_avvio_al_riavvio = v_lat = v_latenza_nota = v_tasto_gia_superato = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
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
    v_zero_all_avvio = (((((J.leggi(v_evento, 'evento') in ['inquinanti_co2_voc_on', 'spia_umidita_on']) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_abs((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(c.oggetto(c.N('input_text.vmc_master_ultima_scelta_utente')), 'last_changed'), 0))) < 0.05))
    v_ora_scadere = (J.f_float(V['qc5_ora_dello_scadere'], 0) if J.t_defined(V['qc5_ora_dello_scadere']) else 0)
    v_letta_prima = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
    v_codici_imposti = (['00001'] if (J.leggi(v_evento, 'evento') in ['delta_temp_ON', 'spia_velocita_0_delta_temp', 'spia_velocita_1_delta_temp', 'spia_velocita_2_delta_temp', 'spia_velocita_3_delta_temp', 'spia_velocita_4_delta_temp', 'spia_velocita_notturna_delta_temp', 'spia_velocita_iperventilazione_delta_temp', 'spia_velocita_Free Cooling_delta_temp']) else (['00000'] if (J.leggi(v_evento, 'evento') in ['PdR Avvio -> Imposta Velocità 0', 'PdR Vel. 1-> Imposta Velocità 0', 'PdR Vel. 2-> Imposta Velocità 0', 'PdR Vel. 3-> Imposta Velocità 0', 'PdR Vel. 4-> Imposta Velocità 0', 'PdR Notturna -> Imposta Velocità 0', 'PdR Free-Cooling -> Imposta Velocità 0', 'PdR Iperventilazione -> Imposta Velocità 0']) else (['00001'] if ((J.leggi(v_evento, 'evento') == 'inquinanti_co2_voc_on') and (J.leggi(v_letta_prima, 'letta_prima') == '00000')) else ((['00007', '00001'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.chiama(J.attributo({'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006'}, 'get'), J.leggi(v_avvio, 'avvio'), '')]) if ((J.leggi(v_evento, 'evento') == 'spia_umidita_on') and (J.leggi(v_letta_prima, 'letta_prima') == '00000')) else []))))
    v_codici_fine = (J.leggi(v_codici_allerta, 'codici_allerta') if (J.leggi(v_codici_allerta, 'codici_allerta') != ['00000', '00001']) else [])
    v_tasto_dopo_lo_scadere = (((J.leggi(v_ora_scadere, 'ora_scadere') > 0) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.leggi(v_ora_scadere, 'ora_scadere')) or ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) >= J.leggi(v_ora_scadere, 'ora_scadere')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) in J.leggi(v_codici_fine, 'codici_fine')))))
    if J.leggi(v_tasto_dopo_lo_scadere, 'tasto_dopo_lo_scadere'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', (-1))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', 0)
        for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_c, 'c'), J.Indefinito):
            if (J.leggi(v_ora_scadere, 'ora_scadere') >= v_t_1 > J.attributo(J.leggi(v_ns, 'ns'), 'ts')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', v_t_1)
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if (((J.f_length(J.leggi(v_x_1, 'x')) == 2) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '1', '2', '3', '4', '5', '6', '7'])) and (J.leggi(v_ora_scadere, 'ora_scadere') >= J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'ts'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))
    if ((((((not J.leggi(v_tasto_dopo_lo_scadere, 'tasto_dopo_lo_scadere')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (not J.leggi(v_tasto_nello_stesso_decimo, 'tasto_nello_stesso_decimo'))) and (not J.leggi(v_zero_all_avvio, 'zero_all_avvio'))) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'ts')) or ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.f_round((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) == 0)))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_scelta, 'scelta'), 0)))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0))
    v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
    v_memoria_della_scelta = ((((J.attributo(J.leggi(v_ns, 'ns'), 'i') == 1) and (J.leggi(v_evento, 'evento') in ['spia_velocita_0_delta_temp', 'spia_velocita_1_delta_temp', 'spia_velocita_2_delta_temp', 'spia_velocita_3_delta_temp', 'spia_velocita_4_delta_temp', 'spia_velocita_notturna_delta_temp', 'spia_velocita_iperventilazione_delta_temp', 'spia_velocita_Free Cooling_delta_temp'])) or ((J.attributo(J.leggi(v_ns, 'ns'), 'i') == 0) and (J.leggi(v_evento, 'evento') in ['PdR Vel. 1-> Imposta Velocità 0', 'PdR Vel. 2-> Imposta Velocità 0', 'PdR Vel. 3-> Imposta Velocità 0', 'PdR Vel. 4-> Imposta Velocità 0', 'PdR Notturna -> Imposta Velocità 0', 'PdR Free-Cooling -> Imposta Velocità 0', 'PdR Iperventilazione -> Imposta Velocità 0']))) or ((J.leggi(v_letta, 'letta') != '00000') and (J.leggi(v_evento, 'evento') in ['umidita_velocita_1', 'umidita_velocita_2', 'umidita_velocita_3', 'umidita_velocita_4', 'umidita_velocita_notturna', 'umidita_velocita_iperventilazione', 'umidita_velocita_free_cooling'])))
    v_scelta_letta_dopo_il_comando = (((J.leggi(v_memoria_della_scelta, 'memoria_della_scelta') and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'lettura')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == J.leggi(v_letta, 'letta'))) and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'ts')))
    v_nv = J.namespace(in_viaggio=False, non_in_dubbio=False)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == J.f_string(J.attributo(J.leggi(v_ns, 'ns'), 'i')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) < 0.05)):
            J.imposta_ns(J.leggi(v_nv, 'nv'), 'in_viaggio', True)
            J.imposta_ns(J.leggi(v_nv, 'nv'), 'non_in_dubbio', (J.attributo(J.leggi(v_nv, 'nv'), 'non_in_dubbio') or (J.f_length(J.leggi(v_x_1, 'x')) == 2)))
    v_eseguito_senza_cambio = (((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (not J.attributo(J.leggi(v_nv, 'nv'), 'in_viaggio'))) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_text.vmc_master_comandi_in_viaggio')), 'last_changed'), 0) > (J.attributo(J.leggi(v_ns, 'ns'), 'ts') + 0.05))) and (J.attributo(J.leggi(v_ns, 'ns'), 'ts') < J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_letta, 'letta')))))
    v_spente = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')), 'last_changed'), 0)])
    v_nr = J.namespace(prima=0, altra=False)
    for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
        if ((v_t_1 < J.attributo(J.leggi(v_ns, 'ns'), 'ts')) and (v_t_1 > J.attributo(J.leggi(v_nr, 'nr'), 'prima'))):
            J.imposta_ns(J.leggi(v_nr, 'nr'), 'prima', v_t_1)
        if ((J.attributo(v_loop_1, 'index0') != J.attributo(J.leggi(v_ns, 'ns'), 'i')) and (J.attributo(J.leggi(v_ns, 'ns'), 'ts') < v_t_1 <= (J.leggi(v_spente, 'spente') + 0.05))):
            J.imposta_ns(J.leggi(v_nr, 'nr'), 'altra', True)
    v_ripristino_confermato = (((((((((((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 'off')) and ((-0.05) <= (J.leggi(v_spente, 'spente') - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) <= 4.15)) and (J.attributo(J.leggi(v_nr, 'nr'), 'prima') > 0)) and (J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) == J.attributo(J.leggi(v_nr, 'nr'), 'prima'))) and (not J.attributo(J.leggi(v_nr, 'nr'), 'altra'))) and ((J.leggi(v_spente, 'spente') + 0.05) < J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_letta, 'letta')))))
    v_codici_avvio = (['00007', '00001'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.chiama(J.attributo({'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006'}, 'get'), J.leggi(v_avvio, 'avvio'), '')])
    v_tasto_avvio_al_riavvio = ((((((J.leggi(v_evento, 'evento') == 'umidita_velocita_0') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) in J.leggi(v_codici_avvio, 'codici_avvio'))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) < 0.05))
    v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
    v_latenza_nota = ((-1) if J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't') else J.f_float(J.leggi(v_lat, 'lat'), (-1)))
    v_tasto_gia_superato = (((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.f_abs((J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) >= 0.05)) and (J.leggi(v_latenza_nota, 'latenza_nota') >= 0)) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) != J.leggi(v_letta, 'letta'))) and (J.f_round((J.f_round(J.as_timestamp(c.now()), 1) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) >= J.f_round(J.f_max([(J.leggi(v_latenza_nota, 'latenza_nota') + 1), 8]), 1))) and (J.f_round((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) >= J.f_round((J.leggi(v_latenza_nota, 'latenza_nota') + 1), 1)))
    _o.append(J.testo((((((((((((J.attributo(V['repeat'], 'index') <= 6) and (J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0)) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) != J.leggi(v_letta, 'letta'))) and ((J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) < J.attributo(J.leggi(v_ns, 'ns'), 'ts')) or (J.attributo(J.leggi(v_nv, 'nv'), 'non_in_dubbio') and ((J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) >= 0.05)))) and (not J.leggi(v_eseguito_senza_cambio, 'eseguito_senza_cambio'))) and (not J.leggi(v_ripristino_confermato, 'ripristino_confermato'))) and ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) < 12)) and (not J.leggi(v_scelta_letta_dopo_il_comando, 'scelta_letta_dopo_il_comando'))) and (not J.leggi(v_tasto_avvio_al_riavvio, 'tasto_avvio_al_riavvio'))) and (not J.leggi(v_tasto_gia_superato, 'tasto_gia_superato'))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line'))))
    return ''.join(_o)


def m0529(c, V):
    # {%- set v = (qc5_velocita_allo_scadere | string) if qc5_velocita_allo_scadere is define...
    v_evento = V.get('evento', J.MANCANTE)
    v_ora_scadere = V.get('ora_scadere', J.MANCANTE)
    v_scelta = V.get('scelta', J.MANCANTE)
    v_letta = V.get('letta', J.MANCANTE)
    v_avvio = V.get('avvio', J.MANCANTE)
    v_codici_avvio = V.get('codici_avvio', J.MANCANTE)
    v_imposti = V.get('imposti', J.MANCANTE)
    v_r = V.get('r', J.MANCANTE)
    v_dopo_lo_scadere = V.get('dopo_lo_scadere', J.MANCANTE)
    v_p = V.get('p', J.MANCANTE)
    v_zero_con_tasto_in_viaggio = V.get('zero_con_tasto_in_viaggio', J.MANCANTE)
    v_mai_letto = V.get('mai_letto', J.MANCANTE)
    v_v = J.MANCANTE
    _o = []
    v_v = (J.f_string(V['qc5_velocita_allo_scadere']) if J.t_defined(V['qc5_velocita_allo_scadere']) else '')
    if (J.leggi(v_v, 'v') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']):
        v_evento = J.f_string(J.attributo(V['trigger'], 'id'))
        v_ora_scadere = J.f_float(V['qc5_ora_dello_scadere'], 0)
        v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
        v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
        v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
        v_codici_avvio = (['00007', '00001'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.chiama(J.attributo({'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006'}, 'get'), J.leggi(v_avvio, 'avvio'), '')])
        v_imposti = (['00001'] if (J.leggi(v_evento, 'evento') == 'delta_temp_ON') else (['00000'] if (J.leggi(v_evento, 'evento') == 'PdR Avvio -> Imposta Velocità 0') else (['00001'] if ((J.leggi(v_evento, 'evento') == 'inquinanti_co2_voc_on') and (J.leggi(v_v, 'v') == '00000')) else (J.leggi(v_codici_avvio, 'codici_avvio') if ((J.leggi(v_evento, 'evento') == 'spia_umidita_on') and (J.leggi(v_v, 'v') == '00000')) else []))))
        v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
        v_r = (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0'])
        v_dopo_lo_scadere = ((((J.leggi(v_ora_scadere, 'ora_scadere') > 0) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) in ['scheda', 'lettura'])) and (J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.leggi(v_ora_scadere, 'ora_scadere'))) and ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) in J.leggi(v_imposti, 'imposti')) or (((J.leggi(v_evento, 'evento') == 'spia_umidita_on') and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000')) and (J.leggi(v_v, 'v') != '00000'))))
        v_p = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
        v_zero_con_tasto_in_viaggio = (((((((((J.leggi(v_evento, 'evento') in ['inquinanti_co2_voc_on', 'spia_umidita_on']) and (J.leggi(v_v, 'v') != '00000')) and (J.leggi(v_letta, 'letta') == '00000')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000')) and (J.f_round((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.leggi(v_ora_scadere, 'ora_scadere')), 1) == 0)) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) == J.leggi(v_v, 'v'))) and (0 < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_ora_scadere, 'ora_scadere')))
        v_mai_letto = (((((((J.leggi(v_ora_scadere, 'ora_scadere') > 0) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == J.leggi(v_v, 'v'))) and (0 < J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) <= J.leggi(v_ora_scadere, 'ora_scadere'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_v, 'v'))), 0) < J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0))) and (J.leggi(v_letta, 'letta') == J.f_string(V['qc5_letta_allo_scadere']))) and (J.leggi(v_letta, 'letta') in J.leggi(v_imposti, 'imposti')))
        _o.append(J.testo((J.elemento(['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling'], J.f_int(J.leggi(v_v, 'v'))) if (((J.leggi(v_dopo_lo_scadere, 'dopo_lo_scadere') or J.leggi(v_mai_letto, 'mai_letto')) or J.leggi(v_zero_con_tasto_in_viaggio, 'zero_con_tasto_in_viaggio')) and (J.leggi(v_v, 'v') != J.leggi(v_letta, 'letta'))) else '')))
    return ''.join(_o)


def m0530(c, V):
    # {{ trigger.platform == 'template' and trigger.for is not none and not (trigger.id == 'u...
    _o = []
    _o.append(J.testo((((((J.attributo(V['trigger'], 'platform') == 'template') and (not J.t_none(J.attributo(V['trigger'], 'for')))) and (not ((J.attributo(V['trigger'], 'id') == 'umidita_off_con_inquinanti_partenza_velocita_0') and (not (((((((((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on')))))) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', '']))))
    return ''.join(_o)


def m0531(c, V):
    # {%- set e = states('input_text.vmc_master_evento_allo_scadere').split('|') -%}{{ qc5_or...
    v_e = J.MANCANTE
    _o = []
    v_e = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_evento_allo_scadere')), 'split'), '|')
    _o.extend((J.testo(J.f_float(V['qc5_ora_dello_scadere'], 0)), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 2)), '|', J.testo(J.f_default(J.attributo(V['trigger'], 'id'), '')), J.testo((J.concat('|', J.elemento(J.leggi(v_e, 'e'), 3), '|', J.elemento(J.leggi(v_e, 'e'), 4)) if (J.f_length(J.leggi(v_e, 'e')) >= 5) else ''))))
    return ''.join(_o)


def m0532(c, V):
    # {{ qc5_ora_dello_scadere is defined and qc5_ora_dello_scadere | float(0) > 0 }}
    _o = []
    _o.append(J.testo((J.t_defined(V['qc5_ora_dello_scadere']) and (J.f_float(V['qc5_ora_dello_scadere'], 0) > 0))))
    return ''.join(_o)
