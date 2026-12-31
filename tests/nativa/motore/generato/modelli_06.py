"""Modelli Jinja del package, tradotti in Python (parte 6 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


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
        v_mai_letto = (((((((J.leggi(v_ora_scadere, 'ora_scadere') > 0) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == J.leggi(v_v, 'v'))) and (0 < J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) <= J.leggi(v_ora_scadere, 'ora_scadere'))) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_v, 'v'))), 0) < J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0))) and (J.leggi(v_letta, 'letta') == J.f_string(V['qc5_letta_allo_scadere']))) and (J.leggi(v_letta, 'letta') in J.leggi(v_imposti, 'imposti')))
        _o.append(J.testo((J.elemento(['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling'], J.f_int(J.leggi(v_v, 'v'))) if ((J.leggi(v_dopo_lo_scadere, 'dopo_lo_scadere') or J.leggi(v_mai_letto, 'mai_letto')) and (J.leggi(v_v, 'v') != J.leggi(v_letta, 'letta'))) else '')))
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
