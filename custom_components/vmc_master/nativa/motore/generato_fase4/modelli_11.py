"""Modelli Jinja del package, tradotti in Python (parte 11 di 12).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m1132(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1133(c, V):
    # {{ not (senza_avvisi | default(false)) and state_attr('input_select.vmc_master_selected...
    _o = []
    _o.append(J.testo(((not J.f_default(V['senza_avvisi'], False)) and (J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))) > 0))))
    return ''.join(_o)


def m1134(c, V):
    # {% set last_co2_interna_entity = states('input_text.vmc_master_last_co2_internal_entity...
    v_last_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_last_co2_interna_entity = c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Entità CO₂ Interna'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_co2_interna_entity, 'last_co2_interna_entity') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1135(c, V):
    # {{ states('input_select.vmc_master_selected_co2_internal_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_co2_internal_entity'))))
    return ''.join(_o)


def m1136(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1137(c, V):
    # {% set selected_co2_interna_entity = states('input_select.vmc_master_selected_co2_inter...
    v_selected_co2_interna_entity = v_valid_options = J.MANCANTE
    _o = []
    v_selected_co2_interna_entity = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_co2_internal_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_co2_interna_entity, 'selected_co2_interna_entity') in ['Aggiorna Elenco Entità CO₂ Interna', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1138(c, V):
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


def m1139(c, V):
    # {{ states('input_text.vmc_master_last_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_notification_device'))))
    return ''.join(_o)


def m1140(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_notification_device, 'last_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_notification_device, 'last_notification_device') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1141(c, V):
    # {{ state_attr('input_select.vmc_master_selected_notification_device', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))) > 0)))
    return ''.join(_o)


def m1142(c, V):
    # {{ not (senza_avvisi | default(false)) }}
    _o = []
    _o.append(J.testo((not J.f_default(V['senza_avvisi'], False))))
    return ''.join(_o)


def m1143(c, V):
    # {% set last_notification_device = states('input_text.vmc_master_last_notification_devic...
    v_last_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_last_notification_device = c.states(c.N('input_text.vmc_master_last_notification_device'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options'), c.test('equalto'), 'Aggiorna Elenco Dispositivi per Invio Notifica'))
    _o.extend((' ', J.testo(((((J.leggi(v_last_notification_device, 'last_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_notification_device, 'last_notification_device') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_status_vmc')) == 'on')))))
    return ''.join(_o)


def m1144(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_notification_device'))))
    return ''.join(_o)


def m1145(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_notification_device, 'selected_notification_device') not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1146(c, V):
    # {% set selected_notification_device = states('input_select.vmc_master_selected_notifica...
    v_selected_notification_device = v_valid_options = J.MANCANTE
    _o = []
    v_selected_notification_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_notification_device'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_notification_device, 'selected_notification_device') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_notification_device, 'selected_notification_device') in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1147(c, V):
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


def m1148(c, V):
    # {{ states('input_text.vmc_master_last_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('input_text.vmc_master_last_media_player_entity'))))
    return ''.join(_o)


def m1149(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_last_mp, 'last_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_last_mp, 'last_mp') not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1150(c, V):
    # {{ state_attr('input_select.vmc_master_selected_media_player_entity', 'options') | reje...
    _o = []
    _o.append(J.testo((J.f_count(J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))) > 0)))
    return ''.join(_o)


def m1151(c, V):
    # {% set last_mp = states('input_text.vmc_master_last_media_player_entity') %} {% set val...
    v_last_mp = v_valid_options = J.MANCANTE
    _o = []
    v_last_mp = c.states(c.N('input_text.vmc_master_last_media_player_entity'))
    _o.append(' ')
    v_valid_options = J.f_list(J.f_reject(c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options'), c.test('equalto'), 'Aggiorna Elenco Media Player'))
    _o.extend(('\n', J.testo(((((J.leggi(v_last_mp, 'last_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_last_mp, 'last_mp') in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])) and (c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line')) and (c.states(c.N('switch.vmc_master_notifica_audio')) == 'on')))))
    return ''.join(_o)


def m1152(c, V):
    # {{ states('input_select.vmc_master_selected_media_player_entity') }}
    _o = []
    _o.append(J.testo(c.states(c.N('select.vmc_master_selected_media_player_entity'))))
    return ''.join(_o)


def m1153(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') in J.leggi(v_valid_options, 'valid_options')) and (J.leggi(v_selected_mp, 'selected_mp') not in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1154(c, V):
    # {% set selected_mp = states('input_select.vmc_master_selected_media_player_entity') %} ...
    v_selected_mp = v_valid_options = J.MANCANTE
    _o = []
    v_selected_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_valid_options = c.state_attr(c.N('select.vmc_master_selected_media_player_entity'), 'options')
    _o.extend((' ', J.testo(((J.leggi(v_selected_mp, 'selected_mp') not in J.leggi(v_valid_options, 'valid_options')) or (J.leggi(v_selected_mp, 'selected_mp') in ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))))
    return ''.join(_o)


def m1155(c, V):
    # notify.mobile_app_{{ states('input_select.vmc_master_selected_notification_device') }}
    _o = []
    _o.extend(('notify.mobile_app_', J.testo(c.states(c.N('select.vmc_master_selected_notification_device')))))
    return ''.join(_o)


def m1156(c, V):
    # VMC {{ states('sensor.vmc_master_nome_status') }}
    _o = []
    _o.extend(('VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status')))))
    return ''.join(_o)


def m1157(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_external_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1158(c, V):
    # {% set device = states('input_select.vmc_master_selected_notification_device') %} {% se...
    v_device = v_invalid_device = J.MANCANTE
    _o = []
    v_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_invalid_device = ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.extend((' ', J.testo((J.leggi(v_device, 'device') not in J.leggi(v_invalid_device, 'invalid_device')))))
    return ''.join(_o)


def m1159(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_temp_internal_entity') }} Impieg...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_temp_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_temp_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_temp_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_temp_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))), ' °C\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1160(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_external_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_external_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_esterna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_esterna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_esterna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1161(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_humidity_internal_entity') }} Im...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_humidity_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_umidita_interna_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_umidita_interna_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_umidita_interna_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1162(c, V):
    # Non Disponibile: {{ states('input_text.vmc_master_last_co2_internal_entity') }} Impiega...
    _o = []
    _o.extend(('Non Disponibile: ', J.testo(c.states(c.N('input_text.vmc_master_last_co2_internal_entity'))), '\nImpiegato per il rilevamento: ', J.testo((c.state_attr(c.N('sensor.vmc_master_co2_status'), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.N('sensor.vmc_master_co2_status')) or ''), ' ', ((c.entity_name(c.N('sensor.vmc_master_co2_status')) or '') if J.t_defined(c.entity_name) else ''))))), '\nIn sostituzione si usa la sonda della VMC, senza Offset: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1163(c, V):
    # Avviso ogni 24 ore: Verificare Filtro Data: {{ now().strftime('%d-%m-%Y') }} Ora: {{ no...
    _o = []
    _o.extend(('Avviso ogni 24 ore: Verificare Filtro\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1164(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') }...
    _o = []
    _o.extend((J.testo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'))), ': in data ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' alle ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S')), '\nLivello di Concentrazione CO₂: ', J.testo(c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm\nLivello di Concentrazione VOC: ', J.testo(c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_voc_status'))), ' ppb\nSuperamento Lim. Δ Punto di Rugiada: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_pdr'))), '\nLivello di Umidità Interna: ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))), ' %\nImpiego Free H./C.: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'))), '\nVMC Sensori Int. Δ Temp. > 23 [°C] ?: ', J.testo(c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia'))), '\nVMC Congelamento ≤ -18 [°C] Temp. Esterna ?: ', J.testo(c.states(c.N('sensor.vmc_master_congelamento_verifica_soglia'))), '\nVerifica Black-Out: ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_black_out')))))
    return ''.join(_o)


def m1165(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') not in ["Aggiorna Ele...
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_selected_notification_device')) not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m1166(c, V):
    # {{ states('input_select.vmc_master_selected_notification_device') not in ["Aggiorna Ele...
    _o = []
    _o.append(J.testo((c.states(c.N('select.vmc_master_selected_notification_device')) not in ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile'])))
    return ''.join(_o)


def m1167(c, V):
    # Errore Media Player: {{ states('input_text.vmc_master_last_media_player_entity') }} non...
    _o = []
    _o.extend(('Errore Media Player: ', J.testo(c.states(c.N('input_text.vmc_master_last_media_player_entity'))), ' non disponibile.\nImpiegato per la riproduzione Audio sul Media Player: ', J.testo((c.timer.state_attr(c.states(c.N('select.vmc_master_selected_media_player_entity')), 'friendly_name') or J.f_trim(J.concat((c.device_name(c.states(c.N('select.vmc_master_selected_media_player_entity'))) or ''), ' ', ((c.entity_name(c.states(c.N('select.vmc_master_selected_media_player_entity'))) or '') if J.t_defined(c.entity_name) else ''))))), '\nData: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%d-%m-%Y')), ' Ora: ', J.testo(J.chiama(J.attributo(c.now(), 'strftime'), '%H:%M:%S'))))
    return ''.join(_o)


def m1168(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid_mp = v_device = v_invalid_device = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid_mp = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_device = c.states(c.N('select.vmc_master_selected_notification_device'))
    _o.append(' ')
    v_invalid_device = ['Aggiorna Elenco Dispositivi per Invio Notifica', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.extend((' ', J.testo((J.leggi(v_device, 'device') not in J.leggi(v_invalid_device, 'invalid_device')))))
    return ''.join(_o)


def m1169(c, V):
    # {{ not (mantieni_pannelli | default(false) | bool) }}
    _o = []
    _o.append(J.testo((not J.f_bool(J.f_default(V['mantieni_pannelli'], False)))))
    return ''.join(_o)


def m1170(c, V):
    # {{ state_attr('automation.automazione_vmc_master', 'current') | int(0) == 0 }}
    _o = []
    _o.append(J.testo((J.f_int(c.state_attr(c.N('automation.automazione_vmc_master'), 'current'), 0) == 0)))
    return ''.join(_o)


def m1171(c, V):
    # {{ is_state('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')))
    return ''.join(_o)


def m1172(c, V):
    # {{ is_state('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia'), 'on')))
    return ''.join(_o)


def m1173(c, V):
    # {{ delta_in_corso }}
    _o = []
    _o.append(J.testo(V['delta_in_corso']))
    return ''.join(_o)


def m1174(c, V):
    # {{ congelamento_in_corso }}
    _o = []
    _o.append(J.testo(V['congelamento_in_corso']))
    return ''.join(_o)


def m1175(c, V):
    # {{ not delta_in_corso and not congelamento_in_corso and states('sensor.vmc_master_statu...
    _o = []
    _o.append(J.testo((((not V['delta_in_corso']) and (not V['congelamento_in_corso'])) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != 'Velocità 0'))))
    return ''.join(_o)


def m1176(c, V):
    # {{ (comando_non_eseguito_dalle | default(0) | float(0)) == 0 or (states.sensor.vmc_mast...
    _o = []
    _o.append(J.testo(((J.f_float(J.f_default(V['comando_non_eseguito_dalle'], 0), 0) == 0) or ((not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) and (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) <= J.f_float(V['comando_non_eseguito_dalle'], 0))))))
    return ''.join(_o)


def m1177(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1178(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsiglia l...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')))))
    return ''.join(_o)


def m1179(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1180(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsiglia l...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (not ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta'))))))
    return ''.join(_o)


def m1181(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsiglia l...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") and ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')))))
    return ''.join(_o)


def m1182(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsiglia l...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") and (not ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta'))))))
    return ''.join(_o)


def m1183(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')))
    return ''.join(_o)


def m1184(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')=='on'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))
    return ''.join(_o)


def m1185(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')=='off'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))
    return ''.join(_o)


def m1186(c, V):
    # {{ states('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')=='off'}}
    _o = []
    _o.append(J.testo((c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')))
    return ''.join(_o)


def m1187(c, V):
    # {{(states('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')== 'off' ...
    _o = []
    _o.append(J.testo(((c.states(c.N('binary_sensor.vmc_master_congelamento_verifica_soglia_valore_spia')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_delta_temp_verifica_soglia_valore_spia')) == 'off'))))
    return ''.join(_o)


def m1188(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1189(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1190(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Velocità ...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1191(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Notturna'...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1192(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Iperventi...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1193(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Heating Programmato') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1194(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato') == 'Free Cool...
    _o = []
    _o.append(J.testo((((((((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling') and ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) != V['vel_prima_del_comando']) or ((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) if (not c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable')) else J.f_float(c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'ora_ultima_lettura_riuscita'), 0)) > J.f_float(V['ora_prima_del_comando'], 0)))) or ((V['vel_prima_del_comando'] not in ['Non disponibile', 'unknown', 'unavailable', '']) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) not in [V['vel_prima_del_comando'], 'Non disponibile', 'unknown', 'unavailable', '']))) or (J.f_float(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0']), 1), 0) > J.f_float(V['ora_prima_del_comando'], 0))) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'OFF-Line') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ip_interfaccia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32)))) or (c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))))))
    return ''.join(_o)


def m1195(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Heating Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1196(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') == "Free ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Heating')))
    return ''.join(_o)


def m1197(c, V):
    # {{ (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsiglia ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')) and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))))
    return ''.join(_o)


def m1198(c, V):
    # {{ (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')=="Se ne sconsiglia ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'on')) and ((not ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta'))) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))))
    return ''.join(_o)


def m1199(c, V):
    # {{ (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsiglia ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')) and (((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta')) and (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'on')))))
    return ''.join(_o)


def m1200(c, V):
    # {{ (states('sensor.vmc_master_punto_di_rugiada_verifica_confronto')!="Se ne sconsiglia ...
    _o = []
    _o.append(J.testo((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego") or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) == 'off')) and ((not ((c.states(c.N('sensor.vmc_master_alert_monitoraggio_co2')) == 'Allerta') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_voc')) == 'Allerta'))) or (c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc')) == 'off')))))
    return ''.join(_o)


def m1201(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Cooling Programmato') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) != 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1202(c, V):
    # {{ states('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_inte...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato') or (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')) == 'Nessuna Allerta Free Cooling Programmato, Presenza di Inquinanti'))))
    return ''.join(_o)


def m1203(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') == "Free ...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) == 'Free Cooling')))
    return ''.join(_o)


def m1204(c, V):
    # {{ states('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling') not in ["...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling')) not in ['Free Heating', 'Free Cooling'])))
    return ''.join(_o)


def m1205(c, V):
    # {{ (is_state('sensor.vmc_master_status_ventola', 'unavailable') and (now() - states.sen...
    _o = []
    _o.append(J.testo((((c.is_state(c.N('sensor.vmc_master_status_ventola'), 'unavailable') and (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_rilevazione')), 32))) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and c.is_state(c.N('binary_sensor.vmc_master_spia_calendario_black_out'), 'off'))))
    return ''.join(_o)


def m1206(c, V):
    # {{ states('input_number.vmc_master_audio_volume') | float(0.5) }}
    _o = []
    _o.append(J.testo(J.f_float(c.states(c.N('number.vmc_master_audio_volume')), 0.5)))
    return ''.join(_o)


def m1207(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} la Velocità Attuale è: {{states...
    v_registrata = J.MANCANTE
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  la Velocità Attuale è: ', J.testo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')))))
    v_registrata = c.states(c.N('sensor.vmc_master_velocita_registrata'))
    if (J.leggi(v_registrata, 'registrata') not in ['Nessuna', 'unknown', 'unavailable', '']):
        _o.extend((', Velocità Memorizzata a fine allerta: ', J.testo(J.f_replace(J.leggi(v_registrata, 'registrata'), ' · ', ', '))))
    return ''.join(_o)


def m1208(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_status_velocita')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_status_velocita')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1209(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% set congelamento = states('s...
    v_congelamento = v_congelamento_vmc = J.MANCANTE
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    v_congelamento = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), default=None)
    _o.append(' ')
    v_congelamento_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), default=None)
    _o.append(' ')
    if (((not J.t_none(J.leggi(v_congelamento, 'congelamento'))) and (J.leggi(v_congelamento, 'congelamento') <= (-18))) or ((not J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') <= (-18)))):
        _o.append('\n  Allerta Congelamento, Arresto della VMC\n')
    else:
        _o.append('\n  Allerta Congelamento Prossimo, si consiglia di Arrestare la VMC o di Non Avviare la VMC\n')
    return ''.join(_o)


def m1210(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1211(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Congelamento
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Congelamento'))
    return ''.join(_o)


def m1212(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_congelamento')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1213(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% if states('sensor.vmc_master...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    if (c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si'):
        _o.append('\n  Allerta Differenza tra temperatura interna ed esterna ha superato i 23 °C\n')
    else:
        _o.append('\n  Allerta Differenza tra temperatura interna ed esterna si sta avvicinando a valori superiori a 23 °C.\n')
    return ''.join(_o)


def m1214(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1215(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Differenza tra ...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Differenza tra temperatura interna ed esterna superiore ai 23 °C'))
    return ''.join(_o)


def m1216(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_differenza_temp_int_est')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1217(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Anidride Carbonica, {{s...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Anidride Carbonica,  ', J.testo(c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_co2_status'))), ' ppm'))
    return ''.join(_o)


def m1218(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('sensor.vmc_master_co2_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1219(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Anidride Carbonica
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Anidride Carbonica'))
    return ''.join(_o)


def m1220(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Composti Organici Volat...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Composti Organici Volatili,  ', J.testo(c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia'))), ', ', J.testo(c.states(c.N('sensor.vmc_master_voc_status'))), ' ppb'))
    return ''.join(_o)


def m1221(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo(((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('sensor.vmc_master_voc_status_verifica_soglia')) != '-')) and (c.states(c.N('switch.vmc_master_notifica_allerta_inquinanti')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1222(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Composti Organi...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Composti Organici Volatili'))
    return ''.join(_o)


def m1223(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {% if is_state('sensor.vmc_mast...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  '))
    if c.is_state(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'), 'Velocità 0'):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, si consiglia di Non Avviare la VMC\n')
    elif c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'off'):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, si consiglia di Arrestare la VMC\n')
    elif (c.is_state(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), 'on') and (c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta'))):
        _o.append('\n  Allerta Superamento del Punto di Rugiada, la VMC resta in funzione per la presenza di Inquinanti\n')
    else:
        _o.append('\n  Allerta Superamento del Punto di Rugiada, Arresto della VMC\n')
    return ''.join(_o)


def m1224(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_pdr')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_pdr')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1225(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Superamento del...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Superamento del Punto di Rugiada'))
    return ''.join(_o)


def m1226(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} {{ states('sensor.vmc_master_al...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), ' ', J.testo(c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi')))))
    return ''.join(_o)


def m1227(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append(' ')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_freecooling_heating')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_freecooling_heating')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1228(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta {{ states('sensor.vmc_m...
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta ', J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status_verifica_soglia_valore')))))
    return ''.join(_o)


def m1229(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_umidita')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_umidita')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1230(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Nessuna Allerta Umidità Interna
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Nessuna Allerta Umidità Interna'))
    return ''.join(_o)


def m1231(c, V):
    # Sulla VMC {{ states('sensor.vmc_master_nome_status') }} Allerta Black-Out
    _o = []
    _o.extend(('Sulla VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  Allerta Black-Out'))
    return ''.join(_o)


def m1232(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1233(c, V):
    # VMC {{ states('sensor.vmc_master_nome_status') }} in Linea
    _o = []
    _o.extend(('VMC ', J.testo(c.states(c.N('sensor.vmc_master_nome_status'))), '  in Linea'))
    return ''.join(_o)


def m1234(c, V):
    # {% set mp = states('input_select.vmc_master_selected_media_player_entity') %} {% set in...
    v_mp = v_invalid = v_audio_interruttore = v_now_time = v_start_raw = v_end_raw = v_start_time = v_end_time = J.MANCANTE
    _o = []
    v_mp = c.states(c.N('select.vmc_master_selected_media_player_entity'))
    _o.append(' ')
    v_invalid = ['Aggiorna Elenco Media Player', '', 'sconosciuto', 'unknown', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_audio_interruttore = c.states(c.N('switch.vmc_master_notifica_audio'))
    _o.append(' ')
    v_now_time = J.chiama(J.attributo(c.now(), 'time'))
    _o.extend(('\n', ' '))
    v_start_raw = J.elemento(c.states(c.N('time.vmc_master_audio_start_time')), slice(None, 5, None))
    _o.append(' ')
    v_end_raw = J.elemento(c.states(c.N('time.vmc_master_audio_end_time')), slice(None, 5, None))
    _o.append('\n')
    v_start_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_start_raw, 'start_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_start_raw, 'start_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append(' ')
    v_end_time = (J.chiama(J.attributo(J.strptime(J.leggi(v_end_raw, 'end_raw'), '%H:%M'), 'time')) if J.t_match(J.leggi(v_end_raw, 'end_raw'), '^[0-9]{2}:[0-9]{2}$') else None)
    _o.append('\n')
    if (J.leggi(v_start_time, 'start_time') and J.leggi(v_end_time, 'end_time')):
        _o.append('\n  ')
        if (J.leggi(v_start_time, 'start_time') <= J.leggi(v_end_time, 'end_time')):
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and (J.leggi(v_start_time, 'start_time') <= J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time'))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        else:
            _o.extend(('\n    ', J.testo((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') and (J.leggi(v_mp, 'mp') not in J.leggi(v_invalid, 'invalid'))) and (J.leggi(v_audio_interruttore, 'audio_interruttore') == 'on')) and ((J.leggi(v_now_time, 'now_time') >= J.leggi(v_start_time, 'start_time')) or (J.leggi(v_now_time, 'now_time') <= J.leggi(v_end_time, 'end_time')))) and (c.states(c.N('switch.vmc_master_notifica_allerta_black_out')) == 'on'))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  false\n')
    return ''.join(_o)


def m1236(c, V):
    # "{{ states('input_text.vmc_master_nome_da_inserire') | replace('"', '') | replace('\\',...
    _o = []
    _o.extend(('"', J.testo(J.f_replace(J.f_replace(c.states(c.N('text.vmc_master_nome_da_inserire')), '"', ''), '\\', '')), '"'))
    return ''.join(_o)


def m1237(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_temp_external_entity') %} {...
    v_temp = V.get('temp', J.MANCANTE)
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_temp_external_entity'))
    _o.append(' ')
    if J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'sensor.'):
        _o.append('\n  ')
        if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))):
            _o.extend(('\n    ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    elif J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'weather.'):
        _o.append('\n  ')
        v_temp = c.timer.state_attr(J.leggi(v_entity_id, 'entity_id'), 'temperature')
        _o.append('\n  ')
        if (not J.t_none(J.leggi(v_temp, 'temp'))):
            _o.extend(('\n    ', J.testo(J.leggi(v_temp, 'temp')), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1238(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_temp_internal_entity') %} {...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_temp_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id')))):
        _o.extend(('\n  ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n'))
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1239(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_humidity_external_entity') ...
    v_hum = V.get('hum', J.MANCANTE)
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_humidity_external_entity'))
    _o.append(' ')
    if J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'sensor.'):
        _o.append('\n  ')
        if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))):
            _o.extend(('\n    ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    elif J.chiama(J.attributo(J.leggi(v_entity_id, 'entity_id'), 'startswith'), 'weather.'):
        _o.append('\n  ')
        v_hum = c.timer.state_attr(J.leggi(v_entity_id, 'entity_id'), 'humidity')
        _o.append('\n  ')
        if (not J.t_none(J.leggi(v_hum, 'hum'))):
            _o.extend(('\n    ', J.testo(J.leggi(v_hum, 'hum')), '\n  '))
        else:
            _o.append('\n    -100\n  ')
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1240(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_humidity_internal_entity') ...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_humidity_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id')))):
        _o.extend(('\n  ', J.testo(c.timer.states(J.leggi(v_entity_id, 'entity_id'))), '\n'))
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1241(c, V):
    # {% set entity_id = states('input_select.vmc_master_selected_co2_internal_entity') %} {%...
    v_entity_id = J.MANCANTE
    _o = []
    v_entity_id = c.states(c.N('select.vmc_master_selected_co2_internal_entity'))
    _o.append(' ')
    if (J.leggi(v_entity_id, 'entity_id') and (c.timer.states(J.leggi(v_entity_id, 'entity_id')) not in ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile'])):
        _o.append('\n  ')
        if (c.timer.states(J.leggi(v_entity_id, 'entity_id')) == '-'):
            _o.append('\n    0\n  ')
        else:
            _o.extend(('\n    ', J.testo((J.f_float(c.timer.states(J.leggi(v_entity_id, 'entity_id'))) if J.f_is_number(c.timer.states(J.leggi(v_entity_id, 'entity_id'))) else (-100))), '\n  '))
        _o.append('\n')
    else:
        _o.append('\n  -100\n')
    return ''.join(_o)


def m1243(c, V):
    # {% set stati = ['OFF-Line'] %} {{ 'OFF-Line' if states('sensor.vmc_master_status_ip') i...
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['OFF-Line']
    _o.extend((' ', J.testo(('OFF-Line' if (c.states(c.N('sensor.vmc_master_status_ip')) in J.leggi(v_stati, 'stati')) else 'ON-Line'))))
    return ''.join(_o)


def m1244(c, V):
    # {% if states('sensor.vmc_master_status_ip') == 'OFF-Line' %} mdi:fan-alert {% else %} m...
    _o = []
    if (c.states(c.N('sensor.vmc_master_status_ip')) == 'OFF-Line'):
        _o.append('\n  mdi:fan-alert\n')
    else:
        _o.append('\n  mdi:fan-chevron-down\n')
    return ''.join(_o)


def m1245(c, V):
    # {{ states('sensor.vmc_master_status_ip') in ['ON-Line', 'OFF-Line'] }}
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_ip')) in ['ON-Line', 'OFF-Line'])))
    return ''.join(_o)


def m1246(c, V):
    # {#- Trigger «Black-Out a Velocità 0» -#} {%- set t1 = ( ( states('sensor.vmc_master_sta...
    v_t1 = v_t2 = v_t3 = v_t4 = v_t5 = v_t6 = v_t7 = v_t8 = v_t9 = v_t10 = v_t11 = J.MANCANTE
    _o = []
    v_t1 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 0')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t2 = (((((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t3 = ((((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'on')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'off'))
    v_t4 = (((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'on')) and ((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')))
    v_t5 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 2')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t6 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 3')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t7 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 4')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t8 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Notturna')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t9 = (((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Iperventilazione')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off'))
    v_t10 = ((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Free Cooling')) and (((((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off'))) and ((((((((((((((c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off') and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off')))
    v_t11 = (((((((((((((((((((((((((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'OFF-Line') and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')) == 'Velocità 1')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_lunedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_martedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_mercoledi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_giovedi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_venerdi_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_sabato_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_1')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_calendario_domenica_2')) == 'off')) and (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc')) == 'off')) and (((((c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling')) == 'on') or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr')) == 'on')) or (c.states(c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc')) == 'on')))
    _o.append(J.testo(((((((((((J.leggi(v_t1, 't1') or J.leggi(v_t2, 't2')) or J.leggi(v_t3, 't3')) or J.leggi(v_t4, 't4')) or J.leggi(v_t5, 't5')) or J.leggi(v_t6, 't6')) or J.leggi(v_t7, 't7')) or J.leggi(v_t8, 't8')) or J.leggi(v_t9, 't9')) or J.leggi(v_t10, 't10')) or J.leggi(v_t11, 't11'))))
    return ''.join(_o)


def m1247(c, V):
    # {{ 'mdi:power-plug-off' if is_state('binary_sensor.vmc_master_black_out_rilevato', 'on'...
    _o = []
    _o.append(J.testo(('mdi:power-plug-off' if c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on') else 'mdi:power-plug')))
    return ''.join(_o)


def m1248(c, V):
    # {% set invalid = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"]...
    v_parts = V.get('parts', J.MANCANTE)
    v_invalid = v_vmc_nome = J.MANCANTE
    _o = []
    v_invalid = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_vmc_nome = c.states(c.N('sensor.vmc_master_nome_memorizzata'))
    _o.append(' ')
    if (J.leggi(v_vmc_nome, 'vmc_nome') in J.leggi(v_invalid, 'invalid')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_parts = J.chiama(J.attributo(J.leggi(v_vmc_nome, 'vmc_nome'), 'split'), ' ', 1)
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_parts, 'parts')) >= 2):
            _o.extend(('\n    ', J.testo(J.f_trim(J.elemento(J.leggi(v_parts, 'parts'), 1))), '\n  '))
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1249(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_codice_status = V.get('codice_status', J.MANCANTE)
    v_stati = v_valid_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_valid_stati = ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 1):
            _o.append('\n    ')
            v_codice_status = J.elemento(J.leggi(v_componenti, 'componenti'), 1)
            _o.extend(('\n    ', J.testo((J.leggi(v_codice_status, 'codice_status') if (J.leggi(v_codice_status, 'codice_status') in J.leggi(v_valid_stati, 'valid_stati')) else 'Non disponibile')), '\n  '))
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1250(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_codice = V.get('codice', J.MANCANTE)
    v_stati = v_codici = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Cooling'}
    _o.append('\n')
    if (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 1):
            _o.append('\n    ')
            v_codice = J.elemento(J.leggi(v_componenti, 'componenti'), 1)
            _o.extend(('\n    ', J.testo(J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.leggi(v_codice, 'codice'), 'Non disponibile')), '\n  '))
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1251(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 0') or ('Velocità 0' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1252(c, V):
    # {{ 'mdi:numeric-0-box' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:numeric-0-box' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 0') or (not ('Velocità 0' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1253(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 1') or ('Velocità 1' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1254(c, V):
    # {{ 'mdi:numeric-1-box' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:numeric-1-box' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 1') or (not ('Velocità 1' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1255(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 2') or ('Velocità 2' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1256(c, V):
    # {{ 'mdi:numeric-2-box' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:numeric-2-box' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 2') or (not ('Velocità 2' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1257(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 3') or ('Velocità 3' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1258(c, V):
    # {{ 'mdi:numeric-3-box' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:numeric-3-box' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 3') or (not ('Velocità 3' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1259(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 4') or ('Velocità 4' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1260(c, V):
    # {{ 'mdi:numeric-4-box' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:numeric-4-box' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Velocità 4') or (not ('Velocità 4' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1261(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Notturna') or ('Notturna' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1262(c, V):
    # {{ 'mdi:weather-night' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:weather-night' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Notturna') or (not ('Notturna' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1263(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia') =...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Iperventilazione') or ('Iperventilazione' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))))
    return ''.join(_o)


def m1264(c, V):
    # {{ 'mdi:wind-power' if states('sensor.vmc_master_status_ventola_lettura_codice_interpre...
    _o = []
    _o.append(J.testo(('mdi:wind-power' if ((c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) == 'Iperventilazione') or (not ('Iperventilazione' in J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · ')))) else 'mdi:restore')))
    return ''.join(_o)


def m1265(c, V):
    # {{ states('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia').s...
    _o = []
    _o.append(J.testo((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')), 'startswith'), 'Free') or (J.f_count(J.f_list(J.f_select(J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · '), 'match', 'Free'))) > 0))))
    return ''.join(_o)


def m1266(c, V):
    # {{ 'mdi:weather-sunny' if states('sensor.vmc_master_status_ventola_lettura_codice_inter...
    _o = []
    _o.append(J.testo(('mdi:weather-sunny' if (J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')), 'startswith'), 'Free') or (not (J.f_count(J.f_list(J.f_select(J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · '), 'match', 'Free'))) > 0))) else 'mdi:restore')))
    return ''.join(_o)


def m1267(c, V):
    # {{ 'mdi:snowflake' if states('sensor.vmc_master_status_ventola_lettura_codice_interpret...
    _o = []
    _o.append(J.testo(('mdi:snowflake' if (J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')), 'startswith'), 'Free') or (not (J.f_count(J.f_list(J.f_select(J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · '), 'match', 'Free'))) > 0))) else 'mdi:restore')))
    return ''.join(_o)


def m1268(c, V):
    # {{ 'mdi:sun-snowflake-variant' if states('sensor.vmc_master_status_ventola_lettura_codi...
    _o = []
    _o.append(J.testo(('mdi:sun-snowflake-variant' if (J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')), 'startswith'), 'Free') or (not (J.f_count(J.f_list(J.f_select(J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_velocita_registrata')), 'split'), ' · '), 'match', 'Free'))) > 0))) else 'mdi:restore')))
    return ''.join(_o)


def m1269(c, V):
    # {{ states('sensor.vmc_master_status_sensori_lettura_codice_interpretato') == 'Accesi' }}
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_sensori_lettura_codice_interpretato')) == 'Accesi')))
    return ''.join(_o)


def m1270(c, V):
    # {{ states('sensor.vmc_master_status_sensori_lettura_codice_interpretato') == 'Spenti' }}
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_sensori_lettura_codice_interpretato')) == 'Spenti')))
    return ''.join(_o)


def m1271(c, V):
    # {{ states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato') in ['Acc...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) in ['Acceso', 'Verificare Filtro'])))
    return ''.join(_o)


def m1272(c, V):
    # {{ 'mdi:air-filter' if states('sensor.vmc_master_status_led_pannello_lettura_codice_int...
    _o = []
    _o.append(J.testo(('mdi:air-filter' if (c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Verificare Filtro') else 'mdi:led-on')))
    return ''.join(_o)


def m1273(c, V):
    # {{ states('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato') == 'Spen...
    _o = []
    _o.append(J.testo((c.states(c.N('sensor.vmc_master_status_led_pannello_lettura_codice_interpretato')) == 'Spento')))
    return ''.join(_o)


def m1274(c, V):
    # {%- set mese_free = states('sensor.vmc_master_status_mese_corrente_freeheating_o_freeco...
    v_mese_free = v_nome_free = v_nomi = v_annullata = v_att = v_att_k = v_allerte = v_ns = J.MANCANTE
    _o = []
    v_mese_free = c.states(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'))
    v_nome_free = (J.leggi(v_mese_free, 'mese_free') if ((J.leggi(v_mese_free, 'mese_free') in ['Free Heating', 'Free Cooling']) and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling')) != '[Non Calcolabile]')) else 'Free Heat./Cool.')
    v_nomi = {'0': 'Velocità 0', '1': 'Velocità 1', '2': 'Velocità 2', '3': 'Velocità 3', '4': 'Velocità 4', 'notturna': 'Notturna', 'iperventilazione': 'Iperventilazione', 'freecooling': J.leggi(v_nome_free, 'nome_free')}
    v_annullata = (c.timer.is_state(c.N('timer.vmc_master_countdown_free_heating_annullamento'), 'active') or c.timer.is_state(c.N('timer.vmc_master_countdown_free_cooling_annullamento'), 'active'))
    v_att = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'))
    v_att_k = ('freecooling' if J.chiama(J.attributo(J.leggi(v_att, 'att'), 'startswith'), 'Free') else ('notturna' if (J.leggi(v_att, 'att') == 'Notturna') else ('iperventilazione' if (J.leggi(v_att, 'att') == 'Iperventilazione') else J.f_replace(J.leggi(v_att, 'att'), 'Velocità ', ''))))
    v_allerte = [['Congelamento', c.N('binary_sensor.vmc_master_spia_velocita_{}_congelamento'), J.f_list(J.chiama(J.attributo(J.leggi(v_nomi, 'nomi'), 'keys')))], ['Δ Temp.', c.N('binary_sensor.vmc_master_spia_velocita_{}_delta_temp_verifica_soglia_valore'), J.f_list(J.chiama(J.attributo(J.leggi(v_nomi, 'nomi'), 'keys')))], ['Inquinanti', c.N('binary_sensor.vmc_master_spia_velocita_{}_co2_o_voc'), ['0']], ['Inquinanti', c.N('binary_sensor.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), ['0']], ['Lim. Δ Punto di Rugiada', c.N('binary_sensor.vmc_master_spia_velocita_{}_un_solo_avvio'), J.f_list(J.chiama(J.attributo(J.leggi(v_nomi, 'nomi'), 'keys')))], ['Lim. Δ Punto di Rugiada', c.N('binary_sensor.vmc_master_spia_velocita_1_co2_o_voc_pdr'), ['0']], ['Avviso Free Cooling', c.N('binary_sensor.vmc_master_spia_velocita_{}_un_solo_avvio_per_programmazione_freecooling'), ['freecooling'], 'Free Cooling'], ['Avviso Free Heating', c.N('binary_sensor.vmc_master_spia_velocita_{}_un_solo_avvio_per_programmazione_freeheating'), ['freecooling'], 'Free Heating'], ['Umidità', c.N('binary_sensor.vmc_master_spia_umidita_velocita_{}'), J.f_list(J.chiama(J.attributo(J.leggi(v_nomi, 'nomi'), 'keys')))], ['Black-Out', c.N('binary_sensor.vmc_master_spia_velocita_{}'), J.f_list(J.chiama(J.attributo(J.leggi(v_nomi, 'nomi'), 'keys')))]]
    v_ns = J.namespace(righe=[], viste=[])
    for v_a_1 in J.leggi(v_allerte, 'allerte'):
        for v_k_2 in J.elemento(v_a_1, 2):
            if (((c.timer.is_state(J.f_replace(J.elemento(v_a_1, 1), '{}', v_k_2), 'on') and (v_k_2 != J.leggi(v_att_k, 'att_k'))) and (v_k_2 not in J.attributo(J.leggi(v_ns, 'ns'), 'viste'))) and (not ((J.f_count(v_a_1) > 3) and J.leggi(v_annullata, 'annullata')))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'righe', (J.attributo(J.leggi(v_ns, 'ns'), 'righe') + [(J.elemento(v_a_1, 3) if (J.f_count(v_a_1) > 3) else J.elemento(J.leggi(v_nomi, 'nomi'), v_k_2))]))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'viste', (J.attributo(J.leggi(v_ns, 'ns'), 'viste') + [v_k_2]))
    _o.append(J.testo((J.elemento(J.f_join(J.attributo(J.leggi(v_ns, 'ns'), 'righe'), ' · '), slice(None, 255, None)) if ((J.f_count(J.attributo(J.leggi(v_ns, 'ns'), 'righe')) > 0) and (J.leggi(v_att, 'att') != 'Non disponibile')) else 'Nessuna')))
    return ''.join(_o)


def m1275(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_codici = V.get('codici', J.MANCANTE)
    v_componenti = V.get('componenti', J.MANCANTE)
    v_codice = V.get('codice', J.MANCANTE)
    v_stati = v_codici_base = v_free_h_c = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_codici_base = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Cooling'}
    _o.append('\n')
    v_free_h_c = c.states(c.N('sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling'))
    _o.append(' ')
    if (c.is_state(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'), 'Free Heating') and (J.leggi(v_free_h_c, 'free_h_c') != '[Non Calcolabile]')):
        _o.append('\n  ')
        v_codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Heating'}
        _o.append('\n')
    elif (c.is_state(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'), 'Free Cooling') and (J.leggi(v_free_h_c, 'free_h_c') != '[Non Calcolabile]')):
        _o.append('\n  ')
        v_codici = J.leggi(v_codici_base, 'codici_base')
        _o.append('\n')
    elif (c.is_state(c.N('sensor.vmc_master_status_mese_corrente_freeheating_o_freecooling'), 'Disabilitata') or (J.leggi(v_free_h_c, 'free_h_c') == '[Non Calcolabile]')):
        _o.append('\n  ')
        v_codici = {'00000': 'Velocità 0', '00001': 'Velocità 1', '00002': 'Velocità 2', '00003': 'Velocità 3', '00004': 'Velocità 4', '00005': 'Iperventilazione', '00006': 'Notturna', '00007': 'Free Cool./Heat.'}
        _o.append('\n')
    else:
        _o.append('\n  ')
        v_codici = J.leggi(v_codici_base, 'codici_base')
        _o.append('\n')
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 1):
            _o.append('\n    ')
            v_codice = J.elemento(J.leggi(v_componenti, 'componenti'), 1)
            _o.extend(('\n    ', J.testo(J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.leggi(v_codice, 'codice'), 'Non disponibile')), '\n  '))
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1276(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_codice = V.get('codice', J.MANCANTE)
    v_stati = v_codici = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_codici = {'00003': 'Spenti', '00001': 'Accesi', '00002': 'Spenti', '00000': 'Accesi'}
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 4):
            _o.append('\n    ')
            v_codice = J.elemento(J.leggi(v_componenti, 'componenti'), 4)
            _o.extend(('\n    ', J.testo(J.chiama(J.attributo(J.leggi(v_codici, 'codici'), 'get'), J.leggi(v_codice, 'codice'), 'Non disponibile')), '\n  '))
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1277(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_codice = V.get('codice', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 14):
            _o.append('\n    ')
            v_codice = J.elemento(J.leggi(v_componenti, 'componenti'), 14)
            _o.append('\n    ')
            if (J.leggi(v_codice, 'codice') == '00000'):
                _o.append('\n      Spento\n    ')
            elif (J.leggi(v_codice, 'codice') == '00032'):
                _o.append('\n      Verificare Filtro\n    ')
            else:
                _o.append('\n      Acceso\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1278(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_first_digit = V.get('first_digit', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_sensori_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 2):
            _o.append('\n    ')
            v_first_digit = J.elemento(J.elemento(J.leggi(v_componenti, 'componenti'), 2), 0)
            _o.append('\n    ')
            if (J.leggi(v_first_digit, 'first_digit') == '1'):
                _o.append('\n      negativo\n    ')
            else:
                _o.append('\n      positivo\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1279(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_first_digit = V.get('first_digit', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_sensori_memorizzata')), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 1):
            _o.append('\n    ')
            v_first_digit = J.elemento(J.elemento(J.leggi(v_componenti, 'componenti'), 1), 0)
            _o.append('\n    ')
            if (J.leggi(v_first_digit, 'first_digit') == '1'):
                _o.append('\n      negativo\n    ')
            else:
                _o.append('\n      positivo\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1280(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set temp_ext...
    v_vmc = V.get('vmc', J.MANCANTE)
    v_temp_float = V.get('temp_float', J.MANCANTE)
    v_stati = v_temp_ext = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_temp_ext = c.states(c.N('sensor.vmc_master_temperatura_esterna_selezionata'))
    _o.append(' ')
    if (J.leggi(v_temp_ext, 'temp_ext') in J.leggi(v_stati, 'stati')):
        v_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), default=None)
        _o.extend(('\n  ', J.testo((J.f_round(J.leggi(v_vmc, 'vmc'), 1) if (not J.t_none(J.leggi(v_vmc, 'vmc'))) else 'Non disponibile')), '\n'))
    else:
        _o.append('\n  ')
        v_temp_float = J.f_float(J.leggi(v_temp_ext, 'temp_ext'), default=None)
        _o.append('\n  ')
        if (J.leggi(v_temp_float, 'temp_float') == None):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.extend(('\n    ', J.testo(J.f_round((J.leggi(v_temp_float, 'temp_float') + J.f_float(c.states(c.N('number.vmc_master_offset_temp_esterna')), 0)), 1)), '\n  '))
        _o.append('\n')
    return ''.join(_o)


def m1281(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set sensor_v...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_raw_temp = V.get('raw_temp', J.MANCANTE)
    v_temp_value = V.get('temp_value', J.MANCANTE)
    v_stati = v_sensor_value = v_temp_sign = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_sensor_value = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    v_temp_sign = c.states(c.N('sensor.vmc_master_temp_esterna_positivo_negativo'))
    _o.append(' ')
    if ((J.leggi(v_sensor_value, 'sensor_value') not in J.leggi(v_stati, 'stati')) and (J.leggi(v_temp_sign, 'temp_sign') in ['positivo', 'negativo'])):
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_sensor_value, 'sensor_value'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 2):
            _o.append('\n    ')
            v_raw_temp = J.elemento(J.leggi(v_componenti, 'componenti'), 2)
            _o.append('\n    ')
            if ((J.chiama(J.attributo(J.leggi(v_raw_temp, 'raw_temp'), 'isdigit')) or (J.chiama(J.attributo(J.leggi(v_raw_temp, 'raw_temp'), 'startswith'), '1') and J.chiama(J.attributo(J.elemento(J.leggi(v_raw_temp, 'raw_temp'), slice(1, None, None)), 'isdigit')))) and (not ((J.leggi(v_temp_sign, 'temp_sign') == 'negativo') and (J.f_length(J.leggi(v_raw_temp, 'raw_temp')) < 2)))):
                if (J.leggi(v_temp_sign, 'temp_sign') == 'negativo'):
                    _o.append('\n        ')
                    v_temp_value = (-J.f_float((J.f_int(J.elemento(J.leggi(v_raw_temp, 'raw_temp'), slice(1, None, None))) / 10)))
                    _o.append('\n      ')
                else:
                    _o.append('\n        ')
                    v_temp_value = J.f_float((J.f_int(J.leggi(v_raw_temp, 'raw_temp')) / 10))
                    _o.append('\n      ')
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_temp_value, 'temp_value'), 1)), '\n    '))
            else:
                _o.append('\n      Non disponibile\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    else:
        _o.append('\n  Non disponibile\n')
    return ''.join(_o)


def m1282(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set temp_int...
    v_vmc = V.get('vmc', J.MANCANTE)
    v_temp_float = V.get('temp_float', J.MANCANTE)
    v_stati = v_temp_int = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_temp_int = c.states(c.N('sensor.vmc_master_temperatura_interna_selezionata'))
    _o.append(' ')
    if (J.leggi(v_temp_int, 'temp_int') in J.leggi(v_stati, 'stati')):
        v_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_interna_status_senza_offset')), default=None)
        _o.extend(('\n  ', J.testo((J.f_round(J.leggi(v_vmc, 'vmc'), 1) if (not J.t_none(J.leggi(v_vmc, 'vmc'))) else 'Non disponibile')), '\n'))
    else:
        _o.append('\n  ')
        v_temp_float = J.f_float(J.leggi(v_temp_int, 'temp_int'), default=None)
        _o.append('\n  ')
        if (J.leggi(v_temp_float, 'temp_float') == None):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.extend(('\n    ', J.testo(J.f_round((J.leggi(v_temp_float, 'temp_float') + J.f_float(c.states(c.N('number.vmc_master_offset_temp_interna')), 0)), 1)), '\n  '))
        _o.append('\n')
    return ''.join(_o)


def m1283(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set sensor_v...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_raw_temp = V.get('raw_temp', J.MANCANTE)
    v_temp_value = V.get('temp_value', J.MANCANTE)
    v_stati = v_sensor_value = v_temp_sign = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_sensor_value = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    v_temp_sign = c.states(c.N('sensor.vmc_master_temp_interna_positivo_negativo'))
    _o.append(' ')
    if ((J.leggi(v_sensor_value, 'sensor_value') not in J.leggi(v_stati, 'stati')) and (J.leggi(v_temp_sign, 'temp_sign') in ['positivo', 'negativo'])):
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_sensor_value, 'sensor_value'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 1):
            _o.append('\n    ')
            v_raw_temp = J.elemento(J.leggi(v_componenti, 'componenti'), 1)
            _o.append('\n    ')
            if ((J.chiama(J.attributo(J.leggi(v_raw_temp, 'raw_temp'), 'isdigit')) or (J.chiama(J.attributo(J.leggi(v_raw_temp, 'raw_temp'), 'startswith'), '1') and J.chiama(J.attributo(J.elemento(J.leggi(v_raw_temp, 'raw_temp'), slice(1, None, None)), 'isdigit')))) and (not ((J.leggi(v_temp_sign, 'temp_sign') == 'negativo') and (J.f_length(J.leggi(v_raw_temp, 'raw_temp')) < 2)))):
                if (J.leggi(v_temp_sign, 'temp_sign') == 'negativo'):
                    _o.append('\n        ')
                    v_temp_value = (-J.f_float((J.f_int(J.elemento(J.leggi(v_raw_temp, 'raw_temp'), slice(1, None, None))) / 10)))
                    _o.append('\n      ')
                else:
                    _o.append('\n        ')
                    v_temp_value = J.f_float((J.f_int(J.leggi(v_raw_temp, 'raw_temp')) / 10))
                    _o.append('\n      ')
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_temp_value, 'temp_value'), 1)), '\n    '))
            else:
                _o.append('\n      Non disponibile\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    else:
        _o.append('\n  Non disponibile\n')
    return ''.join(_o)


def m1284(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% if states('s...
    v_humidity = V.get('humidity', J.MANCANTE)
    v_umidita_relativa_esterna = V.get('umidita_relativa_esterna', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_humidity = c.states(c.N('sensor.vmc_master_umidita_esterna_selezionata'))
        _o.append('\n  ')
        if J.t_none(J.f_float(J.leggi(v_humidity, 'humidity'), default=None)):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.append('\n    ')
            v_umidita_relativa_esterna = (J.f_float(J.leggi(v_humidity, 'humidity'), 0) + J.f_float(c.states(c.N('number.vmc_master_offset_umidita_esterna')), 0))
            _o.append('\n    ')
            if ((J.leggi(v_umidita_relativa_esterna, 'umidita_relativa_esterna') > 0) and (J.leggi(v_umidita_relativa_esterna, 'umidita_relativa_esterna') <= 100)):
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_umidita_relativa_esterna, 'umidita_relativa_esterna'), 1)), '\n    '))
            elif (J.leggi(v_umidita_relativa_esterna, 'umidita_relativa_esterna') <= 0):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.append('\n      100\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1285(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set umidita_...
    v_vmc = V.get('vmc', J.MANCANTE)
    v_umidita_float = V.get('umidita_float', J.MANCANTE)
    v_umidita_relativa = V.get('umidita_relativa', J.MANCANTE)
    v_stati = v_umidita_int = v_offset = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_umidita_int = c.states(c.N('sensor.vmc_master_umidita_interna_selezionata'))
    _o.append(' ')
    v_offset = J.f_float(c.states(c.N('number.vmc_master_offset_umidita_interna')), 0)
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_umidita_interna_selezionata')) in J.leggi(v_stati, 'stati')):
        v_vmc = J.f_float(c.states(c.N('sensor.vmc_master_umidita_interna_status_senza_offset')), default=None)
        _o.extend(('\n  ', J.testo((J.f_round(J.leggi(v_vmc, 'vmc'), 1) if (not J.t_none(J.leggi(v_vmc, 'vmc'))) else 'Non disponibile')), '\n'))
    else:
        _o.append('\n  ')
        v_umidita_float = J.f_float(J.leggi(v_umidita_int, 'umidita_int'), default=None)
        _o.append('\n  ')
        if J.t_none(J.leggi(v_umidita_float, 'umidita_float')):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.append('\n    ')
            v_umidita_relativa = (J.leggi(v_umidita_float, 'umidita_float') + J.leggi(v_offset, 'offset'))
            _o.append('\n    ')
            if (J.leggi(v_umidita_relativa, 'umidita_relativa') > 100):
                _o.append('\n      100\n    ')
            elif (J.leggi(v_umidita_relativa, 'umidita_relativa') <= 0):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_umidita_relativa, 'umidita_relativa'), 1)), '\n    '))
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1286(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set dati_sen...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_umidita_relativa = V.get('umidita_relativa', J.MANCANTE)
    v_stati = v_dati_sensori = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_dati_sensori = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    if (J.leggi(v_dati_sensori, 'dati_sensori') in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_dati_sensori, 'dati_sensori'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 3):
            _o.append('\n    ')
            v_umidita_relativa = (J.f_float(J.elemento(J.leggi(v_componenti, 'componenti'), 3), 0) / 10)
            _o.append('\n    ')
            if (J.leggi(v_umidita_relativa, 'umidita_relativa') > 100):
                _o.append('\n      100\n    ')
            elif (J.leggi(v_umidita_relativa, 'umidita_relativa') <= 0):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_umidita_relativa, 'umidita_relativa'), 1)), '\n    '))
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1287(c, V):
    # {% set stati = ['unknown', 'unavailable', '-100', 'Non disponibile'] %} {% set co2_int ...
    v_vmc = V.get('vmc', J.MANCANTE)
    v_co2_float = V.get('co2_float', J.MANCANTE)
    v_co2_with_offset = V.get('co2_with_offset', J.MANCANTE)
    v_stati = v_co2_int = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable', '-100', 'Non disponibile']
    _o.append(' ')
    v_co2_int = c.states(c.N('sensor.vmc_master_co2_interna_selezionata'))
    _o.append(' ')
    if (J.leggi(v_co2_int, 'co2_int') in J.leggi(v_stati, 'stati')):
        v_vmc = J.f_float(c.states(c.N('sensor.vmc_master_co2_status_senza_offset')), default=None)
        _o.append('\n  ')
        if ((not J.t_none(J.leggi(v_vmc, 'vmc'))) and (J.leggi(v_vmc, 'vmc') > 0)):
            _o.extend(('\n    ', J.testo(J.f_round(J.leggi(v_vmc, 'vmc'), 0)), '\n  '))
        elif (J.leggi(v_co2_int, 'co2_int') == '-100'):
            _o.append('\n    -\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    else:
        _o.append('\n  ')
        v_co2_float = J.f_float(J.leggi(v_co2_int, 'co2_int'), default=0)
        _o.append('\n  ')
        v_co2_with_offset = J.f_round((J.leggi(v_co2_float, 'co2_float') + J.f_float(c.states(c.N('number.vmc_master_offset_co2')), default=0)), 0)
        if (J.leggi(v_co2_with_offset, 'co2_with_offset') == 0):
            _o.append('\n    -\n  ')
        elif (J.leggi(v_co2_with_offset, 'co2_with_offset') > 0):
            _o.extend(('\n    ', J.testo(J.leggi(v_co2_with_offset, 'co2_with_offset')), '\n  '))
        elif (J.leggi(v_co2_with_offset, 'co2_with_offset') < 0):
            _o.append('\n    -\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1288(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_co2 = V.get('co2', J.MANCANTE)
    v_stati = v_dati_sensori = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_dati_sensori = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    if (J.leggi(v_dati_sensori, 'dati_sensori') in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_dati_sensori, 'dati_sensori'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 4):
            _o.append('\n    ')
            v_co2 = J.f_float(J.elemento(J.leggi(v_componenti, 'componenti'), 4), 0)
            _o.append('\n    ')
            if (J.leggi(v_co2, 'co2') > 0):
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_co2, 'co2'), 0)), '\n    '))
            else:
                _o.append('\n      -\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1289(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_voc = V.get('voc', J.MANCANTE)
    v_stati = v_dati_sensori = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_dati_sensori = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    if (J.leggi(v_dati_sensori, 'dati_sensori') in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_dati_sensori, 'dati_sensori'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 11):
            _o.append('\n    ')
            v_voc = (J.f_float(J.elemento(J.leggi(v_componenti, 'componenti'), 11), 0) + J.f_float(c.states(c.N('number.vmc_master_offset_voc')), 0))
            if (J.leggi(v_voc, 'voc') > 0):
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_voc, 'voc'), 0)), '\n    '))
            else:
                _o.append('\n      -\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1290(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_componenti = V.get('componenti', J.MANCANTE)
    v_voc = V.get('voc', J.MANCANTE)
    v_stati = v_dati_sensori = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_dati_sensori = c.states(c.N('sensor.vmc_master_sensori_memorizzata'))
    _o.append(' ')
    if (J.leggi(v_dati_sensori, 'dati_sensori') in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_componenti = J.chiama(J.attributo(J.leggi(v_dati_sensori, 'dati_sensori'), 'split'), ',')
        _o.append('\n  ')
        if (J.f_length(J.leggi(v_componenti, 'componenti')) > 11):
            _o.append('\n    ')
            v_voc = J.f_float(J.elemento(J.leggi(v_componenti, 'componenti'), 11), 0)
            _o.append('\n    ')
            if (J.leggi(v_voc, 'voc') > 0):
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_voc, 'voc'), 0)), '\n    '))
            else:
                _o.append('\n      -\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    Non disponibile\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1291(c, V):
    # {{ is_number(states('sensor.vmc_master_temp_esterna_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_temp_esterna_status')))))
    return ''.join(_o)


def m1292(c, V):
    # {{ states('sensor.vmc_master_temp_esterna_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status'))))
    return ''.join(_o)


def m1293(c, V):
    # {{ is_number(states('sensor.vmc_master_temp_interna_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_temp_interna_status')))))
    return ''.join(_o)


def m1294(c, V):
    # {{ states('sensor.vmc_master_temp_interna_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status'))))
    return ''.join(_o)


def m1295(c, V):
    # {{ is_number(states('sensor.vmc_master_umidita_esterna_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_umidita_esterna_status')))))
    return ''.join(_o)


def m1296(c, V):
    # {{ states('sensor.vmc_master_umidita_esterna_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_umidita_esterna_status'))))
    return ''.join(_o)


def m1297(c, V):
    # {{ is_number(states('sensor.vmc_master_umidita_interna_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_umidita_interna_status')))))
    return ''.join(_o)


def m1298(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status'))))
    return ''.join(_o)


def m1299(c, V):
    # {{ is_number(states('sensor.vmc_master_co2_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_co2_status')))))
    return ''.join(_o)


def m1300(c, V):
    # {{ states('sensor.vmc_master_co2_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_co2_status'))))
    return ''.join(_o)


def m1301(c, V):
    # {{ is_number(states('sensor.vmc_master_voc_status')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_voc_status')))))
    return ''.join(_o)


def m1302(c, V):
    # {{ states('sensor.vmc_master_voc_status') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_voc_status'))))
    return ''.join(_o)


def m1303(c, V):
    # {{ is_number(states('sensor.vmc_master_punto_di_rugiada_esterno')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno')))))
    return ''.join(_o)


def m1304(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_esterno') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno'))))
    return ''.join(_o)


def m1305(c, V):
    # {{ is_number(states('sensor.vmc_master_punto_di_rugiada_interno')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno')))))
    return ''.join(_o)


def m1306(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_interno') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno'))))
    return ''.join(_o)


def m1307(c, V):
    # {{ is_number(states('sensor.vmc_master_punto_di_rugiada_valore')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_punto_di_rugiada_valore')))))
    return ''.join(_o)


def m1308(c, V):
    # {{ states('sensor.vmc_master_punto_di_rugiada_valore') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_punto_di_rugiada_valore'))))
    return ''.join(_o)


def m1309(c, V):
    # {{ is_number(states('sensor.vmc_master_umidita_assoluta_esterna')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_umidita_assoluta_esterna')))))
    return ''.join(_o)


def m1310(c, V):
    # {{ states('sensor.vmc_master_umidita_assoluta_esterna') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_umidita_assoluta_esterna'))))
    return ''.join(_o)


def m1311(c, V):
    # {{ is_number(states('sensor.vmc_master_umidita_assoluta_interna')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_umidita_assoluta_interna')))))
    return ''.join(_o)


def m1312(c, V):
    # {{ states('sensor.vmc_master_umidita_assoluta_interna') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_umidita_assoluta_interna'))))
    return ''.join(_o)


def m1313(c, V):
    # {{ is_number(states('sensor.vmc_master_temp_esterna_status_senza_offset')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')))))
    return ''.join(_o)


def m1314(c, V):
    # {{ states('sensor.vmc_master_temp_esterna_status_senza_offset') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset'))))
    return ''.join(_o)


def m1315(c, V):
    # {{ is_number(states('sensor.vmc_master_temp_interna_status_senza_offset')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_temp_interna_status_senza_offset')))))
    return ''.join(_o)


def m1316(c, V):
    # {{ states('sensor.vmc_master_temp_interna_status_senza_offset') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_temp_interna_status_senza_offset'))))
    return ''.join(_o)


def m1317(c, V):
    # {{ is_number(states('sensor.vmc_master_umidita_interna_status_senza_offset')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_umidita_interna_status_senza_offset')))))
    return ''.join(_o)


def m1318(c, V):
    # {{ states('sensor.vmc_master_umidita_interna_status_senza_offset') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_umidita_interna_status_senza_offset'))))
    return ''.join(_o)


def m1319(c, V):
    # {{ is_number(states('sensor.vmc_master_co2_status_senza_offset')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_co2_status_senza_offset')))))
    return ''.join(_o)


def m1320(c, V):
    # {{ states('sensor.vmc_master_co2_status_senza_offset') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_co2_status_senza_offset'))))
    return ''.join(_o)


def m1321(c, V):
    # {{ is_number(states('sensor.vmc_master_voc_status_senza_offset')) }}
    _o = []
    _o.append(J.testo(J.f_is_number(c.states(c.N('sensor.vmc_master_voc_status_senza_offset')))))
    return ''.join(_o)


def m1322(c, V):
    # {{ states('sensor.vmc_master_voc_status_senza_offset') }}
    _o = []
    _o.append(J.testo(c.states(c.N('sensor.vmc_master_voc_status_senza_offset'))))
    return ''.join(_o)


def m1323(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_umidita_soglia_float = V.get('umidita_soglia_float', J.MANCANTE)
    v_stati = v_umidita_soglia = v_umidita_soglia_limite = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    v_umidita_soglia = c.states(c.N('sensor.vmc_master_umidita_interna_status'))
    _o.append(' ')
    v_umidita_soglia_limite = J.f_float(c.states(c.N('number.vmc_master_umidita_avvio')), 65)
    _o.append(' ')
    if (J.leggi(v_umidita_soglia, 'umidita_soglia') in J.leggi(v_stati, 'stati')):
        _o.append('\n  [Non Calcolabile]\n')
    else:
        _o.append('\n  ')
        v_umidita_soglia_float = J.f_float(J.leggi(v_umidita_soglia, 'umidita_soglia'), default=None)
        _o.append('\n  ')
        if J.t_none(J.leggi(v_umidita_soglia_float, 'umidita_soglia_float')):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.append('\n    ')
            if ((J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') >= 1) and (J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') <= 35)):
                _o.extend(('\n      UMIDITÀ AL ', J.testo(J.leggi(v_umidita_soglia_float, 'umidita_soglia_float')), "%. POSSIBILE SECCHEZZA, DISIDRATAZIONE. SI CONSIGLIA DI UMIDIFICARE L'AMBIENTE.\n    "))
            elif ((J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') > 35) and (J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') < J.leggi(v_umidita_soglia_limite, 'umidita_soglia_limite'))):
                _o.extend(('\n      UMIDITÀ AL ', J.testo(J.leggi(v_umidita_soglia_float, 'umidita_soglia_float')), '%. SITUAZIONE NORMALE.\n    '))
            elif ((J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') >= J.leggi(v_umidita_soglia_limite, 'umidita_soglia_limite')) and (J.leggi(v_umidita_soglia_float, 'umidita_soglia_float') <= 100)):
                _o.extend(('\n      UMIDITÀ AL ', J.testo(J.leggi(v_umidita_soglia_float, 'umidita_soglia_float')), "%. POTREBBE VERIFICARSI UNA PROLIFERAZIONE DI MUFFE E BATTERI. SI CONSIGLIA DI DEUMIDIFICARE L'AMBIENTE.\n    "))
            else:
                _o.append('\n      [Non Calcolabile]\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1324(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_PdRi_str = V.get('PdRi_str', J.MANCANTE)
    v_PdRe_str = V.get('PdRe_str', J.MANCANTE)
    v_calcolabilita = V.get('calcolabilita', J.MANCANTE)
    v_PdRi_val = V.get('PdRi_val', J.MANCANTE)
    v_PdRe_val = V.get('PdRe_val', J.MANCANTE)
    v_Delta = V.get('Delta', J.MANCANTE)
    v_diff_esatta = V.get('diff_esatta', J.MANCANTE)
    v_diff = V.get('diff', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.extend(('\n  ', '\n  '))
        v_PdRi_str = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno'))
        _o.append('\n  ')
        v_PdRe_str = c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno'))
        _o.append('\n  ')
        v_calcolabilita = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno_esterno_non_calcolabile'))
        _o.extend(('\n  \n  ', '\n  '))
        if (J.leggi(v_calcolabilita, 'calcolabilita') == '[Non Calcolabile]'):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.extend(('\n    ', '\n    '))
            if ((J.leggi(v_PdRi_str, 'PdRi_str') in ['Non disponibile']) or (J.leggi(v_PdRe_str, 'PdRe_str') in ['Non disponibile'])):
                _o.append('\n      Non disponibile\n    ')
            elif ((J.leggi(v_PdRi_str, 'PdRi_str') == '[Non Calcolabile]') or (J.leggi(v_PdRe_str, 'PdRe_str') == '[Non Calcolabile]')):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.extend(('\n      ', '\n      '))
                v_PdRi_val = J.f_float(J.leggi(v_PdRi_str, 'PdRi_str'), default=None)
                _o.append('\n      ')
                v_PdRe_val = J.f_float(J.leggi(v_PdRe_str, 'PdRe_str'), default=None)
                _o.extend(('\n      \n      ', '\n      '))
                if (J.t_none(J.leggi(v_PdRi_val, 'PdRi_val')) or J.t_none(J.leggi(v_PdRe_val, 'PdRe_val'))):
                    _o.append('\n        [Non Calcolabile]\n      ')
                else:
                    _o.extend(('\n        ', '\n        '))
                    v_Delta = J.f_float(c.states(c.N('number.vmc_master_offset_verifica_impiego_vmc')), default=None)
                    _o.extend(('\n        \n        ', '\n        '))
                    if J.t_none(J.leggi(v_Delta, 'Delta')):
                        _o.append('\n          [Non Calcolabile]\n        ')
                    else:
                        v_diff_esatta = J.f_round((J.leggi(v_PdRe_val, 'PdRe_val') - J.leggi(v_PdRi_val, 'PdRi_val')), 2)
                        _o.append('\n          ')
                        v_diff = J.f_round(J.leggi(v_diff_esatta, 'diff_esatta'), 2)
                        _o.append('\n          ')
                        if (J.leggi(v_diff_esatta, 'diff_esatta') < J.leggi(v_Delta, 'Delta')):
                            _o.extend(('\n            Δ PUNTO DI RUGIADA RILEVATO ', J.testo(J.leggi(v_diff, 'diff')), ' °C, MINORE DEL VALORE IMPOSTATO (', J.testo(J.leggi(v_Delta, 'Delta')), ' °C).\n          '))
                        elif (J.leggi(v_diff_esatta, 'diff_esatta') == J.leggi(v_Delta, 'Delta')):
                            _o.extend(('\n            Δ PUNTO DI RUGIADA RILEVATO ', J.testo(J.leggi(v_diff, 'diff')), ' °C, UGUALE AL VALORE IMPOSTATO (', J.testo(J.leggi(v_Delta, 'Delta')), ' °C).\n          '))
                        else:
                            _o.extend(('\n            Δ PUNTO DI RUGIADA RILEVATO ', J.testo(J.leggi(v_diff, 'diff')), ' °C, MAGGIORE DEL VALORE IMPOSTATO (', J.testo(J.leggi(v_Delta, 'Delta')), ' °C).\n          '))
                        _o.append('\n        ')
                    _o.append('\n      ')
                _o.append('\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1325(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_PdRi_str = V.get('PdRi_str', J.MANCANTE)
    v_PdRe_str = V.get('PdRe_str', J.MANCANTE)
    v_calcolabilita = V.get('calcolabilita', J.MANCANTE)
    v_PdRi_val = V.get('PdRi_val', J.MANCANTE)
    v_PdRe_val = V.get('PdRe_val', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_PdRi_str = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno'))
        _o.append('\n  ')
        v_PdRe_str = c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno'))
        _o.append('\n  ')
        v_calcolabilita = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno_esterno_non_calcolabile'))
        _o.extend(('\n\n  ', '\n  '))
        if (J.leggi(v_calcolabilita, 'calcolabilita') == 'Non disponibile'):
            _o.append('\n    Non disponibile\n  ')
        elif (J.leggi(v_calcolabilita, 'calcolabilita') == '[Non Calcolabile]'):
            _o.append('\n    [Non Calcolabile]\n  ')
        elif (J.leggi(v_calcolabilita, 'calcolabilita') == 'Si può impiegare'):
            _o.extend(('\n    ', '\n    '))
            if ((J.leggi(v_PdRi_str, 'PdRi_str') == 'Non disponibile') or (J.leggi(v_PdRe_str, 'PdRe_str') == 'Non disponibile')):
                _o.append('\n      Non disponibile\n    ')
            elif ((J.leggi(v_PdRi_str, 'PdRi_str') == '[Non Calcolabile]') or (J.leggi(v_PdRe_str, 'PdRe_str') == '[Non Calcolabile]')):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.append('\n      ')
                v_PdRi_val = J.f_float(J.leggi(v_PdRi_str, 'PdRi_str'), default=None)
                _o.append('\n      ')
                v_PdRe_val = J.f_float(J.leggi(v_PdRe_str, 'PdRe_str'), default=None)
                _o.append('\n      \n      ')
                if (J.t_none(J.leggi(v_PdRi_val, 'PdRi_val')) or J.t_none(J.leggi(v_PdRe_val, 'PdRe_val'))):
                    _o.append('\n        [Non Calcolabile]\n      ')
                else:
                    _o.extend(('\n        ', J.testo(J.f_round((J.leggi(v_PdRe_val, 'PdRe_val') - J.leggi(v_PdRi_val, 'PdRi_val')), 2)), '\n      '))
                _o.append('\n    ')
            _o.append('\n  ')
        else:
            _o.extend(('\n    ', '\n    [Non Calcolabile]\n  '))
        _o.append('\n')
    return ''.join(_o)


def m1326(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_umidita_soglia = V.get('umidita_soglia', J.MANCANTE)
    v_umidita_soglia_limite = V.get('umidita_soglia_limite', J.MANCANTE)
    v_umidita_float = V.get('umidita_float', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_umidita_soglia = c.states(c.N('sensor.vmc_master_umidita_interna_status'))
        _o.append('\n  ')
        v_umidita_soglia_limite = J.f_float(c.states(c.N('number.vmc_master_umidita_avvio')), 65)
        _o.append('\n  ')
        if (J.leggi(v_umidita_soglia, 'umidita_soglia') not in ['unknown', 'unavailable', '[Non Calcolabile]']):
            _o.append('\n    ')
            v_umidita_float = J.f_float(J.leggi(v_umidita_soglia, 'umidita_soglia'), default=None)
            _o.append('\n    ')
            if J.t_none(J.leggi(v_umidita_float, 'umidita_float')):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.append('\n      ')
                if ((J.leggi(v_umidita_float, 'umidita_float') >= 1) and (J.leggi(v_umidita_float, 'umidita_float') <= 35)):
                    _o.append('\n        Possibile Secchezza, Disidratazione\n      ')
                elif ((J.leggi(v_umidita_float, 'umidita_float') > 35) and (J.leggi(v_umidita_float, 'umidita_float') < J.leggi(v_umidita_soglia_limite, 'umidita_soglia_limite'))):
                    _o.append('\n        Normale\n      ')
                elif ((J.leggi(v_umidita_float, 'umidita_float') >= J.leggi(v_umidita_soglia_limite, 'umidita_soglia_limite')) and (J.leggi(v_umidita_float, 'umidita_float') <= 100)):
                    _o.append('\n        Possibile Muffe, Batteri\n      ')
                else:
                    _o.append('\n        [Non Calcolabile]\n      ')
                _o.append('\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    [Non Calcolabile]\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1327(c, V):
    # {% set co2_raw = states('sensor.vmc_master_co2_status') %} {% set stati = ["sconosciuto...
    v_co2 = V.get('co2', J.MANCANTE)
    v_co2_raw = v_stati = J.MANCANTE
    _o = []
    v_co2_raw = c.states(c.N('sensor.vmc_master_co2_status'))
    _o.append(' ')
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        if (J.leggi(v_co2_raw, 'co2_raw') == '-'):
            _o.append('\n    -\n  ')
        else:
            _o.append('\n    ')
            v_co2 = J.f_float(J.leggi(v_co2_raw, 'co2_raw'), default=None)
            _o.append('\n    ')
            if J.t_none(J.leggi(v_co2, 'co2')):
                _o.append('\n      Non disponibile\n    ')
            elif (J.leggi(v_co2, 'co2') <= 0):
                _o.append('\n      -\n    ')
            elif ((J.leggi(v_co2, 'co2') > 0) and (J.leggi(v_co2, 'co2') <= 800)):
                _o.append('\n      Bassa Concentrazione\n    ')
            elif ((J.leggi(v_co2, 'co2') > 800) and (J.leggi(v_co2, 'co2') <= 1000)):
                _o.append('\n      Moderata Concentrazione\n    ')
            elif ((J.leggi(v_co2, 'co2') > 1000) and (J.leggi(v_co2, 'co2') < 1400)):
                _o.append('\n      Alta Concentrazione\n    ')
            else:
                _o.append('\n      Pessima Concentrazione\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1328(c, V):
    # {% set voc_raw = states('sensor.vmc_master_voc_status') %} {% set stati = ["sconosciuto...
    v_voc = V.get('voc', J.MANCANTE)
    v_voc_raw = v_stati = J.MANCANTE
    _o = []
    v_voc_raw = c.states(c.N('sensor.vmc_master_voc_status'))
    _o.append(' ')
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        if (J.leggi(v_voc_raw, 'voc_raw') == '-'):
            _o.append('\n    -\n  ')
        else:
            _o.append('\n    ')
            v_voc = J.f_float(J.leggi(v_voc_raw, 'voc_raw'), default=None)
            _o.append('\n    ')
            if J.t_none(J.leggi(v_voc, 'voc')):
                _o.append('\n      Non disponibile\n    ')
            elif (J.leggi(v_voc, 'voc') <= 0):
                _o.append('\n      -\n    ')
            elif ((J.leggi(v_voc, 'voc') > 0) and (J.leggi(v_voc, 'voc') <= 300)):
                _o.append('\n      Bassa Concentrazione\n    ')
            elif ((J.leggi(v_voc, 'voc') > 300) and (J.leggi(v_voc, 'voc') <= 600)):
                _o.append('\n      Moderata Concentrazione\n    ')
            else:
                _o.append('\n      Pessima Concentrazione\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1329(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_congelamento = V.get('congelamento', J.MANCANTE)
    v_congelamento_vmc = V.get('congelamento_vmc', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_congelamento = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), default=None)
        _o.append('\n  ')
        v_congelamento_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), default=None)
        if (J.t_none(J.leggi(v_congelamento, 'congelamento')) and J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))):
            _o.append('\n    Non disponibile\n  ')
        elif (((not J.t_none(J.leggi(v_congelamento, 'congelamento'))) and (J.leggi(v_congelamento, 'congelamento') <= (-18))) or ((not J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') <= (-18)))):
            _o.append('\n    Si\n  ')
        elif ((((not J.t_none(J.leggi(v_congelamento, 'congelamento'))) and (J.leggi(v_congelamento, 'congelamento') > (-18))) and (J.leggi(v_congelamento, 'congelamento') <= (-15))) or (((not J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') > (-18))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') <= (-15)))):
            _o.append('\n    [No ma Prossimo]\n  ')
        else:
            _o.append('\n    No\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1330(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_temperatura_esterna = V.get('temperatura_esterna', J.MANCANTE)
    v_temperatura_interna = V.get('temperatura_interna', J.MANCANTE)
    v_temperatura_esterna_vmc = V.get('temperatura_esterna_vmc', J.MANCANTE)
    v_temperatura_interna_vmc = V.get('temperatura_interna_vmc', J.MANCANTE)
    v_congelamento = V.get('congelamento', J.MANCANTE)
    v_congelamento_vmc = V.get('congelamento_vmc', J.MANCANTE)
    v_delta = V.get('delta', J.MANCANTE)
    v_delta_vmc = V.get('delta_vmc', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_temperatura_esterna = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), default=None)
        _o.append('\n  ')
        v_temperatura_interna = J.f_float(c.states(c.N('sensor.vmc_master_temp_interna_status')), default=None)
        _o.append('\n  ')
        v_temperatura_esterna_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), default=None)
        _o.append('\n  ')
        v_temperatura_interna_vmc = J.f_float(c.states(c.N('sensor.vmc_master_temp_interna_status_senza_offset')), default=None)
        _o.append('\n  ')
        v_congelamento = J.leggi(v_temperatura_esterna, 'temperatura_esterna')
        _o.append('\n  ')
        v_congelamento_vmc = J.leggi(v_temperatura_esterna_vmc, 'temperatura_esterna_vmc')
        v_delta = (J.f_round((J.leggi(v_temperatura_interna, 'temperatura_interna') - J.leggi(v_temperatura_esterna, 'temperatura_esterna')), 1) if ((not J.t_none(J.leggi(v_temperatura_interna, 'temperatura_interna'))) and (not J.t_none(J.leggi(v_temperatura_esterna, 'temperatura_esterna')))) else None)
        _o.append('\n  ')
        v_delta_vmc = (J.f_round((J.leggi(v_temperatura_interna_vmc, 'temperatura_interna_vmc') - J.leggi(v_temperatura_esterna_vmc, 'temperatura_esterna_vmc')), 1) if ((not J.t_none(J.leggi(v_temperatura_interna_vmc, 'temperatura_interna_vmc'))) and (not J.t_none(J.leggi(v_temperatura_esterna_vmc, 'temperatura_esterna_vmc')))) else None)
        _o.append('\n  ')
        if (J.t_none(J.leggi(v_delta, 'delta')) and J.t_none(J.leggi(v_delta_vmc, 'delta_vmc'))):
            _o.append('\n    Non disponibile\n  ')
        elif (((not J.t_none(J.leggi(v_congelamento, 'congelamento'))) and (J.leggi(v_congelamento, 'congelamento') <= (-18))) or ((not J.t_none(J.leggi(v_congelamento_vmc, 'congelamento_vmc'))) and (J.leggi(v_congelamento_vmc, 'congelamento_vmc') <= (-18)))):
            _o.append('\n    -                                                               \n  ')
        else:
            _o.append('\n    ')
            if (((not J.t_none(J.leggi(v_delta, 'delta'))) and (J.leggi(v_delta, 'delta') > 23)) or ((not J.t_none(J.leggi(v_delta_vmc, 'delta_vmc'))) and (J.leggi(v_delta_vmc, 'delta_vmc') > 23))):
                _o.append('\n      Si\n    ')
            elif ((((not J.t_none(J.leggi(v_delta, 'delta'))) and (J.leggi(v_delta, 'delta') >= 20)) and (J.leggi(v_delta, 'delta') <= 23)) or (((not J.t_none(J.leggi(v_delta_vmc, 'delta_vmc'))) and (J.leggi(v_delta_vmc, 'delta_vmc') >= 20)) and (J.leggi(v_delta_vmc, 'delta_vmc') <= 23))):
                _o.append('\n      [No ma Prossimo]\n    ')
            else:
                _o.append('\n      No\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1331(c, V):
    # {% set stati = ['unknown','unavailable'] %} {% if states('sensor.vmc_master_sensori_mem...
    v_Rh = V.get('Rh', J.MANCANTE)
    v_Tc = V.get('Tc', J.MANCANTE)
    v_Es = V.get('Es', J.MANCANTE)
    v_E = V.get('E', J.MANCANTE)
    v_Dp = V.get('Dp', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['unknown', 'unavailable']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_Rh = J.f_float(c.states(c.N('sensor.vmc_master_umidita_interna_status')), default=None)
        _o.append('\n  ')
        v_Tc = J.f_float(c.states(c.N('sensor.vmc_master_temp_interna_status')), default=None)
        _o.append('\n  ')
        if (J.t_none(J.leggi(v_Rh, 'Rh')) or J.t_none(J.leggi(v_Tc, 'Tc'))):
            _o.append('\n    ')
            if ((c.states(c.N('sensor.vmc_master_umidita_interna_status')) == 'Non disponibile') or (c.states(c.N('sensor.vmc_master_temp_interna_status')) == 'Non disponibile')):
                _o.append('\n      Non disponibile\n    ')
            else:
                _o.append('\n      [Non Calcolabile]\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    ')
            v_Es = (6.11 * (10 ** ((7.5 * J.leggi(v_Tc, 'Tc')) / (237.7 + J.leggi(v_Tc, 'Tc')))))
            _o.append('\n    ')
            v_E = ((J.leggi(v_Es, 'Es') * J.leggi(v_Rh, 'Rh')) / 100)
            _o.append('\n    ')
            if (((J.leggi(v_Rh, 'Rh') > 0) and (J.leggi(v_Rh, 'Rh') <= 100)) and (J.leggi(v_E, 'E') > 0)):
                _o.append('\n      ')
                v_Dp = (((-430.22) + (237.7 * J.log(J.leggi(v_E, 'E')))) / ((-J.log(J.leggi(v_E, 'E'))) + 19.08))
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_Dp, 'Dp'), 2)), '\n    '))
            else:
                _o.append('\n      [Non Calcolabile]\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1332(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_Rh = V.get('Rh', J.MANCANTE)
    v_Tc = V.get('Tc', J.MANCANTE)
    v_Es = V.get('Es', J.MANCANTE)
    v_E = V.get('E', J.MANCANTE)
    v_Dp = V.get('Dp', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_Rh = J.f_float(c.states(c.N('sensor.vmc_master_umidita_esterna_status')), default=None)
        _o.append('\n  ')
        v_Tc = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), default=None)
        _o.append('\n\n  ')
        if (J.t_none(J.leggi(v_Rh, 'Rh')) or J.t_none(J.leggi(v_Tc, 'Tc'))):
            _o.append('\n    ')
            if ((c.states(c.N('sensor.vmc_master_umidita_esterna_status')) == 'Non disponibile') or (c.states(c.N('sensor.vmc_master_temp_esterna_status')) == 'Non disponibile')):
                _o.append('\n      Non disponibile\n    ')
            else:
                _o.append('\n      [Non Calcolabile]\n    ')
            _o.append('\n  ')
        else:
            _o.append('\n    ')
            v_Es = (6.11 * (10 ** ((7.5 * J.leggi(v_Tc, 'Tc')) / (237.7 + J.leggi(v_Tc, 'Tc')))))
            _o.append('\n    ')
            v_E = ((J.leggi(v_Es, 'Es') * J.leggi(v_Rh, 'Rh')) / 100)
            _o.append('\n\n    ')
            if (((J.leggi(v_Rh, 'Rh') > 0) and (J.leggi(v_Rh, 'Rh') <= 100)) and (J.leggi(v_E, 'E') > 0)):
                _o.append('\n      ')
                v_Dp = (((-430.22) + (237.7 * J.log(J.leggi(v_E, 'E')))) / ((-J.log(J.leggi(v_E, 'E'))) + 19.08))
                _o.extend(('\n      ', J.testo(J.f_round(J.leggi(v_Dp, 'Dp'), 2)), '\n    '))
            else:
                _o.append('\n      [Non Calcolabile]\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1333(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_PdRi = V.get('PdRi', J.MANCANTE)
    v_PdRe = V.get('PdRe', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_PdRi = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno'))
        _o.append('\n  ')
        v_PdRe = c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno'))
        _o.append('\n  \n  ')
        if ((J.leggi(v_PdRi, 'PdRi') == '[Non Calcolabile]') or (J.leggi(v_PdRe, 'PdRe') == '[Non Calcolabile]')):
            _o.append('\n    [Non Calcolabile]\n  ')
        elif ((J.leggi(v_PdRi, 'PdRi') in ['Non disponibile', '[Non Disponibile]']) or (J.leggi(v_PdRe, 'PdRe') in ['Non disponibile', '[Non Disponibile]'])):
            _o.append('\n    Non disponibile\n  ')
        else:
            _o.append('\n    Si può impiegare\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1334(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_PdRi = V.get('PdRi', J.MANCANTE)
    v_PdRe = V.get('PdRe', J.MANCANTE)
    v_Delta = V.get('Delta', J.MANCANTE)
    v_calcolabile = V.get('calcolabile', J.MANCANTE)
    v_PdRi_val = V.get('PdRi_val', J.MANCANTE)
    v_PdRe_val = V.get('PdRe_val', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_PdRi = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno'))
        _o.append('\n  ')
        v_PdRe = c.states(c.N('sensor.vmc_master_punto_di_rugiada_esterno'))
        _o.append('\n  ')
        v_Delta = J.f_float(c.states(c.N('number.vmc_master_offset_verifica_impiego_vmc')), default=None)
        _o.append('\n  ')
        v_calcolabile = c.states(c.N('sensor.vmc_master_punto_di_rugiada_interno_esterno_non_calcolabile'))
        _o.append('\n  ')
        if (J.leggi(v_calcolabile, 'calcolabile') == '[Non Calcolabile]'):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.append('\n    ')
            v_PdRi_val = J.f_float(J.leggi(v_PdRi, 'PdRi'), default=None)
            _o.append('\n    ')
            v_PdRe_val = J.f_float(J.leggi(v_PdRe, 'PdRe'), default=None)
            _o.append('\n    ')
            if ((J.t_none(J.leggi(v_PdRi_val, 'PdRi_val')) or J.t_none(J.leggi(v_PdRe_val, 'PdRe_val'))) or J.t_none(J.leggi(v_Delta, 'Delta'))):
                _o.append('\n      Non disponibile\n    ')
            else:
                if (J.f_round((J.leggi(v_PdRe_val, 'PdRe_val') - J.leggi(v_PdRi_val, 'PdRi_val')), 2) < J.leggi(v_Delta, 'Delta')):
                    _o.append('\n        Si può impiegare\n      ')
                else:
                    _o.append("\n        Se ne sconsiglia l'impiego\n      ")
                _o.append('\n    ')
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1335(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_h_str = V.get('h_str', J.MANCANTE)
    v_t_str = V.get('t_str', J.MANCANTE)
    v_h_val = V.get('h_val', J.MANCANTE)
    v_t_val = V.get('t_val', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_h_str = c.states(c.N('sensor.vmc_master_umidita_interna_status'))
        _o.append('\n  ')
        v_t_str = c.states(c.N('sensor.vmc_master_temp_interna_status'))
        _o.extend(('\n\n  ', '\n  '))
        if ((J.leggi(v_h_str, 'h_str') == 'Non disponibile') or (J.leggi(v_t_str, 't_str') == 'Non disponibile')):
            _o.append('\n    Non disponibile\n  ')
        elif ((J.leggi(v_h_str, 'h_str') == '[Non Calcolabile]') or (J.leggi(v_t_str, 't_str') == '[Non Calcolabile]')):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.extend(('\n    ', '\n    '))
            v_h_val = J.f_float(J.leggi(v_h_str, 'h_str'), default=None)
            _o.append('\n    ')
            v_t_val = J.f_float(J.leggi(v_t_str, 't_str'), default=None)
            _o.extend(('\n\n    ', '\n    '))
            if ((J.t_none(J.leggi(v_h_val, 'h_val')) or J.t_none(J.leggi(v_t_val, 't_val'))) or (J.leggi(v_h_val, 'h_val') <= 0)):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.extend(('\n      ', '\n      ', J.testo(J.f_round(((((J.leggi(v_h_val, 'h_val') * 6.112) * 2.1674) * (2.718281828459045 ** ((17.67 * J.leggi(v_t_val, 't_val')) / (J.leggi(v_t_val, 't_val') + 243.5)))) / (J.leggi(v_t_val, 't_val') + 273.15)), 2)), '\n    '))
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)


def m1336(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_h_str = V.get('h_str', J.MANCANTE)
    v_t_str = V.get('t_str', J.MANCANTE)
    v_h_val = V.get('h_val', J.MANCANTE)
    v_t_val = V.get('t_val', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_h_str = c.states(c.N('sensor.vmc_master_umidita_esterna_status'))
        _o.append('\n  ')
        v_t_str = c.states(c.N('sensor.vmc_master_temp_esterna_status'))
        _o.extend(('\n\n  ', '\n  '))
        if ((J.leggi(v_h_str, 'h_str') == 'Non disponibile') or (J.leggi(v_t_str, 't_str') == 'Non disponibile')):
            _o.extend(('\n    Non disponibile\n  ', '\n  '))
        elif ((J.leggi(v_h_str, 'h_str') == '[Non Calcolabile]') or (J.leggi(v_t_str, 't_str') == '[Non Calcolabile]')):
            _o.append('\n    [Non Calcolabile]\n  ')
        else:
            _o.extend(('\n    ', '\n    '))
            v_h_val = J.f_float(J.leggi(v_h_str, 'h_str'), default=None)
            _o.append('\n    ')
            v_t_val = J.f_float(J.leggi(v_t_str, 't_str'), default=None)
            _o.extend(('\n\n    ', '\n    '))
            if ((J.t_none(J.leggi(v_h_val, 'h_val')) or J.t_none(J.leggi(v_t_val, 't_val'))) or (J.leggi(v_h_val, 'h_val') <= 0)):
                _o.append('\n      [Non Calcolabile]\n    ')
            else:
                _o.extend(('\n      ', '\n      ', J.testo(J.f_round(((((J.leggi(v_h_val, 'h_val') * 6.112) * 2.1674) * (2.718281828459045 ** ((17.67 * J.leggi(v_t_val, 't_val')) / (J.leggi(v_t_val, 't_val') + 243.5)))) / (J.leggi(v_t_val, 't_val') + 273.15)), 2)), '\n    '))
            _o.append('\n  ')
        _o.append('\n')
    return ''.join(_o)
