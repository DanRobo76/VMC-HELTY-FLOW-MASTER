"""Modelli Jinja del package, tradotti in Python (parte 9 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m0814(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_p = V.get('p', J.MANCANTE)
    v_s = v_ts = v_r = v_chiavi = v_nomi = v_free = v_ns = v_ru = v_pd = v_letta_prima_del_tasto = v_c = v_lat = v_latenza_nota = v_kl = v_portata_dopo_il_tasto = v_q6 = v_fine = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_r = (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0'])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_free = (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))
    v_ns = J.namespace(da=0, tenuta='Velocità 1', da_zero=True)
    if c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')), 'last_changed'), 0))
    if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), 'on'):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')), 'last_changed'), 0)]))
    if (J.attributo(J.leggi(v_ns, 'ns'), 'da') == 0):
        for v_m_1, v_loop_1 in J.LoopContext([c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')), c.oggetto(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'))], J.Indefinito):
            if ((((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')) and (not ((J.attributo(v_loop_1, 'index0') == 0) and (J.leggi(v_free, 'free') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on'))))) and (not ((J.attributo(v_loop_1, 'index0') == 6) and J.leggi(v_free, 'free')))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'da', J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'tenuta', J.elemento(J.leggi(v_nomi, 'nomi'), (J.attributo(v_loop_1, 'index0') + 1)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'da_zero', False)
    v_ru = J.namespace(t=0)
    for v_x_1 in J.leggi(v_r, 'r'):
        if (J.leggi(v_ts, 'ts') >= J.f_float(v_x_1, 0) > J.attributo(J.leggi(v_ru, 'ru'), 't')):
            J.imposta_ns(J.leggi(v_ru, 'ru'), 't', J.f_float(v_x_1, 0))
    v_pd = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
    v_letta_prima_del_tasto = ((((J.f_length(J.leggi(v_pd, 'pd')) == 3) and (J.elemento(J.leggi(v_pd, 'pd'), 2) == 'lettura')) and (J.elemento(J.leggi(v_pd, 'pd'), 0) != J.elemento(J.leggi(v_s, 's'), 0))) and (J.f_float(J.elemento(J.leggi(v_pd, 'pd'), 1), 0) > J.leggi(v_ts, 'ts') > 0))
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
    v_latenza_nota = ((-1) if J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't') else J.f_float(J.leggi(v_lat, 'lat'), (-1)))
    v_kl = J.namespace(i=(-1))
    for v_n_1, v_loop_1 in J.LoopContext(J.leggi(v_nomi, 'nomi'), J.Indefinito):
        if (v_n_1 == J.attributo(J.leggi(v_ns, 'ns'), 'tenuta')):
            J.imposta_ns(J.leggi(v_kl, 'kl'), 'i', J.attributo(v_loop_1, 'index0'))
    v_portata_dopo_il_tasto = (((((J.leggi(v_latenza_nota, 'latenza_nota') >= 0) and (J.attributo(J.leggi(v_kl, 'kl'), 'i') >= 0)) and (J.f_length(J.leggi(v_c, 'c')) == 16)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(J.leggi(v_kl, 'kl'), 'i'))), 0) - J.leggi(v_ts, 'ts')), 1) >= J.f_round((J.leggi(v_latenza_nota, 'latenza_nota') + 1), 1))) and (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_kl, 'kl'), 'i')), 0) - J.leggi(v_ts, 'ts')), 1) >= J.f_round(J.leggi(v_latenza_nota, 'latenza_nota'), 1)))
    v_q6 = J.namespace(cambiata=False)
    v_fine = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])
    if ((((((V['qc6'] == 'A') and J.attributo(J.leggi(v_ns, 'ns'), 'da_zero')) and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0) < J.leggi(v_ts, 'ts'))) and (J.leggi(v_ts, 'ts') < J.f_min([J.leggi(v_fine, 'fine'), J.f_round(J.leggi(v_fine, 'fine'), 1)]))) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')):
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if (((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '2', '3', '4', '5', '6', '7'])) and (J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'da'), J.attributo(J.leggi(v_ru, 'ru'), 't')]) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) and (not ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) < 0.05)))):
                J.imposta_ns(J.leggi(v_q6, 'q6'), 'cambiata', True)
        v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
        if ((((((J.f_length(J.leggi(v_p, 'p')) == 3) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.attributo(J.leggi(v_ns, 'ns'), 'da') < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))) and (not ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.f_float(J.elemento(J.leggi(v_c, 'c'), 1), 0) <= J.leggi(v_ts, 'ts'))))):
            J.imposta_ns(J.leggi(v_q6, 'q6'), 'cambiata', True)
    _o.append(J.testo((J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) if (((((((J.attributo(J.leggi(v_ns, 'ns'), 'da') > 0) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.attributo(J.leggi(v_q6, 'q6'), 'cambiata') or (((((J.elemento(J.leggi(v_s, 's'), 0) in (['00002', '00003', '00004', '00005', '00006', '00007'] if J.attributo(J.leggi(v_ns, 'ns'), 'da_zero') else ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'tenuta'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) < J.leggi(v_ts, 'ts'))) and (not ((0 < J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))), 0) == J.attributo(J.leggi(v_ru, 'ru'), 't')) and (not J.leggi(v_letta_prima_del_tasto, 'letta_prima_del_tasto'))))) and (not J.leggi(v_portata_dopo_il_tasto, 'portata_dopo_il_tasto'))))) and (J.leggi(v_ts, 'ts') > J.attributo(J.leggi(v_ns, 'ns'), 'da'))) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == J.attributo(J.leggi(v_ns, 'ns'), 'tenuta'))) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) else '')))
    return ''.join(_o)


def m0815(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ tasto_mai_letto_inquinanti ~ '_co2_o_voc...
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['tasto_mai_letto_inquinanti'], '_co2_o_voc')))
    return ''.join(_o)


def m0816(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'input_boolean.vmc_master_spi...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['tasto_mai_letto_inquinanti'], '_co2_o_voc')), ',')))
    return ''.join(_o)


def m0817(c, V):
    # {{ tasto_mai_letto_inquinanti != '' }}
    _o = []
    _o.append(J.testo((V['tasto_mai_letto_inquinanti'] != '')))
    return ''.join(_o)


def m0818(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0',...
    v_s = v_fine = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', ''])
    v_fine = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])
    _o.append(J.testo(((J.elemento(J.leggi(v_s, 's'), 0) == '00001') and ((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.leggi(v_fine, 'fine')) or ((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round(J.leggi(v_fine, 'fine'), 1)))))))
    return ''.join(_o)


def m0819(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', ''] ...
    v_s = v_ts = v_r = v_c = v_inizio = v_ra = v_avvio_riscritto = v_c1 = v_d0 = v_avvio_ripetuto = v_zero_allo_scadere = v_ns = v_nd = v_p = v_fine = v_l = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', ''])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_inizio = J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')), 'last_changed'), 0), 1)
    v_ra = J.namespace(t=0, v=(-1))
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []), J.Indefinito):
        if ((J.f_float(v_x_1, 0) >= J.leggi(v_inizio, 'inizio')) and ((J.attributo(J.leggi(v_ra, 'ra'), 'v') < 0) or (J.f_float(v_x_1, 0) < J.attributo(J.leggi(v_ra, 'ra'), 't')))):
            J.imposta_ns(J.leggi(v_ra, 'ra'), 't', J.f_float(v_x_1, 0))
            J.imposta_ns(J.leggi(v_ra, 'ra'), 'v', J.attributo(v_loop_1, 'index0'))
    v_avvio_riscritto = ((((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_float(J.elemento(J.leggi(v_c, 'c'), 1), 0) > J.leggi(v_ts, 'ts'))) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) > 0)) and (J.attributo(J.leggi(v_ra, 'ra'), 'v') == 1))
    v_c1 = (J.leggi(v_inizio, 'inizio') if J.leggi(v_avvio_riscritto, 'avvio_riscritto') else (J.f_float(J.elemento(J.leggi(v_c, 'c'), 1), 0) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else 0))
    v_d0 = (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) - J.leggi(v_c1, 'c1')), 1) if (J.f_length(J.leggi(v_r, 'r')) == 8) else (-1))
    v_avvio_ripetuto = (((((J.leggi(v_c1, 'c1') - J.leggi(v_inizio, 'inizio')) >= 0.15) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) <= 0)) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) - J.leggi(v_inizio, 'inizio')), 1) >= 0))
    v_zero_allo_scadere = ((J.leggi(v_c1, 'c1') > 0) and ((((J.f_abs((J.leggi(v_c1, 'c1') - J.leggi(v_inizio, 'inizio'))) < 0.15) and (J.leggi(v_d0, 'd0') >= 0)) and ((J.leggi(v_d0, 'd0') == 0) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) <= 0))) or J.leggi(v_avvio_ripetuto, 'avvio_ripetuto')))
    v_ns = J.namespace(t=0, v=(-1))
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []), J.Indefinito):
        if (((J.attributo(J.leggi(v_ns, 'ns'), 't') < J.f_float(v_x_1, 0)) and ((J.f_float(v_x_1, 0) < J.leggi(v_ts, 'ts')) or (((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and (J.f_float(v_x_1, 0) == J.leggi(v_ts, 'ts'))) and (J.attributo(v_loop_1, 'index0') != 1)))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_x_1, 0))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', J.attributo(v_loop_1, 'index0'))
    for v_x_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        v_y_1 = J.MANCANTE
        v_y_1 = (J.leggi(v_c1, 'c1') if (J.attributo(v_loop_1, 'index0') == 1) else J.f_float(v_x_1, 0))
        if (J.attributo(J.leggi(v_ns, 'ns'), 't') <= J.leggi(v_y_1, 'y') <= J.leggi(v_ts, 'ts')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.leggi(v_y_1, 'y'))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', J.attributo(v_loop_1, 'index0'))
    if (J.leggi(v_avvio_ripetuto, 'avvio_ripetuto') and (J.attributo(J.leggi(v_ns, 'ns'), 't') <= J.leggi(v_inizio, 'inizio'))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.leggi(v_inizio, 'inizio'))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', 1)
    v_nd = J.namespace(dopo=False)
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if ((J.f_length(J.leggi(v_r, 'r')) == 8) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != 1) and (J.leggi(v_ts, 'ts') < J.f_float(v_x_1, 0) <= J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0))) and (not (((J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > 0) and (0 <= (J.f_float(v_x_1, 0) - J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0)) <= 13)) or (J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > J.f_float(v_x_1, 0))))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if ((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '2', '3', '4', '5', '6', '7'])) and (J.f_max([J.leggi(v_inizio, 'inizio'), J.attributo(J.leggi(v_ns, 'ns'), 't')]) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (not ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) < 0.05)))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
    if (((((((J.f_length(J.leggi(v_p, 'p')) == 3) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.leggi(v_inizio, 'inizio') <= J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))) and (not (J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_c1, 'c1') <= J.leggi(v_ts, 'ts')))):
        J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if ((((J.attributo(J.leggi(v_ns, 'ns'), 'v') == 1) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (0 <= (J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0) - J.leggi(v_c1, 'c1')) <= 13)) else []), J.Indefinito):
        if (((((J.attributo(v_loop_1, 'index0') != 1) and (J.leggi(v_inizio, 'inizio') <= J.f_float(v_x_1, 0))) and (J.leggi(v_c1, 'c1') <= J.f_float(v_x_1, 0) <= J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0))) and (not (((J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > 0) and (0 <= (J.f_float(v_x_1, 0) - J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0)) <= 13)) or (J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > J.f_float(v_x_1, 0))))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    v_fine = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_co2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_voc')), 'last_changed'), 0)])
    v_l = c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    _o.append(J.testo((((((((((V['qc6'] == 'A') and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) and (J.leggi(v_ts, 'ts') >= J.leggi(v_inizio, 'inizio'))) and (not ((J.leggi(v_ts, 'ts') >= J.leggi(v_fine, 'fine')) or ((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and (J.leggi(v_ts, 'ts') >= J.f_round(J.leggi(v_fine, 'fine'), 1)))))) and (not J.t_none(J.leggi(v_l, 'l')))) and (J.attributo(J.leggi(v_l, 'l'), 'state') == 'Velocità 1')) and (J.f_round((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(J.leggi(v_l, 'l'), 'last_changed'), 0)), 1) <= J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8))) and (((J.attributo(J.leggi(v_ns, 'ns'), 'v') >= 0) and (J.attributo(J.leggi(v_ns, 'ns'), 'v') != 1)) or J.attributo(J.leggi(v_nd, 'nd'), 'dopo')))))
    return ''.join(_o)


def m0820(c, V):
    # {{ 'Velocità 0' if (is_state('input_boolean.vmc_master_spia_velocita_0_co2_o_voc', 'on'...
    _o = []
    _o.append(J.testo(('Velocità 0' if (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) else ('Velocità 1' if ((((c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), 'on') and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ('Velocità 2' if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), 'on') else ('Velocità 3' if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), 'on') else ('Velocità 4' if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), 'on') else ('Notturna' if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on') else ('Iperventilazione' if c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on') else ('Free Cooling' if ((c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on') and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off')) else ''))))))))))
    return ''.join(_o)


def m0821(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    _o.append(J.testo((J.elemento(J.leggi(v_s, 's'), 0) if ((J.elemento(J.leggi(v_s, 's'), 0) in ['00002', '00003', '00004', '00005', '00006', '00007']) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) >= J.f_round((J.as_timestamp(c.now()) - J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_fine')), 8)), 1))) else '')))
    return ''.join(_o)


def m0822(c, V):
    # {{ vel_ripristino_inquinanti == 'Velocità 0' }}
    _o = []
    _o.append(J.testo((V['vel_ripristino_inquinanti'] == 'Velocità 0')))
    return ''.join(_o)


def m0823(c, V):
    # {{ vel_fine_inquinanti in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Not...
    _o = []
    _o.append(J.testo(((((V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione']) and (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))
    return ''.join(_o)


def m0824(c, V):
    # {{ tasto_mai_letto_inquinanti == '' and is_state('input_boolean.vmc_master_congelamento...
    _o = []
    _o.append(J.testo(((((V['tasto_mai_letto_inquinanti'] == '') and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((((V['vel_ripristino_inquinanti'] != '') and (V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione', 'Free Cooling'])) and (V['vel_fine_inquinanti'] != V['vel_ripristino_inquinanti'])) and ((V['velocita_1_scelta_nell_attesa'] or V['velocita_1_cambiata_non_memorizzata']) or ((not ((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1'))) and (not ((V['vel_fine_inquinanti'] == 'Velocità 1') and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')))))) or (((V['vel_ripristino_inquinanti'] == 'Velocità 0') and (V['vel_fine_inquinanti'] == 'Velocità 1')) and (V['scelta_nell_attesa'] != ''))) or ((((V['vel_fine_inquinanti'] in ['Velocità 0', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Notturna', 'Iperventilazione']) and (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on'))) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc'), 'off'))))))
    return ''.join(_o)


def m0825(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='on' or states('input_b...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on'))))
    return ''.join(_o)


def m0826(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')=='on' and states('input_...
    _o = []
    _o.append(J.testo((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0827(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0828(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0829(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0830(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0831(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_co2_o_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))
    return ''.join(_o)


def m0832(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on')) and (c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 0'))))
    return ''.join(_o)


def m0833(c, V):
    # {{ is_state('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia', 'on') and s...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0834(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Velocit...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0835(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.extend((J.testo((('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')), '|', J.testo(J.f_round(J.as_timestamp(c.now()), 1))))
    return ''.join(_o)


def m0836(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == (('Ve...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == (('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')) and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0837(c, V):
    # {{ (('Velocità 1' if (states('input_boolean.vmc_master_umidita_verifica_soglia_valore_s...
    _o = []
    _o.append(J.testo((('Velocità 1' if ((c.states(c.N('binary_sensor.vmc_master_umidita_verifica_soglia_valore_spia')) == 'on') and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0')) else 'Velocità 0') if ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) else 'Free Cooling')))
    return ''.join(_o)


def m0838(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_co2_o_voc')=='on' or (stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on') or ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))))
    return ''.join(_o)


def m0839(c, V):
    # {{ states('input_text.vmc_master_ultima_scelta_utente') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente'))))
    return ''.join(_o)


def m0840(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {%- set...
    v_eseguito = V.get('eseguito', J.MANCANTE)
    v_prima_rilettura = V.get('prima_rilettura', J.MANCANTE)
    v_s = v_p = v_r = v_lat = v_risposta = v_attesa = v_ora_rilettura = v_eseguito_dopo = v_k = J.MANCANTE
    _o = []
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_r = (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else ['0', '0', '0', '0', '0', '0', '0', '0'])
    v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
    v_risposta = (5 if J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't') else J.f_min([J.f_float(J.leggi(v_lat, 'lat'), 5), 5]))
    v_attesa = J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)
    v_ora_rilettura = (J.f_float(V['qc5_ora_dello_scadere'], 0) if J.t_defined(V['qc5_ora_dello_scadere']) else 0)
    v_eseguito_dopo = J.f_max([(J.f_float(J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'rstrip'), 't'), 0) - 1), 0])
    v_k = (J.leggi(v_p, 'p') if ((((J.leggi(v_ora_rilettura, 'ora_rilettura') > 0) and (J.f_length(J.leggi(v_s, 's')) == 3)) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.leggi(v_ora_rilettura, 'ora_rilettura'))) else J.leggi(v_s, 's'))
    if ((J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) > 0) and (J.f_round((J.as_timestamp(c.now()) - J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0)), 1) < (J.leggi(v_attesa, 'attesa') - 0.5))):
        _o.append('-1')
    elif (((((((((J.f_length(J.leggi(v_s, 's')) == 3) and (J.elemento(J.leggi(v_s, 's'), 0) == '00000')) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.f_length(J.leggi(v_p, 'p')) == 3)) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) + J.leggi(v_eseguito_dopo, 'eseguito_dopo')) > J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) > 0)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))):
        _o.append(J.testo(J.f_round(J.f_max([0, ((((J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) + 0.05) + J.leggi(v_attesa, 'attesa')) + J.leggi(v_risposta, 'risposta')) - J.as_timestamp(c.now()))]), 2)))
    elif ((((((((J.f_length(J.leggi(v_k, 'k')) == 3) and (J.elemento(J.leggi(v_k, 'k'), 2) == 'scheda')) and (J.elemento(J.leggi(v_k, 'k'), 0) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.f_float(J.elemento(J.leggi(v_k, 'k'), 1), 0) + J.leggi(v_eseguito_dopo, 'eseguito_dopo')) > J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) > 0)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_k, 'k'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_k, 'k'), 1), 0))) and (J.leggi(v_ora_rilettura, 'ora_rilettura') > 0)) and ((J.f_float(J.elemento(J.leggi(v_k, 'k'), 1), 0) + J.leggi(v_risposta, 'risposta')) <= (J.as_timestamp(c.now()) + 0.05))) and c.is_state(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'), 'Velocità 0')):
        v_eseguito = (J.f_float(J.elemento(J.leggi(v_k, 'k'), 1), 0) + J.leggi(v_risposta, 'risposta'))
        v_prima_rilettura = (J.leggi(v_ora_rilettura, 'ora_rilettura') if (J.leggi(v_eseguito, 'eseguito') <= J.leggi(v_ora_rilettura, 'ora_rilettura')) else (J.leggi(v_ora_rilettura, 'ora_rilettura') + (2 * J.f_round(J.f_round(((J.leggi(v_eseguito, 'eseguito') - J.leggi(v_ora_rilettura, 'ora_rilettura')) / 2), 2), 0, 'ceil'))))
        _o.append(J.testo(J.f_round(J.f_max([0, (((J.leggi(v_prima_rilettura, 'prima_rilettura') + 0.05) + J.leggi(v_attesa, 'attesa')) - J.as_timestamp(c.now()))]), 2)))
    else:
        _o.append('0')
    return ''.join(_o)


def m0841(c, V):
    # {{ attesa_nuova_velocita_0 | float(0) }}
    _o = []
    _o.append(J.testo(J.f_float(V['attesa_nuova_velocita_0'], 0)))
    return ''.join(_o)


def m0842(c, V):
    # {{ attesa_nuova_velocita_0 | float(0) > 0 }}
    _o = []
    _o.append(J.testo((J.f_float(V['attesa_nuova_velocita_0'], 0) > 0)))
    return ''.join(_o)


def m0843(c, V):
    # {{ attesa_nuova_velocita_0 | float(0) == 0 or (attesa_nuova_velocita_0 | float(0) > 0 a...
    _o = []
    _o.append(J.testo(((J.f_float(V['attesa_nuova_velocita_0'], 0) == 0) or (((((J.f_float(V['attesa_nuova_velocita_0'], 0) > 0) and (c.states(c.N('input_text.vmc_master_ultima_scelta_utente')) == V['scelta_al_riavvio'])) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on')) and (c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta'))))))
    return ''.join(_o)


def m0844(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0845(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0846(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0847(c, V):
    # {{( states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'on' or states('inpu...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))))
    return ''.join(_o)


def m0848(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='off' and states('i...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0849(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('in...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0850(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0851(c, V):
    # {{ states.sensor.vmc_master_status_ventola_lettura_codice_interpretato is not none and ...
    _o = []
    _o.append(J.testo((((not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (not J.t_none(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc'))))) and (J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed') <= J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc')), 'last_changed')))))
    return ''.join(_o)


def m0852(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'on' or states('inpu...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and (((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0853(c, V):
    # {{( states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc')== 'off' and states('in...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and (((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))))
    return ''.join(_o)


def m0854(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on') or (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')))))))
    return ''.join(_o)


def m0855(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0856(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0857(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0858(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0859(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0860(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0861(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0862(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0863(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0864(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0865(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0866(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0867(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0868(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0869(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0870(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0871(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0872(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0873(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0874(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Nott...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0875(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0876(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0877(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0878(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0879(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iper...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0880(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0881(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0882(c, V):
    # {{ ([0, (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0'])[1...
    _o = []
    _o.append(J.testo((J.f_round(J.f_max([0, (((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) + 0.05) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_inquinanti_memoria')), 8)) - J.as_timestamp(c.now()))]), 2) if (((not ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0))))) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000')) and ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) else 0)))
    return ''.join(_o)


def m0883(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0884(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0885(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato')=='Velocità 0'...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')))))
    return ''.join(_o)


def m0886(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', ''] ...
    v_s = v_ts = v_r = v_c = v_inizio = v_ra = v_avvio_riscritto = v_c1 = v_d0 = v_avvio_ripetuto = v_zero_allo_scadere = v_ns = v_nd = v_p = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', ''])
    v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_inizio = J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')), 'last_changed'), 0), 1)
    v_ra = J.namespace(t=0, v=(-1))
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []), J.Indefinito):
        if ((J.f_float(v_x_1, 0) >= J.leggi(v_inizio, 'inizio')) and ((J.attributo(J.leggi(v_ra, 'ra'), 'v') < 0) or (J.f_float(v_x_1, 0) < J.attributo(J.leggi(v_ra, 'ra'), 't')))):
            J.imposta_ns(J.leggi(v_ra, 'ra'), 't', J.f_float(v_x_1, 0))
            J.imposta_ns(J.leggi(v_ra, 'ra'), 'v', J.attributo(v_loop_1, 'index0'))
    v_avvio_riscritto = ((((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_float(J.elemento(J.leggi(v_c, 'c'), 1), 0) > J.leggi(v_ts, 'ts'))) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) > 0)) and (J.attributo(J.leggi(v_ra, 'ra'), 'v') == 1))
    v_c1 = (J.leggi(v_inizio, 'inizio') if J.leggi(v_avvio_riscritto, 'avvio_riscritto') else (J.f_float(J.elemento(J.leggi(v_c, 'c'), 1), 0) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else 0))
    v_d0 = (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) - J.leggi(v_c1, 'c1')), 1) if (J.f_length(J.leggi(v_r, 'r')) == 8) else (-1))
    v_avvio_ripetuto = (((((J.leggi(v_c1, 'c1') - J.leggi(v_inizio, 'inizio')) >= 0.15) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) <= 0)) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), 0), 0) - J.leggi(v_inizio, 'inizio')), 1) >= 0))
    v_zero_allo_scadere = ((J.leggi(v_c1, 'c1') > 0) and ((((J.f_abs((J.leggi(v_c1, 'c1') - J.leggi(v_inizio, 'inizio'))) < 0.15) and (J.leggi(v_d0, 'd0') >= 0)) and ((J.leggi(v_d0, 'd0') == 0) or (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_inizio, 'inizio')), 1) <= 0))) or J.leggi(v_avvio_ripetuto, 'avvio_ripetuto')))
    v_ns = J.namespace(t=0, v=(-1))
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []), J.Indefinito):
        if (((J.attributo(J.leggi(v_ns, 'ns'), 't') < J.f_float(v_x_1, 0)) and ((J.f_float(v_x_1, 0) < J.leggi(v_ts, 'ts')) or (((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and (J.f_float(v_x_1, 0) == J.leggi(v_ts, 'ts'))) and (J.attributo(v_loop_1, 'index0') != 1)))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(v_x_1, 0))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', J.attributo(v_loop_1, 'index0'))
    for v_x_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        v_y_1 = J.MANCANTE
        v_y_1 = (J.leggi(v_c1, 'c1') if (J.attributo(v_loop_1, 'index0') == 1) else J.f_float(v_x_1, 0))
        if (J.attributo(J.leggi(v_ns, 'ns'), 't') <= J.leggi(v_y_1, 'y') <= J.leggi(v_ts, 'ts')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.leggi(v_y_1, 'y'))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', J.attributo(v_loop_1, 'index0'))
    if (J.leggi(v_avvio_ripetuto, 'avvio_ripetuto') and (J.attributo(J.leggi(v_ns, 'ns'), 't') <= J.leggi(v_inizio, 'inizio'))):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.leggi(v_inizio, 'inizio'))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', 1)
    v_nd = J.namespace(dopo=False)
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if ((J.f_length(J.leggi(v_r, 'r')) == 8) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != 1) and (J.leggi(v_ts, 'ts') < J.f_float(v_x_1, 0) <= J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0))) and (not (((J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > 0) and (0 <= (J.f_float(v_x_1, 0) - J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0)) <= 13)) or (J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > J.f_float(v_x_1, 0))))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if ((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '2', '3', '4', '5', '6', '7'])) and (J.f_max([J.leggi(v_inizio, 'inizio'), J.attributo(J.leggi(v_ns, 'ns'), 't')]) < J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (not ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) < 0.05)))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
    if (((((((J.f_length(J.leggi(v_p, 'p')) == 3) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.leggi(v_inizio, 'inizio') <= J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_ts, 'ts'))) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) < J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))) and (not (J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) <= J.leggi(v_c1, 'c1') <= J.leggi(v_ts, 'ts')))):
        J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    for v_x_1, v_loop_1 in J.LoopContext((J.leggi(v_r, 'r') if ((((J.attributo(J.leggi(v_ns, 'ns'), 'v') == 1) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (0 <= (J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0) - J.leggi(v_c1, 'c1')) <= 13)) else []), J.Indefinito):
        if (((((J.attributo(v_loop_1, 'index0') != 1) and (J.leggi(v_inizio, 'inizio') <= J.f_float(v_x_1, 0))) and (J.leggi(v_c1, 'c1') <= J.f_float(v_x_1, 0) <= J.f_float(J.elemento(J.leggi(v_r, 'r'), 1), 0))) and (not (((J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > 0) and (0 <= (J.f_float(v_x_1, 0) - J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0)) <= 13)) or (J.f_float((J.elemento(J.leggi(v_c, 'c'), (8 + J.attributo(v_loop_1, 'index0'))) if (J.f_length(J.leggi(v_c, 'c')) == 16) else J.elemento(J.leggi(v_c, 'c'), J.attributo(v_loop_1, 'index0'))), 0) > J.f_float(v_x_1, 0))))) and (not ((J.attributo(v_loop_1, 'index0') == 0) and J.leggi(v_zero_allo_scadere, 'zero_allo_scadere')))):
            J.imposta_ns(J.leggi(v_nd, 'nd'), 'dopo', True)
    _o.append(J.testo((((((V['qc6'] == 'A') and (J.elemento(J.leggi(v_s, 's'), 0) == '00001')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')) and (J.leggi(v_ts, 'ts') >= J.leggi(v_inizio, 'inizio'))) and (((J.attributo(J.leggi(v_ns, 'ns'), 'v') >= 0) and (J.attributo(J.leggi(v_ns, 'ns'), 'v') != 1)) or J.attributo(J.leggi(v_nd, 'nd'), 'dopo')))))
    return ''.join(_o)


def m0887(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0888(c, V):
    # {{ qc6_velocita_1_cambiata and (is_state('input_boolean.vmc_master_spia_velocita_1_co2_...
    _o = []
    _o.append(J.testo((V['qc6_velocita_1_cambiata'] and (c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on') or ((c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'off') and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'off'))))))
    return ''.join(_o)


def m0889(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='off' and states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0890(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))
    return ''.join(_o)


def m0891(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_co2_o_voc')=='off' and states('input...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off'))))
    return ''.join(_o)


def m0892(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))
    return ''.join(_o)


def m0893(c, V):
    # {{ ((states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progr...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) or ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0894(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'off'))))
    return ''.join(_o)


def m0895(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0896(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0897(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0898(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0899(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0900(c, V):
    # {{states('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')=='off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off'))))
    return ''.join(_o)


def m0901(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0902(c, V):
    # {%- set prima = state_attr('sensor.vmc_master_status_ventola_memorizzata', 'lettura_pri...
    v_prima = J.MANCANTE
    _o = []
    v_prima = J.f_string(J.f_default(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'lettura_prima_dell_interruzione'), '', True))
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'spia_velocita_1_congelamento') and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')) and (J.elemento(J.chiama(J.attributo(J.leggi(v_prima, 'prima'), 'split'), '|'), 0) not in ['', '00001', 'None'])) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['']), 0) != '00001'))))
    return ''.join(_o)


def m0903(c, V):
    # {{ trigger.id == 'spia_velocita_1_congelamento' and is_state('input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(((((J.attributo(V['trigger'], 'id') == 'spia_velocita_1_congelamento') and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')) and (J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['']), 0) != '00001')) and (c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on')))))
    return ''.join(_o)


def m0904(c, V):
    # {{ trigger.id not in ['Congelamento ON', 'spia_velocita_0_congelamento'] and not arrivo...
    _o = []
    _o.append(J.testo((((((J.attributo(V['trigger'], 'id') not in ['Congelamento ON', 'spia_velocita_0_congelamento']) and (not V['arrivo_comando_inquinanti'])) and (not V['ripartenza_vmc'])) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on'))))
    return ''.join(_o)


def m0905(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_congelamento')== 'off' and states('i...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))))
    return ''.join(_o)


def m0906(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00000', '00000']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0907(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) not in ['00000', '00000']))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0908(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0'))))
    return ''.join(_o)


def m0909(c, V):
    # {{ arrivo_comando_inquinanti }}
    _o = []
    _o.append(J.testo(V['arrivo_comando_inquinanti']))
    return ''.join(_o)


def m0910(c, V):
    # {{ ripartenza_vmc }}
    _o = []
    _o.append(J.testo(V['ripartenza_vmc']))
    return ''.join(_o)


def m0911(c, V):
    # {{ states('input_boolean.vmc_master_spia_co2_o_voc')=='on' or states('input_boolean.vmc...
    _o = []
    _o.append(J.testo((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on'))))
    return ''.join(_o)


def m0912(c, V):
    # {{ not(states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='on' or states...
    _o = []
    _o.append(J.testo((not ((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on')))))
    return ''.join(_o)


def m0913(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')=='on' or states('in...
    _o = []
    _o.append(J.testo(((((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_un_solo_avvio')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio')) == 'on'))))
    return ''.join(_o)


def m0914(c, V):
    # {{ not(states('input_boolean.vmc_master_spia_co2_o_voc')=='on' or states('input_boolean...
    _o = []
    _o.append(J.testo((not (((((((((((c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')))))
    return ''.join(_o)


def m0915(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off'))))
    return ''.join(_o)


def m0916(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on'))))
    return ''.join(_o)


def m0917(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1'))))
    return ''.join(_o)


def m0918(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2'))))
    return ''.join(_o)


def m0919(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3'))))
    return ''.join(_o)


def m0920(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4'))))
    return ''.join(_o)


def m0921(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione'))))
    return ''.join(_o)


def m0922(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna'))))
    return ''.join(_o)


def m0923(c, V):
    # {{ trigger.id == 'Congelamento ON' and states('sensor.vmc_master_status_ventola_lettura...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'id') == 'Congelamento ON') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling'))))
    return ''.join(_o)


def m0924(c, V):
    # {%- set giorni = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica...
    v_inizio = V.get('inizio', J.MANCANTE)
    v_da = V.get('da', J.MANCANTE)
    v_giorni = v_g = v_G = v_n = v_sp = v_ns = J.MANCANTE
    _o = []
    v_giorni = ['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica']
    v_g = J.elemento(J.leggi(v_giorni, 'giorni'), J.chiama(J.attributo(c.now(), 'weekday')))
    v_G = J.elemento(['Lunedi', 'Martedi', 'Mercoledi', 'Giovedi', 'Venerdi', 'Sabato', 'Domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    v_n = J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M')
    v_sp = c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_ns = J.namespace(spie=[], in_corso=False)
    if (((not J.t_none(J.leggi(v_sp, 'sp'))) and (J.attributo(J.leggi(v_sp, 'sp'), 'state') == 'on')) and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')):
        v_inizio = (c.now() - (c.now() - J.attributo(J.leggi(v_sp, 'sp'), 'last_changed')))
        v_da = (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%H:%M') if (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%Y-%m-%d') == J.chiama(J.attributo(c.now(), 'strftime'), '%Y-%m-%d')) else '00:00')
        for v_f_1 in ['1', '2']:
            v_suf_1 = v_acc_1 = v_spe_1 = J.MANCANTE
            v_suf_1 = ('' if (v_f_1 == '1') else '_2')
            v_acc_1 = J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.leggi(v_g, 'g'), J.leggi(v_suf_1, 'suf'))), slice(0, 5, None))
            v_spe_1 = J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.leggi(v_g, 'g'), J.leggi(v_suf_1, 'suf'))), slice(0, 5, None))
            if ((((c.states(J.concat(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario'), J.leggi(v_suf_1, 'suf'))) == J.leggi(v_G, 'G')) and c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_', v_f_1), 'off')) and (J.leggi(v_acc_1, 'acc') >= J.leggi(v_da, 'da'))) and (J.leggi(v_spe_1, 'spe') <= J.leggi(v_n, 'n'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'spie', (J.attributo(J.leggi(v_ns, 'ns'), 'spie') + [J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_', v_f_1)]))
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
                v_a1_1 = c.states(J.concat(c.N('time.vmc_master_accensione_'), J.leggi(v_gd_1, 'gd')))
                v_s1_1 = c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.leggi(v_gd_1, 'gd')))
                v_a2_1 = c.states(J.concat(c.N('time.vmc_master_accensione_'), J.leggi(v_gd_1, 'gd'), '_2'))
                v_s2_1 = c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.leggi(v_gd_1, 'gd'), '_2'))
                v_dd_1 = (J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%H:%M') if (J.chiama(J.attributo(J.leggi(v_d_1, 'd'), 'strftime'), '%Y-%m-%d') == J.chiama(J.attributo(J.leggi(v_inizio, 'inizio'), 'strftime'), '%Y-%m-%d')) else '00:00')
                if ((((((((((J.leggi(v_a1_1, 'a1') < J.leggi(v_s1_1, 's1')) and (J.leggi(v_a1_1, 'a1') != J.leggi(v_s1_1, 's1'))) and (J.leggi(v_a2_1, 'a2') < J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a2_1, 'a2') != J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a1_1, 'a1') < J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_s1_1, 's1') < J.leggi(v_s2_1, 's2'))) and (J.leggi(v_a1_1, 'a1') != J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_s1_1, 's1') != J.leggi(v_s2_1, 's2'))) and (J.leggi(v_s1_1, 's1') != J.leggi(v_a2_1, 'a2'))) and (J.leggi(v_a2_1, 'a2') > J.leggi(v_s1_1, 's1'))):
                    for v_f_2 in ['1', '2']:
                        v_acc_2 = v_spia_2 = J.MANCANTE
                        v_acc_2 = J.elemento((J.leggi(v_a1_1, 'a1') if (v_f_2 == '1') else J.leggi(v_a2_1, 'a2')), slice(0, 5, None))
                        v_spia_2 = J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), J.leggi(v_gd_1, 'gd'), '_', v_f_2)
                        if (((J.leggi(v_acc_2, 'acc') >= J.leggi(v_dd_1, 'dd')) and c.timer.is_state(J.leggi(v_spia_2, 'spia'), 'off')) and (J.leggi(v_spia_2, 'spia') not in J.attributo(J.leggi(v_ns, 'ns'), 'spie'))):
                            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spie', (J.attributo(J.leggi(v_ns, 'ns'), 'spie') + [J.leggi(v_spia_2, 'spia')]))
    _o.append(J.testo(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'spie'), ',')))
    return ''.join(_o)


def m0925(c, V):
    # {{ fasce_dentro_l_allerta }}
    _o = []
    _o.append(J.testo(V['fasce_dentro_l_allerta']))
    return ''.join(_o)


def m0926(c, V):
    # {{ fasce_dentro_l_allerta != '' }}
    _o = []
    _o.append(J.testo((V['fasce_dentro_l_allerta'] != '')))
    return ''.join(_o)


def m0927(c, V):
    # {% set g = ['lunedi','martedi','mercoledi','giovedi','venerdi','sabato','domenica'][now...
    v_g = v_G = v_n = v_in1 = v_in2 = v_sp1 = v_sp2 = v_cal = v_ok1 = v_ok2 = v_altro = J.MANCANTE
    _o = []
    v_g = J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    _o.append(' ')
    v_G = J.elemento(['Lunedi', 'Martedi', 'Mercoledi', 'Giovedi', 'Venerdi', 'Sabato', 'Domenica'], J.chiama(J.attributo(c.now(), 'weekday')))
    _o.append(' ')
    v_n = J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M')
    _o.append(' ')
    v_in1 = ((J.leggi(v_n, 'n') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.leggi(v_g, 'g'))), slice(0, 5, None))) and (J.leggi(v_n, 'n') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.leggi(v_g, 'g'))), slice(0, 5, None))))
    _o.append(' ')
    v_in2 = ((J.leggi(v_n, 'n') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.leggi(v_g, 'g'), '_2')), slice(0, 5, None))) and (J.leggi(v_n, 'n') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.leggi(v_g, 'g'), '_2')), slice(0, 5, None))))
    _o.append(' ')
    v_sp1 = c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_1'), 'on')
    _o.append(' ')
    v_sp2 = c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), J.leggi(v_g, 'g'), '_2'), 'on')
    _o.append(' ')
    v_cal = c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')
    _o.append(' ')
    v_ok1 = (c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.leggi(v_G, 'G'))
    _o.append(' ')
    v_ok2 = (c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.leggi(v_G, 'G'))
    _o.append(' ')
    v_altro = J.namespace(sp=False)
    _o.append(' ')
    for v_d_1 in (_x for _x in ['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'] for v_d_1 in [_x] if (v_d_1 != J.leggi(v_g, 'g'))):
        J.imposta_ns(J.leggi(v_altro, 'altro'), 'sp', ((J.attributo(J.leggi(v_altro, 'altro'), 'sp') or c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), v_d_1, '_1'), 'on')) or c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_calendario_'), v_d_1, '_2'), 'on')))
    _o.extend((' ', J.testo(((((J.attributo(J.leggi(v_altro, 'altro'), 'sp') or (J.leggi(v_sp1, 'sp1') and (not J.leggi(v_in1, 'in1')))) or (J.leggi(v_sp2, 'sp2') and (not J.leggi(v_in2, 'in2')))) or (((J.leggi(v_cal, 'cal') and J.leggi(v_ok1, 'ok1')) and J.leggi(v_in1, 'in1')) and (not J.leggi(v_sp1, 'sp1')))) or (((J.leggi(v_cal, 'cal') and J.leggi(v_ok2, 'ok2')) and J.leggi(v_in2, 'in2')) and (not J.leggi(v_sp2, 'sp2')))))))
    return ''.join(_o)


def m0928(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0']...
    v_s = v_chiavi = v_inizio = v_fine = v_ora = v_r = v_t_inizio = v_ns = J.MANCANTE
    _o = []
    v_s = (J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0'])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_fine = c.oggetto(c.N('sensor.vmc_master_congelamento_verifica_soglia'))
    v_ora = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_t_inizio = (J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_inizio, 'inizio'))) else 0)
    v_ns = J.namespace(memoria='', letta=False)
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if ((J.leggi(v_ora, 'ora') <= J.f_float(v_x_1, 0) < J.leggi(v_t_inizio, 't_inizio')) and ((J.leggi(v_t_inizio, 't_inizio') - J.f_float(v_x_1, 0)) >= 0.05)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'letta', True)
    if (((((J.elemento(J.leggi(v_s, 's'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and ((((J.leggi(v_ora, 'ora') > J.leggi(v_t_inizio, 't_inizio')) and ((J.elemento(J.leggi(v_s, 's'), 0) != '00000') or ((not J.t_none(J.leggi(v_fine, 'fine'))) and (J.leggi(v_ora, 'ora') > J.as_timestamp(J.attributo(J.leggi(v_fine, 'fine'), 'last_changed'), 0))))) or (((((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and ((J.elemento(J.leggi(v_s, 's'), 0) != '00000') or (J.leggi(v_ora, 'ora') < J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1)))) and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.leggi(v_ora, 'ora')) <= 12)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'letta')))) or ((J.elemento(J.leggi(v_s, 's'), 3) == 'congelamento') and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_s, 's'), 0)))))
    return ''.join(_o)


def m0929(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ scelta_fine_congelamento ~ '_congelament...
    _o = []
    _o.append(J.testo(J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['scelta_fine_congelamento'], '_congelamento')))
    return ''.join(_o)


def m0930(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento'), c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('binary_sensor.vmc_master_spia_velocita_'), V['scelta_fine_congelamento'], '_congelamento')), ',')))
    return ''.join(_o)


def m0931(c, V):
    # {{ scelta_fine_congelamento != '' }}
    _o = []
    _o.append(J.testo((V['scelta_fine_congelamento'] != '')))
    return ''.join(_o)


def m0932(c, V):
    # {{ states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'off' ...
    _o = []
    _o.append(J.testo((((((((((c.states(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'off'))))
    return ''.join(_o)


def m0933(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_0_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0_congelamento')) == 'on')))
    return ''.join(_o)


def m0934(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc'), 'on'))) and (not c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))) and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'on')))))
    return ''.join(_o)


def m0935(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_1_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_congelamento')) == 'on')))
    return ''.join(_o)


def m0936(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_2_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0937(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_2_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_2_congelamento')) == 'on')))
    return ''.join(_o)


def m0938(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_3_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0939(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_3_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_3_congelamento')) == 'on')))
    return ''.join(_o)


def m0940(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_4_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0941(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_4_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_4_congelamento')) == 'on')))
    return ''.join(_o)


def m0942(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0943(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione_congelamento')) == 'on')))
    return ''.join(_o)


def m0944(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_notturna_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0945(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_notturna_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna_congelamento')) == 'on')))
    return ''.join(_o)


def m0946(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') and not is_state('input_bo...
    _o = []
    _o.append(J.testo((c.is_state(c.N('binary_sensor.vmc_master_spia_co2_o_voc'), 'on') and (not c.is_state(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_co2_o_voc'), 'on')))))
    return ''.join(_o)


def m0947(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')== 'on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_congelamento')) == 'on')))
    return ''.join(_o)


def m0948(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programm...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on'))))
    return ''.join(_o)


def m0949(c, V):
    # {{states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programm...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))))
    return ''.join(_o)


def m0950(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and (((((((((((((c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2'), 'on'))))))
    return ''.join(_o)


def m0951(c, V):
    # {{ not (states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velo...
    _o = []
    _o.append(J.testo((not (((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) and (J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) != '00000'))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')))))
    return ''.join(_o)


def m0952(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')))
    return ''.join(_o)


def m0953(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))
    return ''.join(_o)


def m0954(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on')))
    return ''.join(_o)


def m0955(c, V):
    # {{ states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_program...
    _o = []
    _o.append(J.testo((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')))
    return ''.join(_o)


def m0956(c, V):
    # {{ trigger.from_state is not none and trigger.to_state is not none and trigger.from_sta...
    _o = []
    _o.append(J.testo(((((not J.t_none(J.attributo(V['trigger'], 'from_state'))) and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) and (J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'attributes'), 'options') != J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'attributes'), 'options'))) and (J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'context'), 'id') in J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_aperture_finestra_opzioni')), 'split'))))))
    return ''.join(_o)


def m0957(c, V):
    # {{ repeat.item }}
    _o = []
    _o.append(J.testo(J.attributo(V['repeat'], 'item')))
    return ''.join(_o)


def m0958(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0959(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzione_finestra_audio'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0960(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0961(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('switch.vmc_master_opzioni_calendario_main'), c.N('switch.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('switch.vmc_master_opzioni_calendario'), c.N('switch.vmc_master_opzioni_punto_di_rugiada'), c.N('switch.vmc_master_opzioni_scelta_sensori'), c.N('switch.vmc_master_opzioni_elementi_chimici'), c.N('switch.vmc_master_opzione_finestra_audio')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0962(c, V):
    # VMC "{{ states('sensor.vmc_master_nome_status') }}"
    _o = []
    _o.extend(('VMC "', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '"'))
    return ''.join(_o)


def m0963(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_external_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))), ' °C\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0964(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_internal_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))), ' °C\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0965(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_external_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0966(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_internal_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0967(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_co2_internal_entity') }} Impiega...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_co2_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_co2_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_co2_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nData ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0968(c, V):
    # Non Disponibile: {{ states('input_select.vmc_master_selected_notification_device') }} I...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('select.vmc_master_selected_notification_device'))), "\nImpiegato per l'Invio delle Notifiche sul cellulare: le notifiche non vengono inviate. Scegliere di nuovo il dispositivo in Opzioni - Sensori da Selezionare, voce «Seleziona Dispositivo per Invio Notifica».\nData ", J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0969(c, V):
    # Avviso ogni 24 ore: Verificare Filtro, data {{ now().strftime('%d-%m-%Y') }}, ore {{ no...
    _o = []
    _o.extend(('Avviso ogni 24 ore: Verificare Filtro, data ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ', ore ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m0970(c, V):
    # {{ ( states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')=='Veri...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Verificare Filtro') and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line'))))
    return ''.join(_o)


def m0971(c, V):
    # {{ states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')=='Verifi...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Verificare Filtro') and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on'))))
    return ''.join(_o)


def m0972(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0973(c, V):
    # {{ (states('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_progra...
    _o = []
    _o.append(J.testo((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) and (c.states(c.N('select.vmc_master_speed_umidita')) != 'Velocità 0'))))
    return ''.join(_o)


def m0974(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0975(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 0' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 0')))
    return ''.join(_o)


def m0976(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 1' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 1')))
    return ''.join(_o)


def m0977(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0978(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 2' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 2')))
    return ''.join(_o)


def m0979(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0980(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 3' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 3')))
    return ''.join(_o)


def m0981(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0982(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Velocità 4' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Velocità 4')))
    return ''.join(_o)


def m0983(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0984(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Notturna' }}
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_speed_umidita')) == 'Notturna')))
    return ''.join(_o)


def m0985(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)


def m0986(c, V):
    # {{ states('input_select.vmc_master_speed_umidita') == 'Free Cool./Heat.' and not ( stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('select.vmc_master_speed_umidita')) == 'Free Cool./Heat.') and (not (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) in ['Allerta Free Heating Programmato (Raffrescamento Arrestato)', 'Allerta Free Heating Programmato (Raffrescamento in atto)', 'Allerta Free Heating Programmato (Raffrescamento in atto, Presenza di Inquinanti)', 'Allerta Free Heating Programmato (Raffrescamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato)', 'Allerta Free Cooling Programmato (Riscaldamento Arrestato, Presenza di Inquinanti)', 'Allerta Free Cooling Programmato (Riscaldamento in atto, Presenza di Inquinanti)', 'Allerta Raffrescamento in atto', 'Allerta Riscaldamento in atto', 'Allerta Riscaldamento in atto, Presenza di Inquinanti', 'Allerta Raffrescamento in atto, Presenza di Inquinanti', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento)', 'Non Avviare in Velocità Free Heating Programmato (Allerta Raffrescamento, Presenza di Inquinanti)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento)', 'Non Avviare in Velocità Free Cooling Programmato (Allerta Riscaldamento, Presenza di Inquinanti)'])))))
    return ''.join(_o)


def m0987(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo(((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or ((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0)) or ((J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|'), 0) == '00000') and (J.f_round((J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) - J.f_float(V['ora_prima_del_comando'], 0)), 1) == 0)))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or ((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), 'on')) and c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and ((((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))), slice(0, 5, None)))) or (((c.states(c.N('sensor.vmc_master_status_accensione_vmc_tramite_calendario_2')) == J.f_capitalize(J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') >= J.elemento(c.states(J.concat(c.N('time.vmc_master_accensione_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))) and (J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M') < J.elemento(c.states(J.concat(c.N('time.vmc_master_spegnimento_'), J.elemento(['lunedi', 'martedi', 'mercoledi', 'giovedi', 'venerdi', 'sabato', 'domenica'], J.chiama(J.attributo(c.now(), 'weekday'))), '_2')), slice(0, 5, None)))))))))
    return ''.join(_o)
