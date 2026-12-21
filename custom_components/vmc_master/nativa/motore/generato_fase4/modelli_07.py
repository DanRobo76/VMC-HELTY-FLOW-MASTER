"""Modelli Jinja del package, tradotti in Python (parte 7 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m0482(c, V):
    # {%- set qd7 = 'A' -%} {%- set s = states('input_text.vmc_master_ultima_scelta_utente')....
    v_qd7 = v_s = v_fc = v_fh = v_sospesa_da = v_attesa = J.MANCANTE
    _o = []
    v_qd7 = 'A'
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_fc = c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on')
    v_fh = c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')
    v_sospesa_da = J.f_max([(J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')), 'last_changed'), 0) if J.leggi(v_fc, 'fc') else 0), (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')), 'last_changed'), 0) if J.leggi(v_fh, 'fh') else 0)])
    v_attesa = (J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_avvio')), 8) if (J.attributo(V['trigger'], 'id') == 'inquinanti_co2_voc_on') else J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_avvio')), 28))
    _o.append(J.testo((((((((((((J.leggi(v_fc, 'fc') or J.leggi(v_fh, 'fh')) and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.leggi(v_sospesa_da, 'sospesa_da'))) and ((J.leggi(v_qd7, 'qd7') == 'A') or (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) < (J.as_timestamp(c.now()) - J.leggi(v_attesa, 'attesa'))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and ((J.attributo(V['trigger'], 'id') == 'inquinanti_co2_voc_on') or (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0'))) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and (((J.attributo(V['trigger'], 'id') == 'spia_umidita_on') or (c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 0')) or (not (c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'), 'on') or (c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) == 'Free Cool./Heat.'))))))))
    return ''.join(_o)


def m0483(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = v_ts = v_fine = v_r = v_c = v_ns = v_ru = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_fine = J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed'), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(i=(-1), t=0, da=J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0))
    for v_m_1 in [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'))]:
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
    if ((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or ((V['qc2'] == 'A') and (J.leggi(v_ts, 'ts') > J.attributo(J.leggi(v_ns, 'ns'), 'da'))))) and (J.f_length(J.leggi(v_r, 'r')) == 8)):
        for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
            if (((J.attributo(v_loop_1, 'index0') != 1) and ((J.leggi(v_ts, 'ts') >= J.f_float(v_t_1, 0)) or (J.f_float(v_t_1, 0) < J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0)))) and (J.f_float(v_t_1, 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_t_1, 0))
        for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else []), J.Indefinito):
            if (((J.attributo(v_loop_1, 'index0') != 1) and (J.leggi(v_ts, 'ts') > J.f_float(v_t_1, 0) >= J.leggi(v_fine, 'fine'))) and (J.f_float(v_t_1, 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_t_1, 0))
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if (((J.f_length(J.leggi(v_x_1, 'x')) == 2) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '2', '3', '4', '5', '6', '7'])) and (J.leggi(v_ts, 'ts') > J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))
    v_ru = J.namespace(t=0)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if (J.leggi(v_ts, 'ts') >= J.f_float(v_x_1, 0) > J.attributo(J.leggi(v_ru, 'ru'), 't')):
            J.imposta_ns(J.leggi(v_ru, 'ru'), 't', J.f_float(v_x_1, 0))
    if ((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') < 0) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.elemento(J.leggi(v_s, 's'), 0) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or (0 < J.attributo(J.leggi(v_ns, 'ns'), 'da') < J.leggi(v_ts, 'ts')))) and ((J.f_length(J.leggi(v_r, 'r')) != 8) or ((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) < J.leggi(v_ts, 'ts')) and (not (0 < J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) == J.attributo(J.leggi(v_ru, 'ru'), 't')))))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_s, 's'), 0)))
    _o.append(J.testo((J.attributo(J.leggi(v_ns, 'ns'), 'i') if (J.attributo(J.leggi(v_ns, 'ns'), 'i') not in [(-1), 1]) else (-1))))
    return ''.join(_o)


def m0484(c, V):
    # {{ scelta_prima_della_velocita_1 | int(-1) == 0 and (is_state('input_boolean.vmc_master...
    _o = []
    _o.append(J.testo(((J.f_int(V['scelta_prima_della_velocita_1'], (-1)) == 0) and (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m0485(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ ['0', '1', '2', '3', '4', 'iperventilazi...
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_int(V['scelta_prima_della_velocita_1'])), '_delta_temp_verifica_soglia_valore')))
    return ''.join(_o)


def m0486(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore', 'inpu...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], J.f_int(V['scelta_prima_della_velocita_1'])), '_delta_temp_verifica_soglia_valore')), ',')))
    return ''.join(_o)


def m0487(c, V):
    # {{ scelta_prima_della_velocita_1 | int(-1) >= 0 }}
    _o = []
    _o.append(J.testo((J.f_int(V['scelta_prima_della_velocita_1'], (-1)) >= 0)))
    return ''.join(_o)


def m0488(c, V):
    # {%- set chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling...
    v_allerta = V.get('allerta', J.MANCANTE)
    v_fine = V.get('fine', J.MANCANTE)
    v_memorie = V.get('memorie', J.MANCANTE)
    v_chiavi = v_nomi = v_codici = v_avvio = v_evento = v_lettura = v_s = v_ts = v_ripresa_free = v_r = v_c = v_ns = v_da_zero = v_tenuta = v_ru = J.MANCANTE
    _o = []
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_codici = {'Velocità 0': '00000', 'Velocità 1': '00001', 'Velocità 2': '00002', 'Velocità 3': '00003', 'Velocità 4': '00004', 'Iperventilazione': '00005', 'Notturna': '00006', 'Free Cooling': '00007'}
    v_avvio = c.states(c.N('select.vmc_master_speed_umidita'))
    v_evento = J.attributo(V['trigger'], 'id')
    if (J.leggi(v_evento, 'evento') == 'spia_umidita_off'):
        v_allerta = ((['Free Cooling', 'Velocità 1'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.leggi(v_avvio, 'avvio')]) if (c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on') or ((J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)))) else [])
        v_fine = J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita')), 'last_changed'), 0)
        v_memorie = [c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'))]
    else:
        v_allerta = ['Velocità 0']
        v_fine = J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')), 'last_changed'), 0)
        v_memorie = [c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_ripresa_free = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')), 'last_changed'), 0)])
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    if (((((((J.leggi(v_evento, 'evento') == 'spia_umidita_off') and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) and (J.leggi(v_ripresa_free, 'ripresa_free') > J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0))) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), 7), 0) >= J.leggi(v_ripresa_free, 'ripresa_free'))) and (J.leggi(v_ts, 'ts') > J.leggi(v_ripresa_free, 'ripresa_free'))):
        v_allerta = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(i=(-1), t=0, nome='', da=0, mem=(-1))
    for v_m_1, v_loop_1 in J.LoopContext(J.leggi(v_memorie, 'memorie'), J.Indefinito):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'mem', J.attributo(v_loop_1, 'index0'))
    if ((((J.leggi(v_lettura, 'lettura') in J.leggi(v_allerta, 'allerta')) and (J.elemento(J.leggi(v_s, 's'), 0) == J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.leggi(v_lettura, 'lettura'), ''))) and ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or (((V['qc2'] == 'A') and (J.leggi(v_evento, 'evento') == 'spia_umidita_off')) and (J.leggi(v_ts, 'ts') > J.attributo(J.leggi(v_ns, 'ns'), 'da') > 0)))) and (J.f_length(J.leggi(v_r, 'r')) == 8)):
        for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
            if (((J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')) not in J.leggi(v_allerta, 'allerta')) and ((J.leggi(v_ts, 'ts') >= J.f_float(v_t_1, 0)) or (J.f_float(v_t_1, 0) < J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_codici, 'codici'), J.leggi(v_lettura, 'lettura')))), 0)))) and (J.f_float(v_t_1, 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_t_1, 0))
        for v_t_1, v_loop_1 in J.LoopContext((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else []), J.Indefinito):
            if (((J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')) not in J.leggi(v_allerta, 'allerta')) and (J.leggi(v_ts, 'ts') > J.f_float(v_t_1, 0) >= J.leggi(v_fine, 'fine'))) and (J.f_float(v_t_1, 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_t_1, 0))
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if ((((J.f_length(J.leggi(v_x_1, 'x')) == 2) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '1', '2', '3', '4', '5', '6', '7'])) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))) not in J.leggi(v_allerta, 'allerta'))) and (J.leggi(v_ts, 'ts') > J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 't'), J.attributo(J.leggi(v_ns, 'ns'), 'da')]))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))
        if (((J.attributo(J.leggi(v_ns, 'ns'), 'i') < 0) and (J.leggi(v_evento, 'evento') == 'spia_umidita_off')) and (J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine'))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(J.leggi(v_ns, 'ns'), 'mem'))
        if ((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) not in J.leggi(v_allerta, 'allerta'))) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) != 'Velocità 0')) and (not ((J.leggi(v_evento, 'evento') != 'spia_umidita_off') and c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), J.elemento(J.leggi(v_chiavi, 'chiavi'), J.attributo(J.leggi(v_ns, 'ns'), 'i')), '_un_solo_avvio'), 'on')))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'nome', J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(J.leggi(v_ns, 'ns'), 'i')))
    v_da_zero = (((J.leggi(v_evento, 'evento') == 'spia_umidita_off') and (J.attributo(J.leggi(v_ns, 'ns'), 'mem') == 0)) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off'))
    v_tenuta = ([J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(J.leggi(v_ns, 'ns'), 'mem'))] if (((J.leggi(v_evento, 'evento') == 'spia_umidita_off') and (J.attributo(J.leggi(v_ns, 'ns'), 'mem') >= 0)) and (not J.leggi(v_da_zero, 'da_zero'))) else J.leggi(v_allerta, 'allerta'))
    v_ru = J.namespace(t=0)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if (J.leggi(v_ts, 'ts') >= J.f_float(v_x_1, 0) > J.attributo(J.leggi(v_ru, 'ru'), 't')):
            J.imposta_ns(J.leggi(v_ru, 'ru'), 't', J.f_float(v_x_1, 0))
    if (((((((((J.attributo(J.leggi(v_ns, 'ns'), 'nome') == '') and (J.leggi(v_lettura, 'lettura') in J.leggi(v_tenuta, 'tenuta'))) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.elemento(J.leggi(v_s, 's'), 0) in (['00001', '00002', '00003', '00004', '00005', '00006', '00007'] if J.leggi(v_da_zero, 'da_zero') else ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']))) and ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or (0 < J.attributo(J.leggi(v_ns, 'ns'), 'da') < J.leggi(v_ts, 'ts')))) and ((J.f_length(J.leggi(v_r, 'r')) != 8) or ((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) < J.leggi(v_ts, 'ts')) and (not (0 < J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) == J.attributo(J.leggi(v_ru, 'ru'), 't')))))) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) not in J.leggi(v_tenuta, 'tenuta'))) and (not ((J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) in J.leggi(v_allerta, 'allerta')) and ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or (J.leggi(v_tenuta, 'tenuta') == ['Velocità 0']))))) and (not ((J.leggi(v_evento, 'evento') != 'spia_umidita_off') and c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), '_un_solo_avvio'), 'on')))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'nome', J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'nome')))
    return ''.join(_o)


def m0489(c, V):
    # {{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Iperventilazione': 'iperventilazione', 'Notturna': 'notturna', 'Free Cooling': 'freecooling'}, 'get'), V['velocita_tenuta'], '')))
    return ''.join(_o)


def m0490(c, V):
    # shell_command.vmc_master_{{ comando_tenuto }}
    _o = []
    _o.extend((c.N('shell_command.vmc_master_'), J.testo(V['comando_tenuto'])))
    return ''.join(_o)


def m0491(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == velocita_t...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_tenuta']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0492(c, V):
    # {{ velocita_tenuta }}|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend((J.testo(V['velocita_tenuta']), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0493(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == veloc...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_tenuta']) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0494(c, V):
    # input_boolean.vmc_master_spia_velocita_{{ comando_tenuto | replace('velocita_', '') }}
    _o = []
    _o.extend((c.N('binary_sensor.vmc_master_spia_velocita_'), J.testo(J.f_replace(V['comando_tenuto'], 'velocita_', ''))))
    return ''.join(_o)


def m0495(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0', 'input_boolean.vmc_master_spia_velocita...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), J.f_replace(V['comando_tenuto'], 'velocita_', ''))), ',')))
    return ''.join(_o)


def m0496(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['velocita_tenuta']))))
    return ''.join(_o)


def m0497(c, V):
    # {{ comando_tenuto != '' }}
    _o = []
    _o.append(J.testo((V['comando_tenuto'] != '')))
    return ''.join(_o)


def m0498(c, V):
    # {{ trigger.id in ['Rip. Vel. 0 No PdR -> Spia PdR Velocità 0 OFF', 'Rip. Vel. 1 No PdR'...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') in ['Rip. Vel. 0 No PdR -> Spia PdR Velocità 0 OFF', 'Rip. Vel. 1 No PdR', 'Rip. Vel. 2 No PdR', 'Rip. Vel. 3 No PdR', 'Rip. Vel. 4 No PdR', 'Rip. Notturno No PdR', 'Rip. Iperventilazione No PdR', 'Rip. Free Cool./Heat. No PdR']) or (J.attributo(V['trigger'], 'id') == 'spia_umidita_off'))))
    return ''.join(_o)


def m0499(c, V):
    # {%- set qc3 = 'A' -%} {%- set avvio = states('input_select.vmc_master_speed_umidita') -...
    v_t0 = V.get('t0', J.MANCANTE)
    v_r = V.get('r', J.MANCANTE)
    v_c = V.get('c', J.MANCANTE)
    v_nomi = V.get('nomi', J.MANCANTE)
    v_ns = V.get('ns', J.MANCANTE)
    v_qc3 = v_avvio = v_uguale = J.MANCANTE
    _o = []
    v_qc3 = 'A'
    v_avvio = c.states(c.N('select.vmc_master_speed_umidita'))
    v_uguale = ((J.leggi(v_avvio, 'avvio') == c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))) or ((J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) in ['Free Cooling', 'Free Heating', 'Free Cool./Heat.'])))
    if ((J.attributo(V['trigger'], 'id') not in ['umidita_velocita_1', 'umidita_velocita_2', 'umidita_velocita_3', 'umidita_velocita_4', 'umidita_velocita_notturna', 'umidita_velocita_iperventilazione', 'umidita_velocita_free_cooling', 'spia_umidita_off']) or (not J.leggi(v_uguale, 'uguale'))):
        _o.append('diversa')
    else:
        v_t0 = J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0)
        v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
        v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
        v_nomi = ['Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cool./Heat.']
        v_ns = J.namespace(moto=False)
        for v_m_1, v_loop_1 in J.LoopContext([c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'))], J.Indefinito):
            if (((not J.t_none(v_m_1)) and (J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) >= (J.leggi(v_t0, 't0') - 1))) and ((((J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')) == J.leggi(v_avvio, 'avvio')) or ((J.f_length(J.leggi(v_r, 'r')) == 8) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index')), 0) < J.leggi(v_t0, 't0')))) or ((J.f_length(J.leggi(v_c, 'c')) == 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index')), 0) - J.leggi(v_t0, 't0'))) <= 1))) or ((J.attributo(v_loop_1, 'index0') == 6) and (J.f_abs((J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0) - J.leggi(v_t0, 't0'))) <= 1)))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'moto', True)
        if J.attributo(J.leggi(v_ns, 'ns'), 'moto'):
            _o.append('cambiata')
        elif c.is_state(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0'), 'on'):
            _o.append('avvio_da_0')
        else:
            _o.append(J.testo(('nulla' if (J.leggi(v_qc3, 'qc3') == 'A') else 'cambiata')))
    return ''.join(_o)


def m0500(c, V):
    # {%- set eventi_umidita = {'umidita_velocita_1': 1, 'umidita_velocita_2': 2, 'umidita_ve...
    v_delta = V.get('delta', J.MANCANTE)
    v_va = V.get('va', J.MANCANTE)
    v_inizio = V.get('inizio', J.MANCANTE)
    v_s = V.get('s', J.MANCANTE)
    v_r = V.get('r', J.MANCANTE)
    v_c = V.get('c', J.MANCANTE)
    v_ns = V.get('ns', J.MANCANTE)
    v_memorie = V.get('memorie', J.MANCANTE)
    v_eventi_umidita = v_codice_avvio = J.MANCANTE
    _o = []
    v_eventi_umidita = {'umidita_velocita_1': 1, 'umidita_velocita_2': 2, 'umidita_velocita_3': 3, 'umidita_velocita_4': 4, 'umidita_velocita_iperventilazione': 5, 'umidita_velocita_notturna': 6, 'umidita_velocita_free_cooling': 7}
    v_codice_avvio = J.chiama(J.attributo({'Velocità 1': 1, 'Velocità 2': 2, 'Velocità 3': 3, 'Velocità 4': 4, 'Iperventilazione': 5, 'Notturna': 6, 'Free Cool./Heat.': 7}, 'get'), c.states(c.N('select.vmc_master_speed_umidita')), (-1))
    if (V['qc2'] != 'A'):
        _o.append('-1')
    elif ((J.attributo(V['trigger'], 'id') == 'spia_velocita_1_delta_temp') or (((J.attributo(V['trigger'], 'id') in J.leggi(v_eventi_umidita, 'eventi_umidita')) and (J.elemento(J.leggi(v_eventi_umidita, 'eventi_umidita'), J.attributo(V['trigger'], 'id')) == J.leggi(v_codice_avvio, 'codice_avvio'))) and (V['umidita_velocita_di_avvio'] == 'avvio_da_0'))):
        v_delta = (J.attributo(V['trigger'], 'id') == 'spia_velocita_1_delta_temp')
        v_va = (1 if J.leggi(v_delta, 'delta') else J.leggi(v_codice_avvio, 'codice_avvio'))
        v_inizio = J.as_timestamp(J.attributo((c.oggetto(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) if J.leggi(v_delta, 'delta') else c.oggetto(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'))), 'last_changed'), 0)
        v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', ''])
        v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
        v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
        v_ns = J.namespace(i=(-1), t=0, da=J.leggi(v_inizio, 'inizio'), mem=(-1))
        v_memorie = ([c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'))] if J.leggi(v_delta, 'delta') else [c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_0')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_1')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_2')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_3')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_4')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_iperventilazione')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_notturna')), c.oggetto(c.N('binary_sensor.vmc_master_spia_umidita_velocita_freecooling'))])
        for v_m_1, v_loop_1 in J.LoopContext(J.leggi(v_memorie, 'memorie'), J.Indefinito):
            if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'mem', J.attributo(v_loop_1, 'index0'))
        if (((J.elemento(J.leggi(v_s, 's'), 0) == J.concat('0000', J.leggi(v_va, 'va'))) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'da'))) and (J.f_length(J.leggi(v_r, 'r')) == 8)):
            for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
                if ((((J.attributo(v_loop_1, 'index0') != J.leggi(v_va, 'va')) and (J.f_float(v_t_1, 0) > J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.attributo(J.leggi(v_ns, 'ns'), 't')]))) and (J.f_float(v_t_1, 0) <= J.f_float(J.elemento(J.leggi(v_r, 'r'), J.leggi(v_va, 'va')), 0))) and (not ((J.f_length(J.leggi(v_c, 'c')) == 8) and (0 <= (J.f_float(v_t_1, 0) - J.f_float(J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0')), 0)) <= 13)))):
                    J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
                    J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_t_1, 0))
        _o.append(J.testo((J.attributo(J.leggi(v_ns, 'ns'), 'i') if (J.attributo(J.leggi(v_ns, 'ns'), 'i') != J.attributo(J.leggi(v_ns, 'ns'), 'mem')) else (-1))))
    else:
        _o.append('-1')
    return ''.join(_o)


def m0501(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_avvisi', 'input_boolean.vmc_master_opzion...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0502(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_avvisi', 'input_boolean.vmc_master_opzion...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0503(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra',...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0504(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_interruttore_offset_sensori', 'input_bool...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0505(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra',...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0506(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_lettura_sensori', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0507(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_avvisi', 'input_boolean.vmc_master_opzion...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0508(c, V):
    # {{ ([context.id] + states('input_text.vmc_master_ultime_aperture_finestra_opzioni').spl...
    _o = []
    _o.append(J.testo(J.f_join(J.elemento(([J.attributo(V['context'], 'id')] + J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')), 'split'))), slice(None, 9, None)), ' ')))
    return ''.join(_o)


def m0509(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0510(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_free_heating_o_free_cooling', 'input_bool...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0511(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_free_heating_o_free_cooling', 'input_bool...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0512(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0513(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_vmc', 'input_boolean.vmc_master_opzioni_m...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_lettura_sensori'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0514(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_avvisi', 'input_boolean.vmc_master_opzion...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_avvisi'), c.N('switch.vmc_master_opzioni_avvisi_grafici'), c.N('switch.vmc_master_opzioni_offset_sensori'), c.N('switch.vmc_master_opzioni_vmc'), c.N('switch.vmc_master_opzioni_monitoraggio_sensori'), c.N('switch.vmc_master_opzioni_interruttore_calendario'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('switch.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('switch.vmc_master_opzioni_interruttore_offset_sensori'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0515(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0516(c, V):
    # {%- set prima = state_attr('sensor.vmc_master_status_ventola_memorizzata', 'lettura_pri...
    v_prima = J.MANCANTE
    _o = []
    v_prima = J.f_string(J.f_default(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'lettura_prima_dell_interruzione'), '', True))
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'PdR Vel. 1-> Imposta Velocità 0') and (J.elemento(J.chiama(J.attributo(J.leggi(v_prima, 'prima'), 'split'), '|'), 0) not in ['', '00001', 'None'])) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['']), 0) != '00001')) and ((((((c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'on')))))
    return ''.join(_o)


def m0517(c, V):
    # {{ not ripartenza_vmc }}
    _o = []
    _o.append(J.testo((not V['ripartenza_vmc'])))
    return ''.join(_o)


def m0518(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00001'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0519(c, V):
    # Velocità 0|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Velocità 0|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0520(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00001'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0521(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')== 'off'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')))
    return ''.join(_o)


def m0522(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1'))))
    return ''.join(_o)


def m0523(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0524(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00002'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0525(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00002'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0526(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2'))))
    return ''.join(_o)


def m0527(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0528(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00003'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0529(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00003'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0530(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3'))))
    return ''.join(_o)


def m0531(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0532(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00004'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0533(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00004'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0534(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4'))))
    return ''.join(_o)


def m0535(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0536(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00006'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0537(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00006'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0538(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna'))))
    return ''.join(_o)


def m0539(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00007'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0540(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00007'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0541(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling'))))
    return ''.join(_o)


def m0542(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0543(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00005'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0544(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00005'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0545(c, V):
    # {{ trigger.id != 'PdR Avvio -> Imposta Velocità 0' or states('sensor.vmc_master_status_...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') != 'PdR Avvio -> Imposta Velocità 0') or (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione'))))
    return ''.join(_o)


def m0546(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0547(c, V):
    # Velocità 1|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Velocità 1|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0548(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0549(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0550(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))
    return ''.join(_o)


def m0551(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0552(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')== 'off' and states('...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off'))))
    return ''.join(_o)


def m0553(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0554(c, V):
    # Velocità 2|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Velocità 2|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0555(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0556(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0557(c, V):
    # Velocità 3|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Velocità 3|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0558(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0559(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0560(c, V):
    # Velocità 4|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Velocità 4|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0561(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0562(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0563(c, V):
    # Notturna|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Notturna|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0564(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nott...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0565(c, V):
    # {{states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inter...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)'))))
    return ''.join(_o)


def m0566(c, V):
    # {{states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inter...
    _o = []
    _o.append(J.testo(((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)')) or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)'))))
    return ''.join(_o)


def m0567(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0568(c, V):
    # Free Cooling|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Free Cooling|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0569(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0570(c, V):
    # {{(states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti')) and (c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Cooling'))))
    return ''.join(_o)


def m0571(c, V):
    # {{(states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti')) and (c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Heating'))))
    return ''.join(_o)


def m0572(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Disabilitata'))))
    return ''.join(_o)


def m0573(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0574(c, V):
    # Iperventilazione|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend(('Iperventilazione|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0575(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iper...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0576(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')))
    return ''.join(_o)


def m0577(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Non disponibile', 'unknown', 'unavailab...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0578(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0579(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0580(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m0581(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Free Cool./Heat.')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0582(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Non disponibile', 'unknow...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0583(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))))
    return ''.join(_o)


def m0584(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')== 'off' and states(...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0585(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 2', 'Non disponibile', 'unknow...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 2', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0586(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 2'))))
    return ''.join(_o)


def m0587(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 3', 'Non disponibile', 'unknow...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 3', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0588(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 3'))))
    return ''.join(_o)


def m0589(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 4', 'Non disponibile', 'unknow...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 4', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0590(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 4'))))
    return ''.join(_o)


def m0591(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Notturna', 'Non disponibile', 'unknown'...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Notturna', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0592(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Notturna'))))
    return ''.join(_o)


def m0593(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')== 'off' and states(...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0594(c, V):
    # {{ vel_prima_del_comando == 'Velocità 1' and states('input_boolean.vmc_master_umidita_v...
    _o = []
    _o.append(J.testo(((((V['vel_prima_del_comando'] == 'Velocità 1') and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0595(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Free Cooling', 'Non disponibile', 'unkn...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Free Cooling', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0596(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))
    return ''.join(_o)


def m0597(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Velocità...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 0' if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0598(c, V):
    # {{ ('Velocità 0' if (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo...
    _o = []
    _o.extend((J.testo(('Velocità 0' if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0599(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Vel...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 0' if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0600(c, V):
    # {{ ('Velocità 0' if (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo...
    _o = []
    _o.append(J.testo(('Velocità 0' if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')))
    return ''.join(_o)


def m0601(c, V):
    # input_boolean.vmc_master_spia_{{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1...
    _o = []
    _o.extend((c.N('binary_sensor.vmc_master_spia_'), J.testo(J.elemento({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'velocita_notturna', 'Iperventilazione': 'velocita_iperventilazione', 'Free Cooling': 'velocita_freecooling'}, V['velocita_fine_allerta']))))
    return ''.join(_o)


def m0602(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0', 'input_boolean.vmc_master_spia_velocita...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_'), J.elemento({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'velocita_notturna', 'Iperventilazione': 'velocita_iperventilazione', 'Free Cooling': 'velocita_freecooling'}, V['velocita_fine_allerta']))), ',')))
    return ''.join(_o)


def m0603(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['velocita_fine_allerta']))))
    return ''.join(_o)


def m0604(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Iperventilazione', 'Non disponibile', '...
    _o = []
    _o.append(J.testo((V['vel_prima_del_comando'] not in ['Velocità 0', 'Iperventilazione', 'Non disponibile', 'unknown', 'unavailable', ''])))
    return ''.join(_o)


def m0605(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Iperventilazione'))))
    return ''.join(_o)


def m0606(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='off' and states('i...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0607(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0608(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Non disponi...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0609(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0610(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Velocità 3', 'Non disponi...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Velocità 3', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0611(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0612(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Velocità 4', 'Non disponi...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Velocità 4', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0613(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0614(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Notturna', 'Non disponibi...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Notturna', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0615(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0616(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Free Cooling', 'Non dispo...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Free Cooling', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0617(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Free Cooling'))))
    return ''.join(_o)


def m0618(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0619(c, V):
    # {{(states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m0620(c, V):
    # {{(states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m0621(c, V):
    # {{states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inter...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)'))))
    return ''.join(_o)


def m0622(c, V):
    # {{states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inter...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Allerta Free Heating Programmato (Raffrescamento Arrestato)'))))
    return ''.join(_o)


def m0623(c, V):
    # {%- set scelta = (states('input_text.vmc_master_ultima_scelta_utente').split('|') + [''...
    v_scelta = v_c = v_ts = v_ultimo = J.MANCANTE
    _o = []
    v_scelta = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = J.f_list(J.f_map((J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0']), 'float', 0))
    v_ts = J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0)
    v_ultimo = J.f_max(J.elemento(J.leggi(v_c, 'c'), slice(1, None, None)))
    _o.append(J.testo(((((((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.leggi(v_ts, 'ts') > 0)) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed'), 0))) and (J.leggi(v_ts, 'ts') >= J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), 'last_changed'), 0))) and ((J.leggi(v_ts, 'ts') > J.leggi(v_ultimo, 'ultimo')) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_ultimo, 'ultimo')), 1) == 0)))))
    return ''.join(_o)


def m0624(c, V):
    # {{ vel_prima_del_comando not in ['Velocità 0', 'Velocità 1', 'Iperventilazione', 'Non d...
    _o = []
    _o.append(J.testo(((V['vel_prima_del_comando'] not in ['Velocità 0', 'Velocità 1', 'Iperventilazione', 'Non disponibile', 'unknown', 'unavailable', '']) or V['qp_zero_per_gli_inquinanti'])))
    return ''.join(_o)


def m0625(c, V):
    # {{states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'off' a...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))))
    return ''.join(_o)


def m0626(c, V):
    # {{states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'on' or...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'on'))))
    return ''.join(_o)


def m0627(c, V):
    # {{ trigger.entity_id == 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr' }}
    _o = []
    _o.append(J.testo((J.attributo(V['trigger'], 'entity_id') == c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'))))
    return ''.join(_o)


def m0628(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio') =='on' or states('...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off'))))
    return ''.join(_o)


def m0629(c, V):
    # {%- set pdr = states.input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr -%} {%-...
    v_pdr = v_memorie = J.MANCANTE
    _o = []
    v_pdr = c.oggetto(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'))
    v_memorie = J.f_list(J.f_selectattr(c.expand([c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')]), 'state', c.test('eq'), 'on'))
    _o.append(J.testo(((((J.attributo(V['trigger'], 'entity_id') != c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) and (not J.t_none(J.leggi(v_pdr, 'pdr')))) and (J.f_length(J.leggi(v_memorie, 'memorie')) > 0)) and (J.f_max(J.f_map(J.leggi(v_memorie, 'memorie'), attribute='last_changed')) < J.attributo(J.leggi(v_pdr, 'pdr'), 'last_changed')))))
    return ''.join(_o)


def m0630(c, V):
    # {{ states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' and s...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 0'))))
    return ''.join(_o)


def m0631(c, V):
    # {{ states('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia') == 'on' and s...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0632(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Velocità...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0633(c, V):
    # {{ ('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_sp...
    _o = []
    _o.extend((J.testo(('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0')), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0634(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == ('Vel...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == ('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0635(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 1'...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0636(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Veloci...
    _o = []
    _o.append(J.testo((not ((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0637(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')== 'off' and states('input_boolean....
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0638(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0639(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on'))))
    return ''.join(_o)


def m0640(c, V):
    # {{ is_state('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia', 'on') and i...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), 'on'))))
    return ''.join(_o)


def m0641(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Free Cool./Heat.' and ( states('...
    _o = []
    _o.append(J.testo(((c.states(c.N('select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento Arrestato)', 'Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)', 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)', 'Allerta Raffrescamento in atto', 'Allerta Riscaldamento in atto', 'Allerta Riscaldamento in atto, Presenza di Inquinanti', 'Allerta Raffrescamento in atto, Presenza di Inquinanti', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)']))))
    return ''.join(_o)


def m0642(c, V):
    # {{ 'Velocità 1' if free_con_allerte else states('input_select.vmc_master_speed_umidita'...
    _o = []
    _o.append(J.testo(('Velocità 1' if V['free_con_allerte'] else c.states(c.N('select.vmc_master_speed_umidita')))))
    return ''.join(_o)


def m0643(c, V):
    # {{ ('Free Cooling' if vel_avvio == 'Free Cool./Heat.' else vel_avvio) if umidita_al_cam...
    _o = []
    _o.append(J.testo((('Free Cooling' if (V['vel_avvio'] == 'Free Cool./Heat.') else V['vel_avvio']) if V['umidita_al_cambio_mese'] else 'Velocità 0')))
    return ''.join(_o)


def m0644(c, V):
    # {{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2',...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'notturna', 'Iperventilazione': 'iperventilazione', 'Free Cooling': 'freecooling'}, 'get'), V['velocita_finale'], 'velocita_0')))
    return ''.join(_o)


def m0645(c, V):
    # {{ umidita_al_cambio_mese }}
    _o = []
    _o.append(J.testo(V['umidita_al_cambio_mese']))
    return ''.join(_o)


def m0646(c, V):
    # shell_command.vmc_master_{{ comando_vmc }}
    _o = []
    _o.extend((c.N('shell_command.vmc_master_'), J.testo(V['comando_vmc'])))
    return ''.join(_o)


def m0647(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_boolean.vm...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_finale'])) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0648(c, V):
    # {{ velocita_finale }}|{{ as_timestamp(now()) | round(1) }}
    _o = []
    _o.extend((J.testo(V['velocita_finale']), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0649(c, V):
    # {{ not (states('input_boolean.vmc_master_spia_co2_o_voc')=='off' and states('input_bool...
    _o = []
    _o.append(J.testo((not ((((((((((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == V['velocita_finale'])) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0650(c, V):
    # input_boolean.vmc_master_spia_{{ {'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1...
    _o = []
    _o.extend((c.N('binary_sensor.vmc_master_spia_'), J.testo(J.elemento({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'velocita_notturna', 'Iperventilazione': 'velocita_iperventilazione', 'Free Cooling': 'velocita_freecooling'}, V['velocita_finale']))))
    return ''.join(_o)


def m0651(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0', 'input_boolean.vmc_master_spia_velocita...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1'), c.N('binary_sensor.vmc_master_spia_velocita_2'), c.N('binary_sensor.vmc_master_spia_velocita_3'), c.N('binary_sensor.vmc_master_spia_velocita_4'), c.N('binary_sensor.vmc_master_spia_velocita_notturna'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_'), J.elemento({'Velocità 0': 'velocita_0', 'Velocità 1': 'velocita_1', 'Velocità 2': 'velocita_2', 'Velocità 3': 'velocita_3', 'Velocità 4': 'velocita_4', 'Notturna': 'velocita_notturna', 'Iperventilazione': 'velocita_iperventilazione', 'Free Cooling': 'velocita_freecooling'}, V['velocita_finale']))), ',')))
    return ''.join(_o)


def m0652(c, V):
    # {{ is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') and states('sensor.vmc...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['velocita_finale']))))
    return ''.join(_o)


def m0653(c, V):
    # {{ states('sensor.vmc_master_status_freeheating') != 'OK' }}
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_freeheating')) != 'OK')))
    return ''.join(_o)


def m0654(c, V):
    # {{ is_state('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia', 'on') and i...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), 'on'))))
    return ''.join(_o)


def m0655(c, V):
    # {{ states('sensor.vmc_master_status_freecooling') != 'OK' }}
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_freecooling')) != 'OK')))
    return ''.join(_o)


def m0656(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m0657(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))))
    return ''.join(_o)


def m0658(c, V):
    # {{ (is_state('sensor.vmc_master_status_ventola', 'unavailable') and (now() - states.sen...
    _o = []
    _o.append(J.testo(((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and (not c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 1'))))
    return ''.join(_o)


def m0659(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m0660(c, V):
    # {{ (is_state('binary_sensor.vmc_master_black_out_rilevato', 'on') or (is_state('sensor....
    _o = []
    _o.append(J.testo(((c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m0661(c, V):
    # {{ (is_state('sensor.vmc_master_status_ventola', 'unavailable') and (now() - states.sen...
    _o = []
    _o.append(J.testo(((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and (not c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m0662(c, V):
    # {{ ( states('input_boolean.vmc_master_spia_co2_o_voc') == 'off' and states('input_boole...
    _o = []
    _o.append(J.testo((((((((((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and ((((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')) == 'off'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off')))))
    return ''.join(_o)
