"""Modelli Jinja del package, tradotti in Python (parte 5 di 13).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from custom_components.vmc_master.nativa.motore import jinja as J


def m0392(c, V):
    # {%- set a = trigger.to_state.state.split(',') if trigger.id == 'lettura' and trigger.to...
    v_a = v_da = v_riletta = v_us = v_su = v_tv = v_ns = J.MANCANTE
    _o = []
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_da = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) else [])
    v_riletta = (J.f_round(J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_reported'), 0), 1) if ((J.f_length(J.leggi(v_da, 'da')) > 1) and (J.elemento(J.leggi(v_da, 'da'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) else 0)
    v_us = c.oggetto(c.N('input_text.vmc_master_ultima_scelta_utente'))
    v_su = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_tv = (J.f_round(J.as_timestamp(J.attributo(J.leggi(v_us, 'us'), 'last_changed'), 0), 2) if ((((not J.t_none(J.leggi(v_us, 'us'))) and (J.f_length(J.leggi(v_su, 'su')) > 2)) and (J.elemento(J.leggi(v_su, 'su'), 2) == 'scheda')) and (J.f_abs((J.as_timestamp(J.attributo(J.leggi(v_us, 'us'), 'last_changed'), 0) - J.f_float(J.elemento(J.leggi(v_su, 'su'), 1), 0))) < 0.06)) else (-1))
    v_ns = J.namespace(i=(-1), eseguito=False)
    for v_e_1, v_loop_1 in J.LoopContext(V['in_viaggio'], J.Indefinito):
        v_u_1 = V.get('u', J.MANCANTE)
        v_p_1 = V.get('p', J.MANCANTE)
        v_rip_1 = V.get('rip', J.MANCANTE)
        v_altra_dopo_1 = V.get('altra_dopo', J.MANCANTE)
        v_x_1 = V.get('x', J.MANCANTE)
        v_nr_1 = V.get('nr', J.MANCANTE)
        v_n_1 = V.get('n', J.MANCANTE)
        v_prima_lettura_1 = V.get('prima_lettura', J.MANCANTE)
        v_arrivo_1 = V.get('arrivo', J.MANCANTE)
        v_q_1 = V.get('q', J.MANCANTE)
        v_nr2_1 = V.get('nr2', J.MANCANTE)
        v_nc_1 = V.get('nc', J.MANCANTE)
        v_nq_1 = V.get('nq', J.MANCANTE)
        v_nv_1 = V.get('nv', J.MANCANTE)
        if (((J.attributo(J.leggi(v_ns, 'ns'), 'i') < 0) and (J.f_length(J.leggi(v_a, 'a')) > 1)) and (J.f_int(J.elemento(J.leggi(v_a, 'a'), 1), (-1)) == J.elemento(v_e_1, 0))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', (v_e_1 in V['troppo_presto']))
            if ((((J.elemento(v_e_1, 2) and (V['latenza'] >= 0)) and (not V['latenza_su_tasto'])) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] + 1), 1))):
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if ((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) >= J.f_round(V['latenza'], 1))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if (((J.elemento(v_e_1, 2) and (V['latenza'] >= 0)) and (not V['latenza_su_tasto'])) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)):
                v_u_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
                v_p_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
                if (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round(V['latenza'], 1)):
                    v_rip_1 = ((((((J.f_length(J.leggi(v_u_1, 'u')) > 2) and (J.elemento(J.leggi(v_u_1, 'u'), 2) == 'scheda')) and (J.elemento(J.leggi(v_u_1, 'u'), 0) == J.concat('0000', J.elemento(v_e_1, 0)))) and (J.f_round((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0)), 1) > 0)) and (J.f_round((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0)), 1) < J.f_round(V['latenza'], 1))) or (((((J.f_length(J.leggi(v_p_1, 'p')) > 2) and (J.elemento(J.leggi(v_p_1, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p_1, 'p'), 0) == J.concat('0000', J.elemento(v_e_1, 0)))) and (J.f_round((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_p_1, 'p'), 1), 0)), 1) > 0)) and (J.f_round((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_p_1, 'p'), 1), 0)), 1) < J.f_round(V['latenza'], 1))))
                    for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                        v_nv_2 = v_nv_1
                        v_vt_2 = J.MANCANTE
                        v_vt_2 = J.attributo(v_loop_2, 'index0')
                        v_nv_2 = J.namespace(dopo=False, stessa=((((J.elemento(V['comandi'], J.leggi(v_vt_2, 'vt')) > 0) and (J.f_round((J.elemento(v_e_1, 1) - J.elemento(V['comandi'], J.leggi(v_vt_2, 'vt'))), 1) > 0)) and (J.f_round(((J.elemento(V['comandi'], J.leggi(v_vt_2, 'vt')) + V['latenza']) - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_round((v_t_2 - J.elemento(V['comandi'], J.leggi(v_vt_2, 'vt'))), 1) <= 8)))
                        for v_f_3 in V['in_viaggio']:
                            if ((((J.elemento(v_f_3, 0) != J.elemento(v_e_1, 0)) and (J.elemento(v_f_3, 0) != J.leggi(v_vt_2, 'vt'))) and (J.f_round((J.elemento(v_f_3, 1) - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_round((V['ora'] - J.elemento(v_f_3, 1)), 1) >= J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1))):
                                J.imposta_ns(J.leggi(v_nv_2, 'nv'), 'dopo', True)
                        if ((((((((J.leggi(v_vt_2, 'vt') != J.elemento(v_e_1, 0)) and (not J.leggi(v_rip_1, 'rip'))) and (not J.attributo(J.leggi(v_nv_2, 'nv'), 'dopo'))) and (not J.attributo(J.leggi(v_nv_2, 'nv'), 'stessa'))) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] - 1), 1))) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) < J.f_round(V['latenza'], 1))) and (J.f_round((V['ora'] - v_t_2), 1) > 0)) and (((((J.f_length(J.leggi(v_u_1, 'u')) > 2) and (J.elemento(J.leggi(v_u_1, 'u'), 2) == 'lettura')) and (J.elemento(J.leggi(v_u_1, 'u'), 0) == J.concat('0000', J.leggi(v_vt_2, 'vt')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0) - v_t_2)) < 0.05)) or ((((J.f_length(J.leggi(v_p_1, 'p')) > 2) and (J.elemento(J.leggi(v_p_1, 'p'), 2) == 'lettura')) and (J.elemento(J.leggi(v_p_1, 'p'), 0) == J.concat('0000', J.leggi(v_vt_2, 'vt')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_p_1, 'p'), 1), 0) - v_t_2)) < 0.05)))):
                            J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
                v_altra_dopo_1 = (((J.f_length(J.leggi(v_p_1, 'p')) > 2) and (J.elemento(J.leggi(v_p_1, 'p'), 2) == 'lettura')) and (J.f_round((J.f_float(J.elemento(J.leggi(v_p_1, 'p'), 1), 0) - J.elemento(v_e_1, 1)), 1) > 0))
                v_x_1 = (J.f_int(J.elemento(J.leggi(v_da, 'da'), 1), (-1)) if (J.f_length(J.leggi(v_da, 'da')) > 1) else (-1))
                if ((((((((((J.leggi(v_x_1, 'x') >= 0) and (J.leggi(v_x_1, 'x') != J.elemento(v_e_1, 0))) and (J.leggi(v_riletta, 'riletta') > 0)) and (J.f_round((J.elemento(V['letture'], J.leggi(v_x_1, 'x')) - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_length(J.leggi(v_u_1, 'u')) > 2)) and (J.elemento(J.leggi(v_u_1, 'u'), 2) == 'lettura')) and (J.elemento(J.leggi(v_u_1, 'u'), 0) == J.concat('0000', J.leggi(v_x_1, 'x')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0) - J.elemento(V['letture'], J.leggi(v_x_1, 'x')))) < 0.05)) and (not J.leggi(v_altra_dopo_1, 'altra_dopo'))) and (J.f_length(J.elemento(V['in_viaggio'], slice((J.attributo(v_loop_1, 'index0') + 1), None, None))) == 0)):
                    v_nr_1 = J.namespace(k=0, prima=0, vp=(-1), certa=False)
                    for v_k_2, v_loop_2 in J.LoopContext(V['comandi'], J.Indefinito):
                        v_kv_2 = J.MANCANTE
                        v_kv_2 = (v_k_2 if (v_k_2 < J.elemento(V['letture'], J.leggi(v_x_1, 'x'))) else ((J.elemento(V['letture'], J.attributo(v_loop_2, 'index0')) - V['latenza']) if ((J.elemento(V['letture'], J.attributo(v_loop_2, 'index0')) > 0) and (J.elemento(V['letture'], J.attributo(v_loop_2, 'index0')) < J.elemento(V['letture'], J.leggi(v_x_1, 'x')))) else 0))
                        if (((J.leggi(v_kv_2, 'kv') > 0) and (J.leggi(v_kv_2, 'kv') < J.elemento(V['letture'], J.leggi(v_x_1, 'x')))) and (J.leggi(v_kv_2, 'kv') > J.attributo(J.leggi(v_nr_1, 'nr'), 'k'))):
                            J.imposta_ns(J.leggi(v_nr_1, 'nr'), 'k', J.leggi(v_kv_2, 'kv'))
                        if (((J.leggi(v_kv_2, 'kv') > 0) and (J.leggi(v_kv_2, 'kv') < J.elemento(v_e_1, 1))) and (J.leggi(v_kv_2, 'kv') > J.attributo(J.leggi(v_nr_1, 'nr'), 'prima'))):
                            J.imposta_ns(J.leggi(v_nr_1, 'nr'), 'prima', J.leggi(v_kv_2, 'kv'))
                            J.imposta_ns(J.leggi(v_nr_1, 'nr'), 'vp', J.attributo(v_loop_2, 'index0'))
                        if ((J.leggi(v_kv_2, 'kv') > 0) and (((J.f_round((J.elemento(V['letture'], J.leggi(v_x_1, 'x')) - J.leggi(v_kv_2, 'kv')), 2) > 0) and (J.f_round((J.elemento(V['letture'], J.leggi(v_x_1, 'x')) - J.leggi(v_kv_2, 'kv')), 2) <= 7.05)) or ((J.f_round((J.leggi(v_riletta, 'riletta') - J.leggi(v_kv_2, 'kv')), 2) > 0) and (J.f_round((J.leggi(v_riletta, 'riletta') - J.leggi(v_kv_2, 'kv')), 2) <= 7.05)))):
                            J.imposta_ns(J.leggi(v_nr_1, 'nr'), 'certa', True)
                    v_n_1 = (J.f_int(((J.elemento(V['letture'], J.leggi(v_x_1, 'x')) - J.attributo(J.leggi(v_nr_1, 'nr'), 'k')) - 0.01)) if (J.attributo(J.leggi(v_nr_1, 'nr'), 'k') > 0) else 0)
                    v_prima_lettura_1 = ((J.attributo(J.leggi(v_nr_1, 'nr'), 'k') + J.leggi(v_n_1, 'n')) if ((J.leggi(v_n_1, 'n') >= 1) and (J.leggi(v_n_1, 'n') <= 7)) else (J.elemento(V['letture'], J.leggi(v_x_1, 'x')) - 5.15))
                    v_arrivo_1 = ((V['ora'] - (J.elemento(v_e_1, 1) - J.attributo(J.leggi(v_nr_1, 'nr'), 'prima'))) if (J.attributo(J.leggi(v_nr_1, 'nr'), 'prima') > 0) else 0)
                    if (not (J.attributo(J.leggi(v_nr_1, 'nr'), 'certa') and ((J.f_min([(V['ora'] - J.leggi(v_prima_lettura_1, 'prima_lettura')), ((J.elemento(v_e_1, 1) - J.attributo(J.leggi(v_nr_1, 'nr'), 'prima')) if (J.attributo(J.leggi(v_nr_1, 'nr'), 'prima') > 0) else 1000)]) >= 1.15) or ((((J.attributo(J.leggi(v_nr_1, 'nr'), 'vp') >= 0) and (J.attributo(J.leggi(v_nr_1, 'nr'), 'vp') != J.leggi(v_x_1, 'x'))) and (J.f_round((J.leggi(v_arrivo_1, 'arrivo') - J.leggi(v_riletta, 'riletta')), 2) > 0)) and (J.f_round((J.leggi(v_arrivo_1, 'arrivo') - J.f_max([J.leggi(v_prima_lettura_1, 'prima_lettura'), J.elemento(v_e_1, 1)])), 2) >= 1.15))))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if ((((J.elemento(v_e_1, 2) and (V['latenza'] >= 0)) and (not V['latenza_su_tasto'])) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round(V['latenza'], 1))):
                v_u_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
                v_q_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
                for v_f_2 in V['in_viaggio']:
                    if (((((((((J.elemento(v_f_2, 0) != J.elemento(v_e_1, 0)) and J.elemento(v_f_2, 2)) and (J.f_round((J.elemento(v_e_1, 1) - J.elemento(v_f_2, 1)), 1) > 0)) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_f_2, 0)) - J.elemento(v_f_2, 1))) >= 0.05)) and (J.f_round((J.elemento(V['letture'], J.elemento(v_f_2, 0)) - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_round((J.elemento(V['letture'], J.elemento(v_f_2, 0)) - J.elemento(v_e_1, 1)), 1) < J.f_round(V['latenza'], 1))) and (J.f_round((J.elemento(V['letture'], J.elemento(v_f_2, 0)) - J.elemento(v_f_2, 1)), 1) <= 8)) and (J.f_round((V['ora'] - J.elemento(V['letture'], J.elemento(v_f_2, 0))), 1) > 0)) and (((((J.f_length(J.leggi(v_u_1, 'u')) > 2) and (J.elemento(J.leggi(v_u_1, 'u'), 2) == 'lettura')) and (J.elemento(J.leggi(v_u_1, 'u'), 0) == J.concat('0000', J.elemento(v_f_2, 0)))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0) - J.elemento(V['letture'], J.elemento(v_f_2, 0)))) < 0.05)) or ((((J.f_length(J.leggi(v_q_1, 'q')) > 2) and (J.elemento(J.leggi(v_q_1, 'q'), 2) == 'lettura')) and (J.elemento(J.leggi(v_q_1, 'q'), 0) == J.concat('0000', J.elemento(v_f_2, 0)))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_q_1, 'q'), 1), 0) - J.elemento(V['letture'], J.elemento(v_f_2, 0)))) < 0.05)))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if (((J.elemento(v_e_1, 2) and (V['latenza'] >= 0)) and (not V['latenza_su_tasto'])) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)):
                v_u_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
                v_p_1 = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
                v_altra_dopo_1 = (((J.f_length(J.leggi(v_p_1, 'p')) > 2) and (J.elemento(J.leggi(v_p_1, 'p'), 2) == 'lettura')) and (J.f_round((J.f_float(J.elemento(J.leggi(v_p_1, 'p'), 1), 0) - J.elemento(v_e_1, 1)), 1) > 0))
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if ((((((((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (not J.leggi(v_altra_dopo_1, 'altra_dopo'))) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_round((V['ora'] - v_t_2), 1) <= 0.1)) and (J.f_length(J.leggi(v_u_1, 'u')) > 2)) and (J.elemento(J.leggi(v_u_1, 'u'), 2) == 'lettura')) and (J.elemento(J.leggi(v_u_1, 'u'), 0) == J.concat('0000', J.attributo(v_loop_2, 'index0')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_u_1, 'u'), 1), 0) - v_t_2)) < 0.05)):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if ((V['latenza'] >= 0) and (not V['latenza_su_tasto'])):
                for v_f_2, v_loop_2 in J.LoopContext(J.elemento(V['in_viaggio'], slice((J.attributo(v_loop_1, 'index0') + 1), None, None)), J.Indefinito):
                    if ((((J.elemento(v_f_2, 0) == V['ultima']) and (not (J.elemento(v_e_1, 2) and (J.f_round((J.elemento(V['letture'], V['ultima']) - J.elemento(v_e_1, 1)), 1) <= J.f_round((V['latenza'] - 1), 1))))) and ((J.f_round((J.as_timestamp(c.now()) - J.leggi(v_tv, 'tv')), 2) >= J.f_round(V['latenza'], 1)) if (((J.leggi(v_tv, 'tv') > 0) and (J.concat('0000', J.elemento(v_f_2, 0)) == J.elemento(J.leggi(v_su, 'su'), 0))) and (J.f_abs((J.elemento(v_f_2, 1) - J.f_float(J.elemento(J.leggi(v_su, 'su'), 1), 0))) < 0.05)) else (J.f_round((V['ora'] - J.elemento(v_f_2, 1)), 1) >= J.f_round(V['latenza'], 1)))) or (((J.elemento(v_f_2, 0) != J.elemento(v_e_1, 0)) and (not J.elemento(v_f_2, 2))) and (J.f_round((V['ora'] - J.elemento(v_f_2, 1)), 1) > J.f_round(V['latenza'], 1)))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            v_nr2_1 = J.namespace(certa=False)
            for v_k_2 in V['comandi']:
                if (((v_k_2 > 0) and (J.f_round((J.leggi(v_riletta, 'riletta') - v_k_2), 1) > 0)) and (J.f_round((J.leggi(v_riletta, 'riletta') - v_k_2), 1) <= 7.1)):
                    J.imposta_ns(J.leggi(v_nr2_1, 'nr2'), 'certa', True)
            if ((((((((V['latenza'] >= 0) and (not V['latenza_su_tasto'])) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)) and (J.leggi(v_riletta, 'riletta') > 0)) and (J.attributo(J.leggi(v_nr2_1, 'nr2'), 'certa') or (J.f_round((J.leggi(v_riletta, 'riletta') - J.elemento(v_e_1, 1)), 1) >= 8))) and (J.f_int(J.elemento(J.leggi(v_da, 'da'), 1), (-1)) != J.elemento(v_e_1, 0))) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] + 1), 1))) and (J.f_round((J.leggi(v_riletta, 'riletta') - J.elemento(v_e_1, 1)), 1) >= J.f_round((V['latenza'] + 1), 1))):
                v_nc_1 = J.namespace(certa=((not J.elemento(v_e_1, 2)) or (J.f_round((J.leggi(v_riletta, 'riletta') - J.elemento(v_e_1, 1)), 1) >= 8)))
                if (J.f_round((J.elemento(V['letture'], J.f_int(J.elemento(J.leggi(v_da, 'da'), 1))) - J.elemento(v_e_1, 1)), 1) > J.f_round((V['latenza'] - 1), 1)):
                    for v_k_2 in V['comandi']:
                        v_n_2 = v_n_1
                        v_n_2 = J.f_max([J.f_int(J.f_round(J.f_round((((J.elemento(v_e_1, 1) + V['latenza']) + 1) - v_k_2), 1), 0, 'ceil')), 1])
                        if (((v_k_2 > 0) and (J.leggi(v_n_2, 'n') <= 7)) and (J.f_round(((J.leggi(v_riletta, 'riletta') - v_k_2) - J.leggi(v_n_2, 'n')), 2) >= (-0.05))):
                            J.imposta_ns(J.leggi(v_nc_1, 'nc'), 'certa', True)
                if J.attributo(J.leggi(v_nc_1, 'nc'), 'certa'):
                    J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if ((((V['latenza'] < 0) or V['latenza_su_tasto']) or (J.elemento(v_e_1, 2) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) < 0.05))) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= 8)):
                if ((J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= 13) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)):
                    J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
                if ((((J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05) and (J.leggi(v_riletta, 'riletta') > 0)) and (J.f_int(J.elemento(J.leggi(v_da, 'da'), 1), (-1)) != J.elemento(v_e_1, 0))) and (J.f_round((J.leggi(v_riletta, 'riletta') - J.elemento(v_e_1, 1)), 1) >= 8)):
                    J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if (((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) > 0)) and (((J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) < 0.05) or (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) >= 13)) or (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) >= 8))):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if ((((V['latenza'] < 0) or V['latenza_su_tasto']) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)) and (J.f_abs((J.elemento(V['letture'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) < 0.05)):
                v_nq_1 = J.namespace(dopo=False)
                for v_f_2, v_loop_2 in J.LoopContext(J.elemento(V['in_viaggio'], slice((J.attributo(v_loop_1, 'index0') + 1), None, None)), J.Indefinito):
                    if (J.elemento(v_f_2, 0) != J.elemento(v_e_1, 0)):
                        J.imposta_ns(J.leggi(v_nq_1, 'nq'), 'dopo', True)
                if (not J.attributo(J.leggi(v_nq_1, 'nq'), 'dopo')):
                    for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                        if ((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(V['letture'], J.elemento(v_e_1, 0))), 1) > 0)):
                            J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if (((V['latenza_su_tasto'] and (J.f_round((J.elemento(v_e_1, 1) - J.elemento(V['comandi'], J.elemento(v_e_1, 0))), 2) >= 0.05)) and (J.f_round((J.elemento(V['letture'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1)), 1) > 0)) and (J.f_round((J.elemento(V['letture'], J.elemento(v_e_1, 0)) - J.elemento(V['comandi'], J.elemento(v_e_1, 0))), 1) >= 8)):
                for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                    if ((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (J.f_round((v_t_2 - J.elemento(V['letture'], J.elemento(v_e_1, 0))), 1) > 0)):
                        J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            v_nv_1 = J.namespace(prima=False, dopo=False)
            for v_t_2, v_loop_2 in J.LoopContext(V['letture'], J.Indefinito):
                if (((J.attributo(v_loop_2, 'index0') != J.elemento(v_e_1, 0)) and (v_t_2 > J.elemento(V['letture'], J.elemento(v_e_1, 0)))) and (J.f_round((v_t_2 - J.elemento(v_e_1, 1)), 1) <= 0)):
                    J.imposta_ns(J.leggi(v_nv_1, 'nv'), 'prima', True)
            if (((J.elemento(V['letture'], J.elemento(v_e_1, 0)) > 0) and (J.f_round((J.elemento(V['letture'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1)), 1) <= 0)) and (not J.attributo(J.leggi(v_nv_1, 'nv'), 'prima'))):
                for v_f_2, v_loop_2 in J.LoopContext(J.elemento(V['in_viaggio'], slice((J.attributo(v_loop_1, 'index0') + 1), None, None)), J.Indefinito):
                    if (J.elemento(v_f_2, 0) == J.elemento(v_e_1, 0)):
                        for v_t_3, v_loop_3 in J.LoopContext(V['letture'], J.Indefinito):
                            if (((((J.attributo(v_loop_3, 'index0') != J.elemento(v_e_1, 0)) and (v_t_3 > J.elemento(V['letture'], J.elemento(v_e_1, 0)))) and (J.f_round((v_t_3 - J.elemento(v_f_2, 1)), 1) <= 0)) and (v_f_2 not in V['troppo_presto'])) and (J.elemento(v_e_1, 2) or ((J.f_round((v_t_3 - J.elemento(v_e_1, 1)), 1) > J.f_round(V['latenza'], 1)) if ((V['latenza'] >= 0) and (not V['latenza_su_tasto'])) else (J.f_round((v_t_3 - J.elemento(v_e_1, 1)), 1) >= 8)))):
                                J.imposta_ns(J.leggi(v_nv_1, 'nv'), 'dopo', True)
            if J.attributo(J.leggi(v_nv_1, 'nv'), 'dopo'):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'eseguito', True)
            if (not J.attributo(J.leggi(v_ns, 'ns'), 'eseguito')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'i')))
    return ''.join(_o)


def m0393(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {%- set...
    v_s = v_ns = J.MANCANTE
    _o = []
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_ns = J.namespace(i=(-1))
    if ((J.f_length(J.leggi(v_s, 's')) > 2) and (J.elemento(J.leggi(v_s, 's'), 2) in ['scheda', 'lettura'])):
        for v_e_1, v_loop_1 in J.LoopContext(V['in_viaggio'], J.Indefinito):
            if (((J.concat('0000', J.elemento(v_e_1, 0)) == J.elemento(J.leggi(v_s, 's'), 0)) and (J.f_round((J.elemento(v_e_1, 1) - J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)), 2) >= 0.05)) and (J.f_round((J.elemento(v_e_1, 1) - J.elemento(V['comandi'], J.elemento(v_e_1, 0))), 2) >= 0.05)):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.attributo(v_loop_1, 'index0'))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'i')))
    return ''.join(_o)


def m0394(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {%- set...
    v_s = v_ns = v_tt = v_us = v_tv = v_riportata_dopo = v_cong = v_t_cong = v_zero_nel_congelamento = J.MANCANTE
    _o = []
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_ns = J.namespace(t=False)
    v_tt = (J.elemento(J.elemento(V['in_viaggio'], J.f_int(V['tasto_ripetuto'])), 1) if (J.f_int(V['tasto_ripetuto'], (-1)) >= 0) else (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) if (J.f_length(J.leggi(v_s, 's')) > 2) else 0))
    v_us = c.oggetto(c.N('input_text.vmc_master_ultima_scelta_utente'))
    v_tv = (J.f_round(J.as_timestamp(J.attributo(J.leggi(v_us, 'us'), 'last_changed'), 0), 2) if (((((J.f_int(V['tasto_ripetuto'], (-1)) < 0) and (not J.t_none(J.leggi(v_us, 'us')))) and (J.f_length(J.leggi(v_s, 's')) > 2)) and (J.elemento(J.leggi(v_s, 's'), 2) == 'scheda')) and (J.f_abs((J.as_timestamp(J.attributo(J.leggi(v_us, 'us'), 'last_changed'), 0) - J.leggi(v_tt, 'tt'))) < 0.06)) else (-1))
    v_riportata_dopo = ((((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'from_state')))) and (J.f_length(J.leggi(v_s, 's')) > 2)) and ((J.f_round((J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_reported'), 0) - J.leggi(v_tv, 'tv')), 2) > 0.05) if (J.leggi(v_tv, 'tv') > 0) else (J.f_round((J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_reported'), 0) - J.leggi(v_tt, 'tt')), 2) >= 0.05)))
    v_cong = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_cong = (J.f_round(J.as_timestamp(J.attributo(J.leggi(v_cong, 'cong'), 'last_changed'), 0), 1) if (not J.t_none(J.leggi(v_cong, 'cong'))) else 0)
    v_zero_nel_congelamento = ((((J.f_length(J.leggi(v_s, 's')) > 2) and (J.elemento(J.leggi(v_s, 's'), 0) == '00000')) and (not J.t_none(J.leggi(v_cong, 'cong')))) and (((J.attributo(J.leggi(v_cong, 'cong'), 'state') == 'on') and (J.leggi(v_t_cong, 't_cong') <= J.leggi(v_tt, 'tt'))) or ((J.attributo(J.leggi(v_cong, 'cong'), 'state') == 'off') and (J.leggi(v_t_cong, 't_cong') > J.leggi(v_tt, 'tt')))))
    if (((((J.f_length(J.leggi(v_s, 's')) > 2) and ((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') or (J.f_int(V['tasto_ripetuto'], (-1)) >= 0))) and (V['latenza'] >= 0)) and (not J.leggi(v_riportata_dopo, 'riportata_dopo'))) and (not J.leggi(v_zero_nel_congelamento, 'zero_nel_congelamento'))):
        for v_e_1 in V['in_viaggio']:
            if (((J.concat('0000', J.elemento(v_e_1, 0)) == J.elemento(J.leggi(v_s, 's'), 0)) and (J.f_abs((J.elemento(v_e_1, 1) - J.leggi(v_tt, 'tt'))) < 0.05)) and (J.f_round((V['ora'] - J.elemento(v_e_1, 1)), 1) < J.f_round(V['latenza'], 1))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', True)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 't')))
    return ''.join(_o)


def m0395(c, V):
    # {%- set a = trigger.to_state.state.split(',') if trigger.id == 'lettura' and trigger.to...
    v_i = V.get('i', J.MANCANTE)
    v_t = V.get('t', J.MANCANTE)
    v_ts = V.get('ts', J.MANCANTE)
    v_p = V.get('p', J.MANCANTE)
    v_tp = V.get('tp', J.MANCANTE)
    v_nt = V.get('nt', J.MANCANTE)
    v_a = v_s = J.MANCANTE
    _o = []
    v_a = (J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), ',') if ((J.attributo(V['trigger'], 'id') == 'lettura') and (not J.t_none(J.attributo(V['trigger'], 'to_state')))) else [])
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    if ((((J.f_length(J.leggi(v_a, 'a')) > 1) and (J.elemento(J.leggi(v_a, 'a'), 1) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_length(J.leggi(v_s, 's')) > 2)) and (J.elemento(J.leggi(v_s, 's'), 0) != J.elemento(J.leggi(v_a, 'a'), 1))):
        v_i = J.f_int(J.elemento(J.leggi(v_a, 'a'), 1))
        v_t = J.elemento(V['comandi'], J.leggi(v_i, 'i'))
        v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
        v_p = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|')
        v_tp = (J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) if (((J.f_length(J.leggi(v_p, 'p')) > 2) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) else 0)
        v_nt = J.namespace(tasto=False)
        for v_e_1 in V['in_viaggio']:
            if ((J.f_round((J.elemento(v_e_1, 1) - J.leggi(v_t, 't')), 2) >= 0.05) and (J.f_abs((J.elemento(V['comandi'], J.elemento(v_e_1, 0)) - J.elemento(v_e_1, 1))) >= 0.05)):
                J.imposta_ns(J.leggi(v_nt, 'nt'), 'tasto', True)
        _o.append(J.testo((((((((((J.leggi(v_t, 't') > 0) and (not J.attributo(J.leggi(v_nt, 'nt'), 'tasto'))) and (0 < J.f_round((V['ora'] - J.leggi(v_t, 't')), 1) <= 6)) and (J.f_round((J.elemento(V['letture'], J.leggi(v_i, 'i')) - J.leggi(v_t, 't')), 2) >= 0.05)) and (J.leggi(v_ts, 'ts') >= J.elemento(V['letture'], J.leggi(v_i, 'i')))) and (J.f_round((J.leggi(v_ts, 'ts') - J.leggi(v_t, 't')), 1) <= 13)) and (not ((J.elemento(J.leggi(v_s, 's'), 2) == 'scheda') and ((J.f_round((J.elemento(V['letture'], J.f_int(J.elemento(J.leggi(v_s, 's'), 0))) - J.leggi(v_ts, 'ts')), 2) >= 0.05) or (((V['latenza'] >= 0) and (not V['latenza_su_tasto'])) and (J.f_round((V['ora'] - J.leggi(v_ts, 'ts')), 1) >= J.f_round(V['latenza'], 1))))))) and (not ((J.leggi(v_tp, 'tp') > 0) and (J.f_round((J.leggi(v_tp, 'tp') - J.leggi(v_t, 't')), 2) >= 0.05)))) and (not ((((J.f_length(J.leggi(v_p, 'p')) > 2) and (J.elemento(J.leggi(v_p, 'p'), 0) == J.elemento(J.leggi(v_a, 'a'), 1))) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'lettura')) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0) - J.elemento(V['letture'], J.leggi(v_i, 'i')))) < 0.05))))))
    else:
        _o.append(J.testo(False))
    return ''.join(_o)


def m0396(c, V):
    # {%- set s = states('input_text.vmc_master_ultima_scelta_utente').split('|') -%} {%- set...
    v_i = V.get('i', J.MANCANTE)
    v_ts = V.get('ts', J.MANCANTE)
    v_ns = V.get('ns', J.MANCANTE)
    v_c = V.get('c', J.MANCANTE)
    v_rimandata = V.get('rimandata', J.MANCANTE)
    v_s = v_inquinanti = v_umidita_da_0 = J.MANCANTE
    _o = []
    v_s = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|')
    v_inquinanti = (c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and (c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_co2'), 'Allerta') or c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_voc'), 'Allerta')))
    v_umidita_da_0 = (((c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('sensor.vmc_master_alert_monitoraggio_umidita'), 'Allerta')) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off'))
    if (((((J.attributo(V['trigger'], 'id') == 'comando') and (not J.t_none(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'context'), 'user_id')))) and (J.leggi(v_inquinanti, 'inquinanti') or (J.leggi(v_umidita_da_0, 'umidita_da_0') and (J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'service') == c.N('vmc_master_velocita_0'))))) and (J.f_length(J.leggi(v_s, 's')) == 3)) and (J.elemento(J.leggi(v_s, 's'), 2) in ['scheda', 'lettura'])):
        v_i = J.elemento(V['codici'], J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'data'), 'service'))
        v_ts = J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0)
        v_ns = J.namespace(dopo=False)
        for v_t_1, v_loop_1 in J.LoopContext(V['comandi'], J.Indefinito):
            if ((J.attributo(v_loop_1, 'index0') != J.leggi(v_i, 'i')) and (J.f_round((v_t_1 - J.leggi(v_ts, 'ts')), 1) > 0)):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'dopo', True)
        v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
        v_rimandata = (((J.f_length(J.leggi(v_c, 'c')) == 16) and (J.f_round((J.elemento(V['comandi'], J.leggi(v_i, 'i')) - J.leggi(v_ts, 'ts')), 1) > 0)) and (J.f_float(J.elemento(J.leggi(v_c, 'c'), (8 + J.leggi(v_i, 'i'))), 0) == 0))
        _o.append(J.testo(((((J.elemento(J.leggi(v_s, 's'), 0) == J.concat('0000', J.leggi(v_i, 'i'))) and (J.leggi(v_ts, 'ts') > 0)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'dopo'))) and ((((V['ultima'] == J.leggi(v_i, 'i')) and (J.f_round((J.elemento(V['letture'], J.leggi(v_i, 'i')) - J.leggi(v_ts, 'ts')), 1) >= 0)) and (J.f_round((V['ora'] - J.elemento(V['letture'], J.leggi(v_i, 'i'))), 1) <= 8)) or (J.leggi(v_rimandata, 'rimandata') and (J.f_round((V['ora'] - J.elemento(V['comandi'], J.leggi(v_i, 'i'))), 1) <= 8))))))
    else:
        _o.append(J.testo(False))
    return ''.join(_o)


def m0397(c, V):
    # {%- set p = ((trigger.from_state.state if trigger.from_state is not none else '') if re...
    v_p = v_chiavi = v_inizio = v_t_inizio = v_ora = v_ora_vera = v_r = v_tempo_vmc = v_ns = v_memorie_pdr = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo(((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else '') if J.attributo(V['repeat'], 'first') else V['qc1_lettura_in_viaggio']), 'split'), '|') + ['', '0', ''])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_inizio = (J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_inizio, 'inizio'))) else 0)
    v_ora = J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)
    v_ora_vera = (J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed'), 0) if ((((not J.t_none(J.attributo(V['trigger'], 'from_state'))) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and (J.elemento(J.leggi(v_p, 'p'), 3) == '')) and (J.f_abs((J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'from_state'), 'last_changed'), 0) - J.leggi(v_ora, 'ora'))) < 0.06)) else 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_tempo_vmc = J.f_float(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0), 'rstrip'), 't'), (-1))
    v_ns = J.namespace(memoria='', letta=False, memoria_pdr='', t_memoria_pdr=0)
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    v_memorie_pdr = [c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]
    for v_m_1, v_loop_1 in J.LoopContext(J.leggi(v_memorie_pdr, 'memorie_pdr'), J.Indefinito):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria_pdr', J.elemento(J.leggi(v_chiavi, 'chiavi'), J.attributo(v_loop_1, 'index0')))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't_memoria_pdr', J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0))
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if ((((J.f_round((J.f_float(v_x_1, 0) - J.leggi(v_ora, 'ora')), 2) >= 0.05) and (J.f_float(v_x_1, 0) < J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.f_float(v_x_1, 0)) >= 0.05)) and (not ((J.leggi(v_tempo_vmc, 'tempo_vmc') > 0) and (J.f_round((J.f_float(v_x_1, 0) - J.leggi(v_ora, 'ora')), 1) < J.f_round(J.leggi(v_tempo_vmc, 'tempo_vmc'), 1))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'letta', True)
    if (((((((((V['codice'] == '00000') and (V['allerta_scelta'] == 'congelamento')) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria') != '')) and (V['ts_scelta'] >= J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1))) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (((J.leggi(v_ora, 'ora') > J.leggi(v_t_inizio, 't_inizio')) and (J.elemento(J.leggi(v_p, 'p'), 0) != '00000')) or (((((J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda') and ((J.elemento(J.leggi(v_p, 'p'), 0) != '00000') or (J.leggi(v_ora, 'ora') < J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1)))) and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.leggi(v_ora, 'ora')) <= 12)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'letta'))))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    elif (((((((((V['codice'] == '00000') and (V['allerta_scelta'] == 'pdr')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria_pdr') != '')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_co2_o_voc_pdr'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'off')) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria_pdr'))) and ((((J.leggi(v_ora_vera, 'ora_vera') > J.attributo(J.leggi(v_ns, 'ns'), 't_memoria_pdr')) if (J.leggi(v_ora_vera, 'ora_vera') > 0) else (J.leggi(v_ora, 'ora') > J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 't_memoria_pdr'), 1))) or (J.elemento(J.leggi(v_p, 'p'), 3) == 'pdr')) or ((not J.attributo(V['repeat'], 'first')) and ((J.f_round((J.attributo(J.leggi(v_ns, 'ns'), 't_memoria_pdr') - V['ts_scelta']), 2) < 0.1) or (J.leggi(v_ora, 'ora') >= J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 't_memoria_pdr'), 1)))))) and (c.is_state(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), "Se ne sconsiglia l'impiego") or ((V['ts_scelta'] - J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')), 'last_changed'), 0)) < J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16)))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    return ''.join(_o)


def m0398(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_scelta_prima_dello_zero ~ '_congelam...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_congelamento')))
    return ''.join(_o)


def m0399(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_congelamento')), ',')))
    return ''.join(_o)


def m0400(c, V):
    # {{ qc1_scelta_prima_dello_zero != '' and allerta_scelta == 'congelamento' }}
    _o = []
    _o.append(J.testo(((V['qc1_scelta_prima_dello_zero'] != '') and (V['allerta_scelta'] == 'congelamento'))))
    return ''.join(_o)


def m0401(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_scelta_prima_dello_zero ~ '_un_solo_...
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_un_solo_avvio')))
    return ''.join(_o)


def m0402(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_un_solo_avvio', 'input_boolean.vmc_master...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_scelta_prima_dello_zero'], '_un_solo_avvio')), ',')))
    return ''.join(_o)


def m0403(c, V):
    # {{ qc1_scelta_prima_dello_zero != '' and allerta_scelta == 'pdr' }}
    _o = []
    _o.append(J.testo(((V['qc1_scelta_prima_dello_zero'] != '') and (V['allerta_scelta'] == 'pdr'))))
    return ''.join(_o)


def m0404(c, V):
    # {%- set ns = namespace(zero=false) -%}{%- for e in states('input_text.vmc_master_comand...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(zero=False)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == '0')) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - V['ts_scelta'])) < 0.05)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'zero', True)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'zero')))
    return ''.join(_o)


def m0405(c, V):
    # {%- set ns = namespace(zero=false) -%}{%- for e in states('input_text.vmc_master_comand...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(zero=False)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == '0')) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - V['ts_scelta'])) < 0.05)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'zero', True)
    _o.append(J.testo((((((J.attributo(V['repeat'], 'first') and (V['codice'] == '00000')) and (V['allerta_scelta'] == 'pdr')) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')) and (J.f_abs((J.as_timestamp(c.now()) - V['ts_scelta'])) < 0.1)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'zero')))))
    return ''.join(_o)


def m0406(c, V):
    # {%- set v = states('input_text.vmc_master_comandi_in_viaggio').split('|') -%} {%- set l...
    v_v = v_lat = v_ns = J.MANCANTE
    _o = []
    v_v = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|')
    v_lat = J.f_float(J.chiama(J.attributo(J.elemento(J.leggi(v_v, 'v'), 0), 'rstrip'), 't'), (-1))
    v_ns = J.namespace(zero=False)
    for v_e_1 in J.elemento(J.leggi(v_v, 'v'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == '0')) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - V['ts_scelta'])) < 0.05)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'zero', True)
    _o.append(J.testo((((((((V['codice'] == '00000') and (V['allerta_scelta'] == 'pdr')) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')) and J.attributo(J.leggi(v_ns, 'ns'), 'zero')) and (J.leggi(v_lat, 'lat') >= 0)) and (J.f_round((J.as_timestamp(c.now()) - V['ts_scelta']), 1) < J.f_round(J.leggi(v_lat, 'lat'), 1))) and (J.attributo(V['repeat'], 'index') < 10))))
    return ''.join(_o)


def m0407(c, V):
    # {{ [((states('input_text.vmc_master_comandi_in_viaggio').split('|')[0].rstrip('t') | fl...
    _o = []
    _o.append(J.testo((J.f_max([J.f_round((J.f_float(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0), 'rstrip'), 't'), 0) - (J.as_timestamp(c.now()) - V['ts_scelta'])), 2), 0]) + 0.2)))
    return ''.join(_o)


def m0408(c, V):
    # {{ '' if repeat.first else qc1_lettura_in_viaggio }}
    _o = []
    _o.append(J.testo(('' if J.attributo(V['repeat'], 'first') else V['qc1_lettura_in_viaggio'])))
    return ''.join(_o)


def m0409(c, V):
    # {{ qc1_attesa_secondi }}
    _o = []
    _o.append(J.testo(V['qc1_attesa_secondi']))
    return ''.join(_o)


def m0410(c, V):
    # {%- set s = (states('input_text.vmc_master_scelta_di_prima').split('|') + ['', '0', '']...
    v_s = v_ns = J.MANCANTE
    _o = []
    v_s = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    v_ns = J.namespace(zero=False)
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        v_x_1 = J.MANCANTE
        v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
        if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == '0')) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - V['ts_scelta'])) < 0.05)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'zero', True)
    _o.append(J.testo(((((J.elemento(J.leggi(v_s, 's'), 2) == 'lettura') and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > (V['ts_scelta'] - 0.05))) and (J.f_join(J.leggi(v_s, 's'), '|') != V['qc1_lettura_vista'])) or (not J.attributo(J.leggi(v_ns, 'ns'), 'zero')))))
    return ''.join(_o)


def m0411(c, V):
    # {{ qc1_attesa_lettura }}
    _o = []
    _o.append(J.testo(V['qc1_attesa_lettura']))
    return ''.join(_o)


def m0412(c, V):
    # {%- set s = (states('input_text.vmc_master_scelta_di_prima').split('|') + ['', '0', '']...
    v_s = J.MANCANTE
    _o = []
    v_s = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_scelta_di_prima')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))
    _o.append(J.testo((J.f_join(J.leggi(v_s, 's'), '|') if (((V['qc1_attesa_lettura'] and (J.elemento(J.leggi(v_s, 's'), 2) == 'lettura')) and (J.f_float(J.elemento(J.leggi(v_s, 's'), 1), 0) > (V['ts_scelta'] - 0.05))) and (J.f_join(J.leggi(v_s, 's'), '|') != V['qc1_lettura_vista'])) else '')))
    return ''.join(_o)


def m0413(c, V):
    # {{ qc1_lettura_in_viaggio == '' }}
    _o = []
    _o.append(J.testo((V['qc1_lettura_in_viaggio'] == '')))
    return ''.join(_o)


def m0414(c, V):
    # {{ in_viaggio | length == 0 or nell_attesa_alla_scelta }}
    _o = []
    _o.append(J.testo(((J.f_length(V['in_viaggio']) == 0) or V['nell_attesa_alla_scelta'])))
    return ''.join(_o)


def m0415(c, V):
    # {%- set p = (trigger.from_state.state if trigger.from_state is not none else '').split(...
    v_p = v_chiavi = v_inizio = v_t_inizio = v_ora = v_r = v_tempo_vmc = v_ns = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_chiavi = ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']
    v_inizio = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    v_t_inizio = (J.as_timestamp(J.attributo(J.leggi(v_inizio, 'inizio'), 'last_changed'), 0) if (not J.t_none(J.leggi(v_inizio, 'inizio'))) else 0)
    v_ora = J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_tempo_vmc = J.f_float(J.chiama(J.attributo(J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0), 'rstrip'), 't'), (-1))
    v_ns = J.namespace(memoria='', letta=False)
    for v_k_1 in J.leggi(v_chiavi, 'chiavi'):
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'memoria', v_k_1)
    for v_x_1 in (J.leggi(v_r, 'r') if (J.f_length(J.leggi(v_r, 'r')) == 8) else []):
        if ((((J.f_round((J.f_float(v_x_1, 0) - J.leggi(v_ora, 'ora')), 2) >= 0.05) and (J.f_float(v_x_1, 0) < J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.f_float(v_x_1, 0)) >= 0.05)) and (not ((J.leggi(v_tempo_vmc, 'tempo_vmc') > 0) and (J.f_round((J.f_float(v_x_1, 0) - J.leggi(v_ora, 'ora')), 1) < J.f_round(J.leggi(v_tempo_vmc, 'tempo_vmc'), 1))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'letta', True)
    if ((((((((((((((((V['qc1_scelta_prima_dello_zero'] == '') and (V['codice'] == '00000')) and (V['allerta_scelta'] == '')) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')) and (not J.t_none(J.leggi(v_inizio, 'inizio')))) and (J.attributo(J.leggi(v_inizio, 'inizio'), 'state') == 'on')) and (J.attributo(J.leggi(v_ns, 'ns'), 'memoria') != '')) and (V['ts_scelta'] >= J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1))) and ((J.leggi(v_t_inizio, 't_inizio') - V['ts_scelta']) <= 1)) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))) != J.attributo(J.leggi(v_ns, 'ns'), 'memoria'))) and (J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda')) and ((J.elemento(J.leggi(v_p, 'p'), 0) != '00000') or (J.leggi(v_ora, 'ora') < J.f_round(J.leggi(v_t_inizio, 't_inizio'), 1)))) and (0 < J.leggi(v_ora, 'ora') <= J.leggi(v_t_inizio, 't_inizio'))) and ((J.leggi(v_t_inizio, 't_inizio') - J.leggi(v_ora, 'ora')) <= 12)) and (not J.attributo(J.leggi(v_ns, 'ns'), 'letta'))):
        _o.append(J.testo(J.elemento(J.leggi(v_chiavi, 'chiavi'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))))
    return ''.join(_o)


def m0416(c, V):
    # {{ 'input_boolean.vmc_master_spia_velocita_' ~ qc1_zero_all_inizio ~ '_congelamento' }}
    _o = []
    _o.append(J.testo(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_zero_all_inizio'], '_congelamento')))
    return ''.join(_o)


def m0417(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_congelamento', 'input_boolean.vmc_master_...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_1_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_2_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_3_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_4_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_notturna_congelamento'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_congelamento')], c.test('eq'), J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['qc1_zero_all_inizio'], '_congelamento')), ',')))
    return ''.join(_o)


def m0418(c, V):
    # {{ qc1_zero_all_inizio != '' }}
    _o = []
    _o.append(J.testo((V['qc1_zero_all_inizio'] != '')))
    return ''.join(_o)


def m0419(c, V):
    # {%- set fonte = trigger.to_state.state.split('|')[2] -%} {%- set inquinanti = is_state(...
    v_fonte = v_inquinanti = v_umidita = v_avvio = J.MANCANTE
    _o = []
    v_fonte = J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2)
    v_inquinanti = (c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc_partenza_ritorno_velocita_0'), 'on'))
    v_umidita = (c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on'))
    v_avvio = (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_co2_o_voc')), 'last_changed'), 0) if J.leggi(v_inquinanti, 'inquinanti') else (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) if J.leggi(v_umidita, 'umidita') else 0))
    _o.append(J.testo((((((V['codice'] == '00000') and (V['allerta_scelta'] == '')) and (J.leggi(v_avvio, 'avvio') > 0)) and (J.f_round((J.f_round(J.leggi(v_avvio, 'avvio'), 1) - V['ts_scelta']), 1) == 0)) and ((J.leggi(v_fonte, 'fonte') == 'lettura') or ((J.leggi(v_fonte, 'fonte') == 'scheda') and ((J.leggi(v_avvio, 'avvio') - J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed'), 0)) >= 0.05))))))
    return ''.join(_o)


def m0420(c, V):
    # {%- set fh = states.input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_pe...
    v_fh = v_fc = J.MANCANTE
    _o = []
    v_fh = c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'))
    v_fc = c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'))
    _o.append(J.testo((((((((V['codice'] == '00000') and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'lettura')) and (not J.t_none(J.leggi(v_fh, 'fh')))) and (not J.t_none(J.leggi(v_fc, 'fc')))) and (J.attributo(J.leggi(v_fh, 'fh'), 'state') == 'off')) and (J.attributo(J.leggi(v_fc, 'fc'), 'state') == 'off')) and (0 <= J.f_round((J.f_round(J.f_max([J.as_timestamp(J.attributo(J.leggi(v_fh, 'fh'), 'last_changed'), 0), J.as_timestamp(J.attributo(J.leggi(v_fc, 'fc'), 'last_changed'), 0)]), 1) - V['ts_scelta']), 1) <= 0.1))))
    return ''.join(_o)


def m0421(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_r = v_tasto = v_nv = v_finestra = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_tasto = (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')
    v_nv = J.namespace(l=[])
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        J.imposta_ns(J.leggi(v_nv, 'nv'), 'l', (J.attributo(J.leggi(v_nv, 'nv'), 'l') + [J.elemento(J.chiama(J.attributo(v_e_1, 'split'), '@'), 0)]))
    v_finestra = (8 if J.leggi(v_tasto, 'tasto') else 13)
    v_ns = J.namespace(l=[], senza=[])
    if (J.f_length(V['in_viaggio']) > 0):
        J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', V['in_viaggio'])
    else:
        for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
            v_arrivato_1 = J.MANCANTE
            v_arrivato_1 = ((((J.leggi(v_tasto, 'tasto') and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index0')), 0) - J.f_float(v_t_1, 0)), 2) >= 0.05)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index0')), 0) <= V['ts_scelta'])) and (J.f_string(J.attributo(v_loop_1, 'index0')) not in J.attributo(J.leggi(v_nv, 'nv'), 'l')))
            if (((J.attributo(v_loop_1, 'index0') != V['indice']) and (0 <= J.f_round((V['ts_scelta'] - J.f_float(v_t_1, 0)), 1) <= J.leggi(v_finestra, 'finestra'))) and (not J.leggi(v_arrivato_1, 'arrivato'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    for v_i_1 in J.attributo(J.leggi(v_ns, 'ns'), 'l'):
        if ((not ((V['zero_in_uso_all_avvio'] and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(v_i_1)), 0) - V['ts_scelta']), 1) == 0))) and (not (((V['zero_vista_dalla_ripresa_free'] and (J.f_int(v_i_1) == 7)) and (J.f_length(J.leggi(v_c, 'c')) >= 8)) and (0 <= J.f_round((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(v_i_1)), 0) - V['ts_scelta']), 1) <= 0.1)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'senza', (J.attributo(J.leggi(v_ns, 'ns'), 'senza') + [v_i_1]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'senza')))
    return ''.join(_o)


def m0422(c, V):
    # {{ codice == '00000' and allerta_scelta == '' and (is_state('input_boolean.vmc_master_s...
    _o = []
    _o.append(J.testo(((((V['codice'] == '00000') and (V['allerta_scelta'] == '')) and (c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on') or (c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')))) and (not ((J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1) or (J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1))))))
    return ''.join(_o)


def m0423(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (not V['zero_vista'])) else []), J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.f_float(v_t_1, 0) >= V['ts_scelta'])):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0424(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(ultimo=0)
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')))
    return ''.join(_o)


def m0425(c, V):
    # {{ (invio_tasto_ripetuto | float(0) if invio_tasto_ripetuto | float(0) > 0 else ((trigg...
    _o = []
    _o.append(J.testo(((J.f_float(V['invio_tasto_ripetuto'], 0) if (J.f_float(V['invio_tasto_ripetuto'], 0) > 0) else (J.f_float(J.elemento((J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), '|') + ['', '0']), 1), 0) if ((J.elemento((J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), '|') + ['', '0', '']), 0) == J.concat('0000', V['tasto_prima_in_viaggio'])) and (J.elemento((J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'from_state'), 'state'), 'split'), '|') + ['', '0', '']), 2) == 'scheda')) else J.f_float(J.elemento(V['tasto_vecchio_in_viaggio'], 1), 0))) if (J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0) else 0)))
    return ''.join(_o)


def m0426(c, V):
    # {{ in_viaggio | length > 0 or tasto_prima_in_viaggio | int(-1) >= 0 or qc5_dopo_lo_scad...
    _o = []
    _o.append(J.testo((((J.f_length(V['in_viaggio']) > 0) or (J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0)) or (V['qc5_dopo_lo_scadere'] != ''))))
    return ''.join(_o)


def m0427(c, V):
    # {%- set avvio = states('input_select.vmc_master_speed_umidita') -%} {%- set nomi = ['Ve...
    v_memorie = V.get('memorie', J.MANCANTE)
    v_avvio = v_nomi = v_avvio_umidita = v_ns = v_ripristino_nello_stesso_decimo = v_e = v_memorie_umidita = v_copia_dopo_lo_scadere = v_fine_umidita = J.MANCANTE
    _o = []
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_avvio_umidita = ((((c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (V['ts_scelta'] >= J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita')), 'last_changed'), 0))) and (J.elemento(J.leggi(v_nomi, 'nomi'), V['indice']) in (['Free Cooling', 'Velocità 1'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.leggi(v_avvio, 'avvio')]))) and ((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and (not (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'on') and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))))) or ((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)))))
    v_avvio_umidita = (J.leggi(v_avvio_umidita, 'avvio_umidita') or (V['avvio_umidita_alla_scelta'] and c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'off')))
    if (V['allerta_scelta'] == 'delta'):
        v_memorie = [c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore'))]
    elif (V['allerta_scelta'] == 'pdr'):
        v_memorie = [c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]
    else:
        v_memorie = []
    v_ns = J.namespace(accesa=False, spenta=0)
    for v_m_1 in J.leggi(v_memorie, 'memorie'):
        if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'accesa', True)
        if (not J.t_none(v_m_1)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spenta', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
    v_ripristino_nello_stesso_decimo = ((((J.f_length(J.leggi(v_memorie, 'memorie')) > 0) and (not J.attributo(J.leggi(v_ns, 'ns'), 'accesa'))) and (J.f_round((J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), 1) - V['ts_scelta']), 1) == 0)) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda'))
    v_e = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_evento_allo_scadere')), 'split'), '|') + ['0', '0', '']), slice(None, 3, None))
    v_memorie_umidita = {'umidita_velocita_0': 0, 'umidita_velocita_1': 1, 'umidita_velocita_2': 2, 'umidita_velocita_3': 3, 'umidita_velocita_4': 4, 'umidita_velocita_iperventilazione': 5, 'umidita_velocita_notturna': 6, 'umidita_velocita_free_cooling': 7}
    v_copia_dopo_lo_scadere = (((((V['qc5_dopo_lo_scadere'] == 'evento') and J.leggi(v_avvio_umidita, 'avvio_umidita')) and (J.elemento(J.leggi(v_e, 'e'), 2) in J.leggi(v_memorie_umidita, 'memorie_umidita'))) and (J.elemento(J.leggi(v_memorie_umidita, 'memorie_umidita'), J.elemento(J.leggi(v_e, 'e'), 2)) != V['indice'])) and (not (((J.elemento(J.leggi(v_e, 'e'), 2) == 'umidita_velocita_0') and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'off'))))
    v_fine_umidita = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita')), 'last_changed'), 0) + J.f_float(c.states(c.N('input_number.vmc_master_attesa_umidita_fine')), 28))
    _o.append(J.testo(((((V['qc5_dopo_lo_scadere'] not in ['', 'evento']) or J.leggi(v_copia_dopo_lo_scadere, 'copia_dopo_lo_scadere')) or ((J.leggi(v_avvio_umidita, 'avvio_umidita') and (J.f_length(V['in_viaggio']) > 0)) and (J.f_round((J.f_max([(J.f_float(V['invio_in_viaggio'], 0) + 8), J.as_timestamp(c.now())]) - J.leggi(v_fine_umidita, 'fine_umidita')), 1) < (-1)))) or (not ((((((V['allerta_scelta'] == 'delta') and (V['codice'] == '00001')) and (not c.is_state(c.N('sensor.vmc_master_delta_temp_verifica_soglia'), 'Si'))) or (((V['allerta_scelta'] == 'pdr') and (V['codice'] == '00000')) and (not c.is_state(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), "Se ne sconsiglia l'impiego")))) and (not J.leggi(v_ripristino_nello_stesso_decimo, 'ripristino_nello_stesso_decimo'))) or J.leggi(v_avvio_umidita, 'avvio_umidita'))))))
    return ''.join(_o)


def m0428(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.attributo(V['repeat'], 'index') == 1)) else []), J.Indefinito):
        if (((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['in_viaggio'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) == 0)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0429(c, V):
    # {{ zero_vista and not (((as_timestamp(states.input_boolean.vmc_master_congelamento_veri...
    _o = []
    _o.append(J.testo((V['zero_vista'] and (not ((J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1) or (J.f_abs(J.f_round((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia')), 'last_changed'), 0) - V['ts_scelta']), 1)) <= 0.1))))))
    return ''.join(_o)


def m0430(c, V):
    # {{ in_viaggio + ([] if zero_vista or zero_in_uso_all_avvio else nello_stesso_istante) }}
    _o = []
    _o.append(J.testo((V['in_viaggio'] + ([] if (V['zero_vista'] or V['zero_in_uso_all_avvio']) else V['nello_stesso_istante']))))
    return ''.join(_o)


def m0431(c, V):
    # {{ pari_alla_scelta + ([] if zero_vista or zero_in_uso_all_avvio else nello_stesso_ista...
    _o = []
    _o.append(J.testo((V['pari_alla_scelta'] + ([] if (V['zero_vista'] or V['zero_in_uso_all_avvio']) else V['nello_stesso_istante']))))
    return ''.join(_o)


def m0432(c, V):
    # {{ [invio_in_viaggio | float(0), ts_scelta] | max if nello_stesso_istante | length > 0 ...
    _o = []
    _o.append(J.testo((J.f_max([J.f_float(V['invio_in_viaggio'], 0), V['ts_scelta']]) if (((J.f_length(V['nello_stesso_istante']) > 0) and (not V['zero_vista'])) and (not V['zero_in_uso_all_avvio'])) else V['invio_in_viaggio'])))
    return ''.join(_o)


def m0433(c, V):
    # {%- set ns = namespace(t=0, accesa=false, spenta=0) -%} {%- if qc5_dopo_lo_scadere == '...
    v_s = V.get('s', J.MANCANTE)
    v_e = 2.718281828459045
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(t=0, accesa=False, spenta=0)
    if (V['qc5_dopo_lo_scadere'] == 'delta'):
        v_s = c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'))
        if ((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') == 'off')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0))
    elif (V['qc5_dopo_lo_scadere'] == 'pdr'):
        for v_m_1 in [c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio')), c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'))]:
            if ((not J.t_none(v_m_1)) and (J.attributo(v_m_1, 'state') == 'on')):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'accesa', True)
            if (not J.t_none(v_m_1)):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'spenta', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'spenta'), J.as_timestamp(J.attributo(v_m_1, 'last_changed'), 0)]))
        if (not J.attributo(J.leggi(v_ns, 'ns'), 'accesa')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.attributo(J.leggi(v_ns, 'ns'), 'spenta'))
    elif (V['qc5_dopo_lo_scadere'] in ['umidita_fine', 'umidita_avvio']):
        v_s = c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'))
        if ((not J.t_none(J.leggi(v_s, 's'))) and (J.attributo(J.leggi(v_s, 's'), 'state') == ('off' if (V['qc5_dopo_lo_scadere'] == 'umidita_fine') else 'on'))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.as_timestamp(J.attributo(J.leggi(v_s, 's'), 'last_changed'), 0))
    elif (V['qc5_dopo_lo_scadere'] == 'evento'):
        v_e = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_evento_allo_scadere')), 'split'), '|') + ['0', '0']), slice(None, 2, None))
        J.imposta_ns(J.leggi(v_ns, 'ns'), 't', (J.f_float(J.elemento(J.leggi(v_e, 'e'), 0), 0) if (J.f_float(J.elemento(J.leggi(v_e, 'e'), 0), 0) > V['ts_scelta']) else J.f_float(J.elemento(J.leggi(v_e, 'e'), 1), 0)))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 't')))
    return ''.join(_o)


def m0434(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (V['qc5_dopo_lo_scadere'] != '')) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['in_viaggio'])) and (J.f_float(v_t_1, 0) > (V['ts_scelta'] - 0.05))) and ((J.f_float(V['qc5_ora_dell_evento'], 0) == 0) or (J.f_float(v_t_1, 0) <= (J.f_float(V['qc5_ora_dell_evento'], 0) + 0.15)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0435(c, V):
    # {{ in_viaggio + qc5_comandi_dell_evento }}
    _o = []
    _o.append(J.testo((V['in_viaggio'] + V['qc5_comandi_dell_evento'])))
    return ''.join(_o)


def m0436(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=(V['pari_alla_scelta'] + V['qc5_comandi_dell_evento']))
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if ((J.f_length(J.leggi(v_c, 'c')) >= 8) and (V['qc5_dopo_lo_scadere'] != '')) else []), J.Indefinito):
        if (((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') in V['in_viaggio'])) and (J.attributo(v_loop_1, 'index0') not in J.attributo(J.leggi(v_ns, 'ns'), 'l'))) and (J.f_float(v_t_1, 0) > (V['ts_scelta'] - 0.05))) and ((J.f_float(V['qc5_ora_dell_evento'], 0) == 0) or (J.f_float(v_t_1, 0) <= (J.f_float(V['qc5_ora_dell_evento'], 0) + 0.15)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0437(c, V):
    # {{ [invio_in_viaggio | float(0), as_timestamp(now())] | max if qc5_dopo_lo_scadere != '...
    _o = []
    _o.append(J.testo((J.f_max([J.f_float(V['invio_in_viaggio'], 0), J.as_timestamp(c.now())]) if (((V['qc5_dopo_lo_scadere'] != '') and (J.f_float(V['qc5_ora_dell_evento'], 0) == 0)) and (J.attributo(V['repeat'], 'index') <= 15)) else V['invio_in_viaggio'])))
    return ''.join(_o)


def m0438(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_lettura = v_letta_dalle = v_nomi = v_tasto_arrivato = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_tasto_arrivato = (((J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(V['tasto_prima_in_viaggio'])))) and (J.f_round((J.leggi(v_letta_dalle, 'letta_dalle') - V['ts_scelta']), 2) > 0))
    v_ns = J.namespace(ultimo=J.f_max([(0 if ((J.leggi(v_tasto_arrivato, 'tasto_arrivato') and (J.f_int(V['tasto_prima_in_viaggio']) not in V['in_viaggio'])) and (J.f_float(V['invio_in_viaggio'], 0) <= J.f_float(V['invio_tasto_di_prima'], 0))) else J.f_float(V['invio_in_viaggio'], 0)), (0 if J.leggi(v_tasto_arrivato, 'tasto_arrivato') else J.f_float(V['invio_tasto_di_prima'], 0))]), nuovo=False)
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (not (((J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0'))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))) and (not ((V['qc5_dopo_lo_scadere'] == 'evento') and (J.f_float(v_t_1, 0) > V['ts_scelta'])))))) and (not ((J.leggi(v_tasto_arrivato, 'tasto_arrivato') and (J.f_int(V['tasto_prima_in_viaggio']) not in V['in_viaggio'])) and (J.f_float(v_t_1, 0) <= J.f_float(V['invio_tasto_di_prima'], 0))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['pari_alla_scelta'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) > (1 if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']) else 0))) and (not (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'nuovo', True)
    _o.append(J.testo(((J.attributo(J.leggi(v_ns, 'ns'), 'nuovo') or ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')) >= 8)) or (J.attributo(V['repeat'], 'index') >= 30))))
    return ''.join(_o)


def m0439(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = v_lettura = v_letta_dalle = v_nomi = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.attributo(v_loop_1, 'index0') not in V['pari_alla_scelta'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) > 1)) and (not (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0440(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = v_lettura = v_letta_dalle = v_nomi = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(ultimo=0, nuovo=False)
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') != V['indice']) and ((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) or (J.f_float(v_t_1, 0) > V['ts_scelta']))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
            if (((J.attributo(v_loop_1, 'index0') not in V['pari_alla_scelta']) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) > (1 if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']) else 0))) and ((J.attributo(v_loop_1, 'index0') in V['nuovi_in_viaggio']) or (not (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05)))))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'nuovo', True)
    _o.append(J.testo(((J.attributo(J.leggi(v_ns, 'ns'), 'nuovo') and ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')) < 8)) and (J.attributo(V['repeat'], 'index') <= 30))))
    return ''.join(_o)


def m0441(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = v_lettura = v_letta_dalle = v_nomi = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=[])
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['pari_alla_scelta'])) and (J.f_round((J.f_float(v_t_1, 0) - V['ts_scelta']), 1) > (1 if (J.attributo(v_loop_1, 'index0') in V['in_viaggio']) else 0))) and ((J.attributo(v_loop_1, 'index0') in V['nuovi_in_viaggio']) or (not (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0')))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05)))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0442(c, V):
    # {{ states('input_text.vmc_master_ultimi_comandi_automazione').split('|') }}
    _o = []
    _o.append(J.testo(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')))
    return ''.join(_o)


def m0443(c, V):
    # {{ in_viaggio + nuovi + ([tasto_prima_in_viaggio | int] if tasto_prima_in_viaggio | int...
    _o = []
    _o.append(J.testo(((V['in_viaggio'] + V['nuovi']) + ([J.f_int(V['tasto_prima_in_viaggio'])] if (J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0) else []))))
    return ''.join(_o)


def m0444(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_lettura = v_letta_dalle = v_nomi = v_tasto_arrivato = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_lettura = c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato'))
    v_letta_dalle = (J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')), 'last_changed'), 0) if (not J.t_none(c.oggetto(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato')))) else 0)
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_tasto_arrivato = (((J.f_int(V['tasto_prima_in_viaggio'], (-1)) >= 0) and (J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.f_int(V['tasto_prima_in_viaggio'])))) and (J.f_round((J.leggi(v_letta_dalle, 'letta_dalle') - V['ts_scelta']), 2) > 0))
    v_ns = J.namespace(ultimo=J.f_max([(0 if ((J.leggi(v_tasto_arrivato, 'tasto_arrivato') and (J.f_int(V['tasto_prima_in_viaggio']) not in V['in_viaggio'])) and (J.f_float(V['invio_in_viaggio'], 0) <= J.f_float(V['invio_tasto_di_prima'], 0))) else J.f_float(V['invio_in_viaggio'], 0)), (0 if J.leggi(v_tasto_arrivato, 'tasto_arrivato') else J.f_float(V['invio_tasto_di_prima'], 0))]))
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') in V['nuovi']) or (((J.attributo(v_loop_1, 'index0') in V['in_viaggio']) and (not (((J.leggi(v_lettura, 'lettura') == J.elemento(J.leggi(v_nomi, 'nomi'), J.attributo(v_loop_1, 'index0'))) and (J.leggi(v_letta_dalle, 'letta_dalle') <= (J.f_float(v_t_1, 0) + 0.05))) and (not ((V['qc5_dopo_lo_scadere'] == 'evento') and (J.f_float(v_t_1, 0) > V['ts_scelta'])))))) and (not ((J.leggi(v_tasto_arrivato, 'tasto_arrivato') and (J.f_int(V['tasto_prima_in_viaggio']) not in V['in_viaggio'])) and (J.f_float(v_t_1, 0) <= J.f_float(V['invio_tasto_di_prima'], 0)))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')))
    return ''.join(_o)


def m0445(c, V):
    # {{ ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'][indice] }}
    _o = []
    _o.append(J.testo(J.elemento(['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling'], V['indice'])))
    return ''.join(_o)


def m0446(c, V):
    # {%- set fase = states('input_number.vmc_master_fase_riallineamento_al_riavvio') | float...
    v_fase = v_te = v_te_senza_offset = v_ns = v_comune = J.MANCANTE
    _o = []
    v_fase = J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0)
    v_te = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0)
    v_te_senza_offset = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0)
    v_ns = J.namespace(black_out=c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'on'), congelamento=False)
    for v_k_1 in ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']:
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'black_out', True)
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'congelamento', True)
    v_comune = ((not J.attributo(J.leggi(v_ns, 'ns'), 'black_out')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))
    if ((((J.leggi(v_te, 'te') <= (-18)) or (J.leggi(v_te_senza_offset, 'te_senza_offset') <= (-18))) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 2))):
        _o.append(J.testo('congelamento'))
    elif (((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (J.leggi(v_te, 'te') > (-18))) and (J.leggi(v_te_senza_offset, 'te_senza_offset') > (-18))) and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4)))) and (not J.attributo(J.leggi(v_ns, 'ns'), 'congelamento'))) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 2))):
        _o.append(J.testo('delta'))
    elif (((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 4))):
        _o.append(J.testo('pdr'))
    return ''.join(_o)


def m0447(c, V):
    # {{ {'congelamento': 'input_boolean.vmc_master_spia_velocita_' ~ chiave ~ '_congelamento...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'congelamento': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_congelamento'), 'delta': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_delta_temp_verifica_soglia_valore'), 'pdr': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_un_solo_avvio')}, 'get'), V['allerta_ora'], '')))
    return ''.join(_o)


def m0448(c, V):
    # {{ nuovi | length > 0 and allerta_ora != '' and not is_state(memoria_ora, 'on') }}
    _o = []
    _o.append(J.testo((((J.f_length(V['nuovi']) > 0) and (V['allerta_ora'] != '')) and (not c.is_state(V['memoria_ora'], 'on')))))
    return ''.join(_o)


def m0449(c, V):
    # {%- set ns = namespace(spento=false) -%} {%- for e, s in [['input_boolean.vmc_master_op...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(spento=False)
    for (v_e_1, v_s_1, ) in [[c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'))]]:
        if (((v_e_1 in V['interruttori_alla_scelta']) and (not J.t_none(v_s_1))) and (J.f_round((J.as_timestamp(J.attributo(v_s_1, 'last_changed'), 0) - V['ts_scelta']), 1) > 0.1)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spento', True)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'spento')))
    return ''.join(_o)


def m0450(c, V):
    # {{ is_state('input_boolean.vmc_master_spia_co2_o_voc', 'off') and (allerta_ora == '' an...
    _o = []
    _o.append(J.testo((c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off') and (((((V['allerta_ora'] == '') and (c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')) and c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_delta_temp_verifica_soglia_valore'), 'on')) or ((((V['allerta_scelta'] == 'pdr') and (V['allerta_ora'] == '')) and (c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) != "Se ne sconsiglia l'impiego")) and c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_un_solo_avvio'), 'on'))))))
    return ''.join(_o)


def m0451(c, V):
    # {{ segna_subito or (as_timestamp(now()) - ultimo >= 8 and (nuovi | length == 0 or (alle...
    _o = []
    _o.append(J.testo((V['segna_subito'] or (((J.as_timestamp(c.now()) - V['ultimo']) >= 8) and ((J.f_length(V['nuovi']) == 0) or (((V['allerta_ora'] == '') and (V['allerta_scelta'] != '')) and (not V['fine_con_la_scelta'])))))))
    return ''.join(_o)


def m0452(c, V):
    # {{ states('sensor.vmc_master_status_ventola') in ['unavailable', 'unknown', ''] or stat...
    _o = []
    _o.append(J.testo(((c.states(c.N('sensor.vmc_master_status_ventola')) in ['unavailable', 'unknown', '']) or (c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')) == c.states(c.N('sensor.vmc_master_status_ventola'))))))
    return ''.join(_o)


def m0453(c, V):
    # {%- set letta = (states('sensor.vmc_master_status_ventola').split(',') + ['', ''])[1] -...
    v_letta = J.MANCANTE
    _o = []
    v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
    _o.append(J.testo((((((V['segna_subito'] or ((J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']) and (J.f_int(J.leggi(v_letta, 'letta')) in V['attesi']))) and c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line')) and c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'off')) and (c.states(c.N('input_text.vmc_master_ultima_scelta_utente')) == J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'))) and (not V['interruttore_spento_dopo_la_scelta']))))
    return ''.join(_o)


def m0454(c, V):
    # {%- set letta = (states('sensor.vmc_master_status_ventola').split(',') + ['', ''])[1] -...
    v_inizio_delta = V.get('inizio_delta', J.MANCANTE)
    v_letta = v_fase = v_te = v_te_senza_offset = v_ns = v_comune = J.MANCANTE
    _o = []
    v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
    v_fase = J.f_float(c.states(c.N('input_number.vmc_master_fase_riallineamento_al_riavvio')), 0)
    v_te = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0)
    v_te_senza_offset = J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0)
    v_ns = J.namespace(black_out=c.is_state(c.N('input_boolean.vmc_master_spia_calendario_black_out'), 'on'), congelamento=False)
    for v_k_1 in ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']:
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'black_out', True)
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'congelamento', True)
    v_comune = ((not J.attributo(J.leggi(v_ns, 'ns'), 'black_out')) and (c.states(c.N('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia')) != 'Non disponibile'))
    if V['segna_subito']:
        _o.append(J.testo(V['allerta_ora']))
    elif ((((J.leggi(v_te, 'te') <= (-18)) or (J.leggi(v_te_senza_offset, 'te_senza_offset') <= (-18))) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 2))):
        _o.append(J.testo('congelamento'))
    elif (((((((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (J.leggi(v_te, 'te') > (-18))) and (J.leggi(v_te_senza_offset, 'te_senza_offset') > (-18))) and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4)))) and (not J.attributo(J.leggi(v_ns, 'ns'), 'congelamento'))) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 2))):
        v_inizio_delta = c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'))
        _o.append(J.testo(('delta' if (((J.leggi(v_letta, 'letta') == '00001') or ((J.leggi(v_letta, 'letta') == '00000') and (V['allerta_scelta'] == 'pdr'))) or ((((V['indice'] == 1) and (not J.t_none(J.leggi(v_inizio_delta, 'inizio_delta')))) and (J.attributo(J.leggi(v_inizio_delta, 'inizio_delta'), 'state') == 'on')) and (J.f_round((J.f_round(J.as_timestamp(J.attributo(J.leggi(v_inizio_delta, 'inizio_delta'), 'last_changed'), 0), 1) - V['ts_scelta']), 1) > 0))) else '')))
    elif (((((((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'off')) and J.leggi(v_comune, 'comune')) and ((J.leggi(v_fase, 'fase') == 0) or (J.leggi(v_fase, 'fase') >= 4))):
        _o.append(J.testo(('pdr' if (J.leggi(v_letta, 'letta') == '00000') else '')))
    return ''.join(_o)


def m0455(c, V):
    # {{ {'congelamento': 'input_boolean.vmc_master_spia_velocita_' ~ chiave ~ '_congelamento...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'congelamento': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_congelamento'), 'delta': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_delta_temp_verifica_soglia_valore'), 'pdr': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_un_solo_avvio')}, 'get'), V['allerta'], '')))
    return ''.join(_o)


def m0456(c, V):
    # {%- set inizio_delta = states.input_boolean.vmc_master_delta_temp_verifica_soglia_valor...
    v_inizio_delta = J.MANCANTE
    _o = []
    v_inizio_delta = c.oggetto(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'))
    _o.append(J.testo(((((((V['allerta'] == 'delta') and (V['indice'] == 1)) and (not c.is_state(V['memoria'], 'on'))) and (not J.t_none(J.leggi(v_inizio_delta, 'inizio_delta')))) and (J.attributo(J.leggi(v_inizio_delta, 'inizio_delta'), 'state') == 'on')) and (J.f_round((J.f_round(J.as_timestamp(J.attributo(J.leggi(v_inizio_delta, 'inizio_delta'), 'last_changed'), 0), 1) - V['ts_scelta']), 1) > 0))))
    return ''.join(_o)


def m0457(c, V):
    # {{ trigger.to_state.state ~ '|' ~ allerta }}
    _o = []
    _o.append(J.testo(J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|', V['allerta'])))
    return ''.join(_o)


def m0458(c, V):
    # {%- set congelamento = states('sensor.vmc_master_temp_esterna_status') | float(0) <= -1...
    v_in_corso = V.get('in_corso', J.MANCANTE)
    v_congelamento = v_delta = J.MANCANTE
    _o = []
    v_congelamento = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    v_delta = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    if (V['allerta'] == 'congelamento'):
        v_in_corso = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    elif (V['allerta'] == 'delta'):
        v_in_corso = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    else:
        v_in_corso = (((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off'))
    _o.append(J.testo(((((c.is_state(V['memoria'], 'on') or (not J.leggi(v_in_corso, 'in_corso'))) or ((V['allerta'] != 'congelamento') and J.leggi(v_congelamento, 'congelamento'))) or ((V['allerta'] == 'pdr') and J.leggi(v_delta, 'delta'))) or (J.attributo(V['repeat'], 'index') >= 60))))
    return ''.join(_o)


def m0459(c, V):
    # {%- set congelamento = states('sensor.vmc_master_temp_esterna_status') | float(0) <= -1...
    v_congelamento = v_delta = J.MANCANTE
    _o = []
    v_congelamento = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    v_delta = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    _o.append(J.testo(('congelamento' if ((V['allerta'] != 'congelamento') and J.leggi(v_congelamento, 'congelamento')) else ('delta' if ((V['allerta'] == 'pdr') and J.leggi(v_delta, 'delta')) else ''))))
    return ''.join(_o)


def m0460(c, V):
    # {{ {'congelamento': 'input_boolean.vmc_master_spia_velocita_' ~ chiave ~ '_congelamento...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo({'congelamento': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_congelamento'), 'delta': J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), V['chiave'], '_delta_temp_verifica_soglia_valore')}, 'get'), V['superiore'], '')))
    return ''.join(_o)


def m0461(c, V):
    # {{ trigger.to_state.state ~ '|' ~ superiore }}
    _o = []
    _o.append(J.testo(J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|', V['superiore'])))
    return ''.join(_o)


def m0462(c, V):
    # {%- if superiore == 'congelamento' -%} {%- set in_corso = states('sensor.vmc_master_tem...
    v_in_corso = V.get('in_corso', J.MANCANTE)
    _o = []
    if (V['superiore'] == 'congelamento'):
        v_in_corso = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    else:
        v_in_corso = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    _o.append(J.testo(((c.is_state(V['memoria_superiore'], 'on') or (not J.leggi(v_in_corso, 'in_corso'))) or (J.attributo(V['repeat'], 'index') >= 60))))
    return ''.join(_o)


def m0463(c, V):
    # {{ superiore != '' and not is_state(memoria_superiore, 'on') and states('input_text.vmc...
    _o = []
    _o.append(J.testo((((V['superiore'] != '') and (not c.is_state(V['memoria_superiore'], 'on'))) and (c.states(c.N('input_text.vmc_master_ultima_scelta_utente')) == J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|', V['allerta'])))))
    return ''.join(_o)


def m0464(c, V):
    # {{ trigger.to_state.state ~ '|memorizzata' }}
    _o = []
    _o.append(J.testo(J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|memorizzata')))
    return ''.join(_o)


def m0465(c, V):
    # {{ indice == 0 and (is_state('input_boolean.vmc_master_spia_velocita_freecooling_un_sol...
    _o = []
    _o.append(J.testo(((V['indice'] == 0) and (c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')))))
    return ''.join(_o)


def m0466(c, V):
    # {{ memoria }}
    _o = []
    _o.append(J.testo(V['memoria']))
    return ''.join(_o)


def m0467(c, V):
    # {{ ['input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore', 'inpu...
    _o = []
    _o.append(J.testo(J.f_join(J.f_reject([c.N('input_boolean.vmc_master_spia_velocita_0_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_1_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_2_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_3_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_4_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_notturna_delta_temp_verifica_soglia_valore'), c.N('input_boolean.vmc_master_spia_velocita_freecooling_delta_temp_verifica_soglia_valore')], c.test('eq'), V['memoria']), ',')))
    return ''.join(_o)


def m0468(c, V):
    # {{ allerta == 'delta' and not is_state(memoria, 'on') and states('sensor.vmc_master_del...
    _o = []
    _o.append(J.testo(((((((V['allerta'] == 'delta') and (not c.is_state(V['memoria'], 'on'))) and (c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) != 'Si')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off')) and (not ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))))))
    return ''.join(_o)


def m0469(c, V):
    # {{ states('input_text.vmc_master_ultima_scelta_utente') in [trigger.to_state.state ~ '|...
    _o = []
    _o.append(J.testo((c.states(c.N('input_text.vmc_master_ultima_scelta_utente')) in [J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|', V['allerta']), J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|', V['superiore'])])))
    return ''.join(_o)


def m0470(c, V):
    # {%- set cong = states.input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia...
    v_cong = J.MANCANTE
    _o = []
    v_cong = c.oggetto(c.N('input_boolean.vmc_master_congelamento_verifica_soglia_valore_spia'))
    _o.append(J.testo((((V['allerta'] != '') and (not c.is_state(V['memoria'], 'on'))) and (not (((((V['allerta'] == 'congelamento') and (V['indice'] == 0)) and (not J.t_none(J.leggi(v_cong, 'cong')))) and (J.attributo(J.leggi(v_cong, 'cong'), 'state') == 'on')) and (V['ts_scelta'] >= J.f_round(J.as_timestamp(J.attributo(J.leggi(v_cong, 'cong'), 'last_changed'), 0), 1)))))))
    return ''.join(_o)


def m0471(c, V):
    # {%- set ns = namespace(spento=false) -%} {%- for e, s in [['input_boolean.vmc_master_op...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(spento=False)
    for (v_e_1, v_s_1, ) in [[c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), c.oggetto(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'))]]:
        if ((((v_e_1 in V['interruttori_alla_scelta']) or (((v_e_1 == c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr')) and (V['allerta'] == 'pdr')) and V['pdr_acceso_alla_scelta'])) and (not J.t_none(v_s_1))) and (J.f_round((J.as_timestamp(J.attributo(v_s_1, 'last_changed'), 0) - V['ts_scelta']), 1) > 0.1)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'spento', True)
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'spento')))
    return ''.join(_o)


def m0472(c, V):
    # {%- set congelamento = states('sensor.vmc_master_temp_esterna_status') | float(0) <= -1...
    v_in_corso = V.get('in_corso', J.MANCANTE)
    v_congelamento = v_delta = J.MANCANTE
    _o = []
    v_congelamento = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    v_delta = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    if (V['allerta'] == 'congelamento'):
        v_in_corso = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    elif (V['allerta'] == 'delta'):
        v_in_corso = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    else:
        v_in_corso = (((c.states(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto')) == "Se ne sconsiglia l'impiego") and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on')) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off'))
    _o.append(J.testo((((((V['allerta'] == '') or ((((not c.is_state(V['memoria'], 'on')) and (not J.leggi(v_in_corso, 'in_corso'))) and ((V['allerta'] == 'congelamento') or (not J.leggi(v_congelamento, 'congelamento')))) and ((V['allerta'] != 'pdr') or (not J.leggi(v_delta, 'delta'))))) and (not V['interruttore_spento_dopo_la_scelta'])) and (c.states(c.N('input_text.vmc_master_ultima_scelta_utente')) != J.concat(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), '|calendario'))) and (not ((V['allerta'] == '') and V['velocita_1_durante_il_delta'])))))
    return ''.join(_o)


def m0473(c, V):
    # {{ [] }}
    _o = []
    _o.append(J.testo([]))
    return ''.join(_o)


def m0474(c, V):
    # {{ as_timestamp(now()) }}
    _o = []
    _o.append(J.testo(J.as_timestamp(c.now())))
    return ''.join(_o)


def m0475(c, V):
    # {{ servizi[indice] }}
    _o = []
    _o.append(J.testo(J.elemento(V['servizi'], V['indice'])))
    return ''.join(_o)


def m0476(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(l=V['contemporanei'])
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if ((((J.f_length(J.leggi(v_c, 'c')) >= 8) and (J.f_length(V['comandi_alla_decisione']) >= 8)) and (V['allerta_scelta'] != '')) and (J.attributo(V['repeat'], 'index') == 1)) else []), J.Indefinito):
        if ((((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in J.attributo(J.leggi(v_ns, 'ns'), 'l'))) and (J.f_float(v_t_1, 0) > J.f_float(J.elemento(V['comandi_alla_decisione'], J.attributo(v_loop_1, 'index0')), 0))) and (J.f_round((J.f_float(v_t_1, 0) - V['inizio']), 1) <= 1)):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0477(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(ultimo=0)
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if (J.attributo(v_loop_1, 'index0') in V['contemporanei']):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ultimo', J.f_max([J.attributo(J.leggi(v_ns, 'ns'), 'ultimo'), J.f_float(v_t_1, 0)]))
    _o.append(J.testo((((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ultimo')) >= 8) or (J.attributo(V['repeat'], 'index') >= 30))))
    return ''.join(_o)


def m0478(c, V):
    # {{ repeat.index == 1 and contemporanei | length > 0 }}
    _o = []
    _o.append(J.testo(((J.attributo(V['repeat'], 'index') == 1) and (J.f_length(V['contemporanei']) > 0))))
    return ''.join(_o)


def m0479(c, V):
    # {{ (as_timestamp(now()) - 1.05) if repeat.index == 1 and contemporanei | length > 0 els...
    _o = []
    _o.append(J.testo(((J.as_timestamp(c.now()) - 1.05) if ((J.attributo(V['repeat'], 'index') == 1) and (J.f_length(V['contemporanei']) > 0)) else V['ora_invio_comando'])))
    return ''.join(_o)


def m0480(c, V):
    # {{ esito_invio_comando.returncode | default(0) == 0 }}
    _o = []
    _o.append(J.testo((J.f_default(J.attributo(V['esito_invio_comando'], 'returncode'), 0) == 0)))
    return ''.join(_o)


def m0481(c, V):
    # {{ [0, 4.05 - (as_timestamp(now()) - ora_invio_comando)] | max | round(2) }}
    _o = []
    _o.append(J.testo(J.f_round(J.f_max([0, (4.05 - (J.as_timestamp(c.now()) - V['ora_invio_comando']))]), 2)))
    return ''.join(_o)


def m0482(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_ns = v_congelamento = v_delta = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(nuovo=False)
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        if (((J.attributo(v_loop_1, 'index0') != V['indice']) and (J.attributo(v_loop_1, 'index0') not in V['contemporanei'])) and (J.f_float(v_t_1, 0) > V['inizio'])):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'nuovo', True)
    v_congelamento = ((J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status')), 0) <= (-18)) or (J.f_float(c.states(c.N('sensor.vmc_master_temp_esterna_status_senza_offset')), 0) <= (-18)))
    v_delta = ((c.states(c.N('sensor.vmc_master_delta_temp_verifica_soglia')) == 'Si') and (c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on') or (J.chiama(J.attributo((c.now() - J.attributo(c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia')), 'last_changed')), 'total_seconds')) >= J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_avvio')), 4))))
    _o.append(J.testo((((((((J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1) == V['codice']) or c.is_state(c.N('binary_sensor.vmc_master_black_out_rilevato'), 'on')) or (not c.is_state(c.N('sensor.vmc_master_status_ip_interfaccia'), 'ON-Line'))) or J.attributo(J.leggi(v_ns, 'ns'), 'nuovo')) or J.leggi(v_congelamento, 'congelamento')) or J.leggi(v_delta, 'delta')) or (J.attributo(V['repeat'], 'index') >= 5))))
    return ''.join(_o)


def m0483(c, V):
    # {{ trigger.to_state is not none and trigger.to_state.state.split('|') | length == 3 and...
    _o = []
    _o.append(J.testo((((not J.t_none(J.attributo(V['trigger'], 'to_state'))) and (J.f_length(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|')) == 3)) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007']))))
    return ''.join(_o)


def m0484(c, V):
    # {{ ['shell_command.vmc_master_velocita_0', 'shell_command.vmc_master_velocita_1', 'shel...
    _o = []
    _o.append(J.testo([c.N('shell_command.vmc_master_velocita_0'), c.N('shell_command.vmc_master_velocita_1'), c.N('shell_command.vmc_master_velocita_2'), c.N('shell_command.vmc_master_velocita_3'), c.N('shell_command.vmc_master_velocita_4'), c.N('shell_command.vmc_master_iperventilazione'), c.N('shell_command.vmc_master_notturna'), c.N('shell_command.vmc_master_freecooling')]))
    return ''.join(_o)


def m0485(c, V):
    # {{ trigger.to_state.state.split('|')[0] }}
    _o = []
    _o.append(J.testo(J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 0)))
    return ''.join(_o)


def m0486(c, V):
    # {{ codice | int }}
    _o = []
    _o.append(J.testo(J.f_int(V['codice'])))
    return ''.join(_o)


def m0487(c, V):
    # {{ trigger.to_state.state.split('|')[1] | float(0) }}
    _o = []
    _o.append(J.testo(J.f_float(J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 1), 0)))
    return ''.join(_o)


def m0488(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_r = v_tasto = v_nv = v_finestra = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_tasto = (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda')
    v_nv = J.namespace(l=[])
    for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
        J.imposta_ns(J.leggi(v_nv, 'nv'), 'l', (J.attributo(J.leggi(v_nv, 'nv'), 'l') + [J.elemento(J.chiama(J.attributo(v_e_1, 'split'), '@'), 0)]))
    v_finestra = (8 if J.leggi(v_tasto, 'tasto') else 13)
    v_ns = J.namespace(l=[])
    for v_t_1, v_loop_1 in J.LoopContext((J.elemento(J.leggi(v_c, 'c'), slice(None, 8, None)) if (J.f_length(J.leggi(v_c, 'c')) >= 8) else []), J.Indefinito):
        v_arrivato_1 = J.MANCANTE
        v_arrivato_1 = ((((J.leggi(v_tasto, 'tasto') and (J.f_length(J.leggi(v_r, 'r')) == 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index0')), 0) - J.f_float(v_t_1, 0)), 2) >= 0.05)) and (J.f_float(J.elemento(J.leggi(v_r, 'r'), J.attributo(v_loop_1, 'index0')), 0) <= V['ts_scelta'])) and (J.f_string(J.attributo(v_loop_1, 'index0')) not in J.attributo(J.leggi(v_nv, 'nv'), 'l')))
        if (((J.attributo(v_loop_1, 'index0') != V['indice']) and (0 <= J.f_round((V['ts_scelta'] - J.f_float(v_t_1, 0)), 1) <= J.leggi(v_finestra, 'finestra'))) and (not J.leggi(v_arrivato_1, 'arrivato'))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [J.attributo(v_loop_1, 'index0')]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0489(c, V):
    # {%- set p = (trigger.from_state.state if trigger.from_state is not none else '').split(...
    v_p = v_c = v_ns = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_ns = J.namespace(t=0)
    if (((J.elemento(J.leggi(v_p, 'p'), 2) in ['scheda', 'lettura']) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_length(J.leggi(v_c, 'c')) >= 8)):
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_f_1 = J.MANCANTE
            v_f_1 = (J.chiama(J.attributo(v_e_1, 'split'), '@') + ['0'])
            if (((J.elemento(J.leggi(v_f_1, 'f'), 0) == J.f_string(J.f_int(J.elemento(J.leggi(v_p, 'p'), 0)))) and (J.f_round((J.f_float(J.elemento(J.leggi(v_f_1, 'f'), 1), 0) - J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)), 2) >= 0.05)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_f_1, 'f'), 1), 0) - J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0)), 2) >= 0.05)):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(J.elemento(J.leggi(v_f_1, 'f'), 1), 0))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 't')))
    return ''.join(_o)


def m0490(c, V):
    # {%- set c = states('input_text.vmc_master_ultimi_comandi_automazione').split('|') -%} {...
    v_c = v_r = v_p = v_lat = v_presto = v_ns = J.MANCANTE
    _o = []
    v_c = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultimi_comandi_automazione')), 'split'), '|')
    v_c = (J.leggi(v_c, 'c') if (J.f_length(J.leggi(v_c, 'c')) >= 8) else ['0', '0', '0', '0', '0', '0', '0', '0'])
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
    v_presto = ((J.f_float(J.leggi(v_lat, 'lat'), (-1)) - 1) if ((J.f_float(J.leggi(v_lat, 'lat'), (-1)) >= 0) and (not J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't'))) else 0)
    v_ns = J.namespace(v=(-1), t=0)
    if ((J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'lettura') and (J.f_length(J.leggi(v_r, 'r')) == 8)):
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if ((((((((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) in ['0', '1', '2', '3', '4', '5', '6', '7'])) and (J.concat('0000', J.elemento(J.leggi(v_x_1, 'x'), 0)) != V['codice'])) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_c, 'c'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))) >= 0.05)) and (0 <= J.f_round((V['ts_scelta'] - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)), 1) <= 8)) and (J.f_round((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0)), 2) < 0.05)) and ((J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)), 2) < 0.05) or (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0))), 0) - J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0)), 1) < J.f_round(J.leggi(v_presto, 'presto'), 1)))) and (J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) >= J.attributo(J.leggi(v_ns, 'ns'), 't'))):
                J.imposta_ns(J.leggi(v_ns, 'ns'), 'v', J.f_int(J.elemento(J.leggi(v_x_1, 'x'), 0)))
                J.imposta_ns(J.leggi(v_ns, 'ns'), 't', J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0))
    _o.append(J.testo([J.attributo(J.leggi(v_ns, 'ns'), 'v'), J.attributo(J.leggi(v_ns, 'ns'), 't')]))
    return ''.join(_o)


def m0491(c, V):
    # {%- set p = (trigger.from_state.state if trigger.from_state is not none else '').split(...
    v_p = v_r = v_t = v_lat = v_presto = J.MANCANTE
    _o = []
    v_p = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_r = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultime_letture_velocita')), 'split'), '|')
    v_t = (J.f_float(V['invio_tasto_ripetuto'], 0) if (J.f_float(V['invio_tasto_ripetuto'], 0) > 0) else J.f_float(J.elemento(J.leggi(v_p, 'p'), 1), 0))
    v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
    v_presto = ((J.f_float(J.leggi(v_lat, 'lat'), (-1)) - 1) if ((J.f_float(J.leggi(v_lat, 'lat'), (-1)) >= 0) and (not J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't'))) else 0)
    if ((((((((J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'lettura') and ((J.elemento(J.leggi(v_p, 'p'), 2) == 'scheda') or (J.f_float(V['invio_tasto_ripetuto'], 0) > 0))) and (J.elemento(J.leggi(v_p, 'p'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.elemento(J.leggi(v_p, 'p'), 0) != V['codice'])) and (J.leggi(v_t, 't') > 0)) and (0 <= J.f_round((V['ts_scelta'] - J.leggi(v_t, 't')), 1) <= 8)) and (J.f_length(J.leggi(v_r, 'r')) == 8)) and ((J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) - J.leggi(v_t, 't')), 2) < 0.05) or (J.f_round((J.f_float(J.elemento(J.leggi(v_r, 'r'), J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))), 0) - J.leggi(v_t, 't')), 1) < J.f_round(J.leggi(v_presto, 'presto'), 1)))):
        _o.append(J.testo(J.f_int(J.elemento(J.leggi(v_p, 'p'), 0))))
    else:
        _o.append(J.testo(J.f_int(J.elemento(V['tasto_vecchio_in_viaggio'], 0), (-1))))
    return ''.join(_o)


def m0492(c, V):
    # {{ codice == '00000' and is_state('input_boolean.vmc_master_spia_co2_o_voc', 'on') }}
    _o = []
    _o.append(J.testo(((V['codice'] == '00000') and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on'))))
    return ''.join(_o)


def m0493(c, V):
    # {%- set ns = namespace(allerta='') -%} {%- for k in ['0', '1', '2', '3', '4', 'ipervent...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(allerta='')
    for v_k_1 in ['0', '1', '2', '3', '4', 'iperventilazione', 'notturna', 'freecooling']:
        if c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_congelamento'), 'on'):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'allerta', 'congelamento')
        elif ((J.attributo(J.leggi(v_ns, 'ns'), 'allerta') in ['', 'pdr']) and c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_delta_temp_verifica_soglia_valore'), 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'allerta', 'delta')
        elif ((J.attributo(J.leggi(v_ns, 'ns'), 'allerta') == '') and c.is_state(J.concat(c.N('input_boolean.vmc_master_spia_velocita_'), v_k_1, '_un_solo_avvio'), 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'allerta', 'pdr')
    _o.append(J.testo(('' if ((J.attributo(J.leggi(v_ns, 'ns'), 'allerta') == 'pdr') and V['qp_zero_per_gli_inquinanti']) else J.attributo(J.leggi(v_ns, 'ns'), 'allerta'))))
    return ''.join(_o)


def m0494(c, V):
    # {%- set avvio = states('input_select.vmc_master_speed_umidita') -%} {%- set nomi = ['Ve...
    v_avvio = v_nomi = v_avvio_umidita = J.MANCANTE
    _o = []
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_avvio_umidita = ((((c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on') and (c.states(c.N('sensor.vmc_master_alert_monitoraggio_umidita')) != 'Allerta')) and (V['ts_scelta'] >= J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita')), 'last_changed'), 0))) and (J.elemento(J.leggi(v_nomi, 'nomi'), V['indice']) in (['Free Cooling', 'Velocità 1'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.leggi(v_avvio, 'avvio')]))) and ((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and (not (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'on') and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1))))) or ((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia')), 'last_changed'), 0) + 1)))))
    _o.append(J.testo(J.leggi(v_avvio_umidita, 'avvio_umidita')))
    return ''.join(_o)


def m0495(c, V):
    # {%- set avvio_umidita = avvio_umidita_alla_scelta -%} {{ (codice == '00001' and allerta...
    v_avvio_umidita = J.MANCANTE
    _o = []
    v_avvio_umidita = V['avvio_umidita_alla_scelta']
    _o.append(J.testo(((((((V['codice'] == '00001') and (V['allerta_scelta'] == 'delta')) and (not c.is_state(c.N('sensor.vmc_master_delta_temp_verifica_soglia'), 'Si'))) or (((V['codice'] == '00000') and (V['allerta_scelta'] == 'pdr')) and (not c.is_state(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'), "Se ne sconsiglia l'impiego")))) or J.leggi(v_avvio_umidita, 'avvio_umidita')) and (J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2) == 'scheda'))))
    return ''.join(_o)


def m0496(c, V):
    # {{ codice == '00001' and allerta_scelta == 'delta' and is_state('sensor.vmc_master_delt...
    _o = []
    _o.append(J.testo(((((V['codice'] == '00001') and (V['allerta_scelta'] == 'delta')) and c.is_state(c.N('sensor.vmc_master_delta_temp_verifica_soglia'), 'Si')) and c.is_state(c.N('input_boolean.vmc_master_delta_temp_verifica_soglia_valore_spia'), 'on'))))
    return ''.join(_o)


def m0497(c, V):
    # {%- set dt = states.sensor.vmc_master_delta_temp_verifica_soglia -%} {%- set pr = state...
    v_dt = v_pr = v_um = v_spia_umidita = v_avvio = v_nomi = v_ns = v_fonte = v_dopo = v_specifico = v_e = v_dopo_evento = v_prima = v_generico = J.MANCANTE
    _o = []
    v_dt = c.oggetto(c.N('sensor.vmc_master_delta_temp_verifica_soglia'))
    v_pr = c.oggetto(c.N('sensor.vmc_master_punto_di_rugiada_verifica_confronto'))
    v_um = c.oggetto(c.N('sensor.vmc_master_alert_monitoraggio_umidita'))
    v_spia_umidita = c.oggetto(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'))
    v_avvio = c.states(c.N('input_select.vmc_master_speed_umidita'))
    v_nomi = ['Velocità 0', 'Velocità 1', 'Velocità 2', 'Velocità 3', 'Velocità 4', 'Iperventilazione', 'Notturna', 'Free Cooling']
    v_ns = J.namespace(evento='', scadere=0, stesso_decimo=True)
    v_fonte = J.elemento(J.chiama(J.attributo(J.attributo(J.attributo(V['trigger'], 'to_state'), 'state'), 'split'), '|'), 2)
    if (J.leggi(v_fonte, 'fonte') in ['scheda', 'lettura']):
        if (((((J.leggi(v_fonte, 'fonte') == 'scheda') and (V['codice'] == '00001')) and (V['allerta_scelta'] == 'delta')) and (not J.t_none(J.leggi(v_dt, 'dt')))) and (J.attributo(J.leggi(v_dt, 'dt'), 'state') != 'Si')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'evento', 'delta')
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'scadere', (J.as_timestamp(J.attributo(J.leggi(v_dt, 'dt'), 'last_changed'), 0) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_delta_fine')), 4)))
        elif ((((((J.leggi(v_fonte, 'fonte') == 'scheda') and (V['codice'] == '00000')) and (V['allerta_scelta'] == 'pdr')) and (not J.t_none(J.leggi(v_pr, 'pr')))) and (J.attributo(J.leggi(v_pr, 'pr'), 'state') != "Se ne sconsiglia l'impiego")) and c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'off')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'evento', 'pdr')
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'scadere', (J.as_timestamp(J.attributo(J.leggi(v_pr, 'pr'), 'last_changed'), 0) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_pdr_ripristino')), 16)))
        elif ((((((not J.t_none(J.leggi(v_spia_umidita, 'spia_umidita'))) and (J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'state') == 'on')) and (not J.t_none(J.leggi(v_um, 'um')))) and (J.attributo(J.leggi(v_um, 'um'), 'state') != 'Allerta')) and (J.elemento(J.leggi(v_nomi, 'nomi'), V['indice']) in (['Free Cooling', 'Velocità 1'] if (J.leggi(v_avvio, 'avvio') == 'Free Cool./Heat.') else [J.leggi(v_avvio, 'avvio')]))) and ((c.is_state(c.N('input_boolean.vmc_master_spia_umidita_velocita_0'), 'on') and (not (c.is_state(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0'), 'on') and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'last_changed'), 0) + 1))))) or ((J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_velocita_0')), 'last_changed'), 0) > (J.as_timestamp(J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'last_changed'), 0) + 1)) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_umidita_mantenuta_velocita_0')), 'last_changed'), 0) < (J.as_timestamp(J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'last_changed'), 0) + 1))))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'evento', 'umidita_fine')
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'scadere', (J.as_timestamp(J.attributo(J.leggi(v_um, 'um'), 'last_changed'), 0) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_fine')), 28)))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'stesso_decimo', (J.leggi(v_fonte, 'fonte') == 'scheda'))
        elif ((((((((V['codice'] == '00000') and (V['allerta_scelta'] == '')) and (not J.t_none(J.leggi(v_spia_umidita, 'spia_umidita')))) and (not J.t_none(J.leggi(v_um, 'um')))) and (J.attributo(J.leggi(v_um, 'um'), 'state') == 'Allerta')) and ((J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'state') == 'off') or ((J.leggi(v_fonte, 'fonte') == 'lettura') and (J.as_timestamp(J.attributo(J.leggi(v_spia_umidita, 'spia_umidita'), 'last_changed'), 0) >= (V['ts_scelta'] - 0.05))))) and c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), 'on')) and (J.elemento((J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['']), 0) != '00000')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'evento', 'umidita_avvio')
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'scadere', (J.as_timestamp(J.attributo(J.leggi(v_um, 'um'), 'last_changed'), 0) + J.f_int(c.states(c.N('input_number.vmc_master_attesa_umidita_avvio')), 28)))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'stesso_decimo', False)
    v_dopo = J.f_round((V['ts_scelta'] - J.f_round(J.attributo(J.leggi(v_ns, 'ns'), 'scadere'), 1)), 1)
    v_specifico = (J.attributo(J.leggi(v_ns, 'ns'), 'evento') if (((J.attributo(J.leggi(v_ns, 'ns'), 'evento') != '') and ((J.leggi(v_dopo, 'dopo') > 0) or (J.attributo(J.leggi(v_ns, 'ns'), 'stesso_decimo') and (J.leggi(v_dopo, 'dopo') == 0)))) and (J.leggi(v_dopo, 'dopo') <= 13)) else '')
    v_e = J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_evento_allo_scadere')), 'split'), '|') + ['0', '0', '']), slice(None, 3, None))
    v_dopo_evento = J.f_round((V['ts_scelta'] - J.f_round(J.f_float(J.elemento(J.leggi(v_e, 'e'), 0), 0), 1)), 1)
    v_prima = (J.chiama(J.attributo((J.attributo(J.attributo(V['trigger'], 'from_state'), 'state') if (not J.t_none(J.attributo(V['trigger'], 'from_state'))) else ''), 'split'), '|') + ['', '0', ''])
    v_generico = (((((((((J.leggi(v_specifico, 'specifico') == '') and (J.leggi(v_fonte, 'fonte') == 'scheda')) and (J.f_float(J.elemento(J.leggi(v_e, 'e'), 0), 0) > 0)) and (J.f_float(J.elemento(J.leggi(v_e, 'e'), 1), 0) == 0)) and (not ((V['codice'] == '00000') and (J.elemento(J.leggi(v_e, 'e'), 2) == 'inquinanti_co2_voc_on')))) and (not ((((V['codice'] == '00000') and (J.elemento(J.leggi(v_e, 'e'), 2) == 'spia_umidita_on')) and (J.elemento(J.leggi(v_prima, 'prima'), 0) == '00000')) and (J.f_round((J.f_float(J.elemento(J.leggi(v_e, 'e'), 0), 0) - J.f_float(J.elemento(J.leggi(v_prima, 'prima'), 1), 0)), 1) > 0)))) and (not ((((V['codice'] == '00001') and (V['allerta_scelta'] == 'delta')) and (not J.t_none(J.leggi(v_dt, 'dt')))) and (J.attributo(J.leggi(v_dt, 'dt'), 'state') == 'Si')))) and ((J.leggi(v_dopo_evento, 'dopo_evento') > 0) or ((J.leggi(v_dopo_evento, 'dopo_evento') == 0) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_text.vmc_master_evento_allo_scadere')), 'last_changed'), 0) < J.as_timestamp(J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed'), 0))))) and (J.leggi(v_dopo_evento, 'dopo_evento') <= 13))
    _o.append(J.testo((J.leggi(v_specifico, 'specifico') if (J.leggi(v_specifico, 'specifico') != '') else ('evento' if J.leggi(v_generico, 'generico') else ''))))
    return ''.join(_o)


def m0498(c, V):
    # {%- set ns = namespace(l=[]) -%} {%- for e, comanda in [['input_boolean.vmc_master_opzi...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(l=[])
    for (v_e_1, v_comanda_1, ) in [[c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), (((((((c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0_un_solo_avvio'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione_un_solo_avvio'), 'on'))], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_umidita'), c.is_state(c.N('input_boolean.vmc_master_umidita_verifica_soglia_valore_spia'), 'on')], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_co2_e_voc'), c.is_state(c.N('input_boolean.vmc_master_spia_co2_o_voc'), 'on')], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'), c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freeheating'), 'on')], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'), c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling_un_solo_avvio_per_programmazione_freecooling'), 'on')], [c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_calendario'), (((((((((((((c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1'), 'on') or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_martedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_sabato_2'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_1'), 'on')) or c.is_state(c.N('input_boolean.vmc_master_spia_calendario_domenica_2'), 'on'))]]:
        if (v_comanda_1 and c.is_state(v_e_1, 'on')):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'l', (J.attributo(J.leggi(v_ns, 'ns'), 'l') + [v_e_1]))
    _o.append(J.testo(J.attributo(J.leggi(v_ns, 'ns'), 'l')))
    return ''.join(_o)


def m0499(c, V):
    # {{ is_state('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr', 'on') }}
    _o = []
    _o.append(J.testo(c.is_state(c.N('input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_pdr'), 'on')))
    return ''.join(_o)


def m0500(c, V):
    # {{ repeat.index <= 7 and (states('sensor.vmc_master_status_ip_interfaccia') == 'ON-Line...
    _o = []
    _o.append(J.testo(((J.attributo(V['repeat'], 'index') <= 7) and ((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') or (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', ''])))))
    return ''.join(_o)


def m0501(c, V):
    # {{ trigger.event.context.user_id is none and (states('sensor.vmc_master_status_ip_inter...
    _o = []
    _o.append(J.testo((J.t_none(J.attributo(J.attributo(J.attributo(V['trigger'], 'event'), 'context'), 'user_id')) and ((c.states(c.N('sensor.vmc_master_status_ip_interfaccia')) == 'ON-Line') or (c.states(c.N('sensor.vmc_master_status_ventola')) not in ['unavailable', 'unknown', ''])))))
    return ''.join(_o)


def m0502(c, V):
    # {{ states('input_boolean.vmc_master_spia_calendario_lunedi_1') == 'on' or states('input...
    _o = []
    _o.append(J.testo(((((((((((((((c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_1')) == 'on') or (c.states(c.N('input_boolean.vmc_master_spia_calendario_lunedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_martedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_mercoledi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_giovedi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_venerdi_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_sabato_2')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_1')) == 'on')) or (c.states(c.N('input_boolean.vmc_master_spia_calendario_domenica_2')) == 'on'))))
    return ''.join(_o)


def m0503(c, V):
    # {{ {0: 'input_boolean.vmc_master_spia_velocita_0', 2: 'input_boolean.vmc_master_spia_ve...
    _o = []
    _o.append(J.testo(J.elemento({0: c.N('input_boolean.vmc_master_spia_velocita_0'), 2: c.N('input_boolean.vmc_master_spia_velocita_2'), 3: c.N('input_boolean.vmc_master_spia_velocita_3'), 4: c.N('input_boolean.vmc_master_spia_velocita_4'), 5: c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 6: c.N('input_boolean.vmc_master_spia_velocita_notturna'), 7: c.N('input_boolean.vmc_master_spia_velocita_freecooling')}, V['codice_prima'])))
    return ''.join(_o)


def m0504(c, V):
    # {{ codice_prima in [0, 2, 3, 4, 5, 6, 7] }}
    _o = []
    _o.append(J.testo((V['codice_prima'] in [0, 2, 3, 4, 5, 6, 7])))
    return ''.join(_o)


def m0505(c, V):
    # {%- set m = states.sensor.vmc_master_status_ventola_memorizzata -%} {{ codice_letto == ...
    v_m = J.MANCANTE
    _o = []
    v_m = c.oggetto(c.N('sensor.vmc_master_status_ventola_memorizzata'))
    _o.append(J.testo(((((V['codice_letto'] == 1) and (J.f_length(V['prima']) == 2)) and (not J.t_none(J.leggi(v_m, 'm')))) and ((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(J.leggi(v_m, 'm'), 'last_changed'))) < J.f_int(c.states(c.N('input_number.vmc_master_attesa_blackout_ripristino')), 32)))))
    return ''.join(_o)


def m0506(c, V):
    # {%- set ns = namespace(comando=false) -%} {%- for t in comandi -%}{%- if loop.index0 ==...
    v_ns = J.MANCANTE
    _o = []
    v_ns = J.namespace(comando=False)
    for v_t_1, v_loop_1 in J.LoopContext(V['comandi'], J.Indefinito):
        if ((J.attributo(v_loop_1, 'index0') == 1) and (v_t_1 > V['prima_dalle'])):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'comando', True)
    _o.append(J.testo(((not J.attributo(J.leggi(v_ns, 'ns'), 'comando')) and (not (((J.elemento(V['scelta'], 2) == 'scheda') and (J.f_int(J.elemento(V['scelta'], 0), (-1)) != V['codice_prima'])) and (J.f_float(J.elemento(V['scelta'], 1), 0) > V['prima_dalle']))))))
    return ''.join(_o)


def m0507(c, V):
    # {{ states('binary_sensor.vmc_master_black_out_rilevato') != 'on' and states('input_bool...
    _o = []
    _o.append(J.testo(((((((((((c.states(c.N('binary_sensor.vmc_master_black_out_rilevato')) != 'on') and (c.states(c.N('input_boolean.vmc_master_spia_velocita_0')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_1')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_2')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_3')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_4')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_notturna')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_velocita_freecooling')) == 'off')) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_black_out')) == 'off'))))
    return ''.join(_o)


def m0508(c, V):
    # {{ states('input_text.vmc_master_comando_non_eseguito') in ['', 'unknown', 'unavailable...
    _o = []
    _o.append(J.testo(((c.states(c.N('input_text.vmc_master_comando_non_eseguito')) in ['', 'unknown', 'unavailable']) and (c.states(c.N('input_boolean.vmc_master_spia_calendario_comando_non_eseguito')) != 'on'))))
    return ''.join(_o)


def m0509(c, V):
    # {{ (states('sensor.vmc_master_status_ventola_memorizzata').split(',') + ['', ''])[1] | ...
    _o = []
    _o.append(J.testo(J.f_int(J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola_memorizzata')), 'split'), ',') + ['', '']), 1), (-1))))
    return ''.join(_o)


def m0510(c, V):
    # {{ ((state_attr('sensor.vmc_master_status_ventola_memorizzata', 'lettura_prima_dell_int...
    _o = []
    _o.append(J.testo(J.chiama(J.attributo(J.f_string((c.state_attr(c.N('sensor.vmc_master_status_ventola_memorizzata'), 'lettura_prima_dell_interruzione') or '')), 'split'), '|')))
    return ''.join(_o)


def m0511(c, V):
    # {{ prima[0] | int(-1) if prima | length == 2 and prima[0] in ['00000', '00001', '00002'...
    _o = []
    _o.append(J.testo((J.f_int(J.elemento(V['prima'], 0), (-1)) if ((J.f_length(V['prima']) == 2) and (J.elemento(V['prima'], 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) else (-1))))
    return ''.join(_o)


def m0512(c, V):
    # {{ prima[1] | float(0) if prima | length == 2 else 0 }}
    _o = []
    _o.append(J.testo((J.f_float(J.elemento(V['prima'], 1), 0) if (J.f_length(V['prima']) == 2) else 0)))
    return ''.join(_o)


def m0513(c, V):
    # {{ (states('input_text.vmc_master_ultima_scelta_utente').split('|') + ['', '0', ''])[:3...
    _o = []
    _o.append(J.testo(J.elemento((J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_ultima_scelta_utente')), 'split'), '|') + ['', '0', '']), slice(None, 3, None))))
    return ''.join(_o)


def m0514(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra',...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_interruttore_monitoraggio_sensori_extra'), c.N('input_boolean.vmc_master_opzioni_interruttore_sensori_vmc_interni'), c.N('input_boolean.vmc_master_opzioni_interruttore_offset_sensori')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0515(c, V):
    # {{ trigger.to_state is not none and is_state(trigger.entity_id, trigger.to_state.state) }}
    _o = []
    _o.append(J.testo(((not J.t_none(J.attributo(V['trigger'], 'to_state'))) and c.is_state(J.attributo(V['trigger'], 'entity_id'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'state')))))
    return ''.join(_o)


def m0516(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzione_finestra_prossime_letture', ]) | selectat...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzione_finestra_prossime_letture')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0517(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzioni_calendario_main', 'input_boolean.vmc_mast...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzioni_calendario_main'), c.N('input_boolean.vmc_master_opzioni_free_heating_o_free_cooling'), c.N('input_boolean.vmc_master_opzioni_calendario'), c.N('input_boolean.vmc_master_opzioni_punto_di_rugiada'), c.N('input_boolean.vmc_master_opzioni_scelta_sensori'), c.N('input_boolean.vmc_master_opzioni_elementi_chimici'), c.N('input_boolean.vmc_master_opzione_finestra_audio'), c.N('input_boolean.vmc_master_conferma_pulizia_cronologia')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0518(c, V):
    # {{ expand([ 'input_boolean.vmc_master_opzione_finestra_tempi_attesa', ]) | selectattr('...
    _o = []
    _o.append(J.testo(J.f_list(J.f_map(J.f_selectattr(J.f_selectattr(c.expand([c.N('input_boolean.vmc_master_opzione_finestra_tempi_attesa')]), 'state', c.test('eq'), 'on'), 'last_changed', c.test('le'), J.attributo(J.attributo(V['trigger'], 'to_state'), 'last_changed')), attribute='entity_id'))))
    return ''.join(_o)


def m0519(c, V):
    # {{ trigger.platform == 'homeassistant' or is_state('input_boolean.vmc_master_attese_ini...
    _o = []
    _o.append(J.testo(((J.attributo(V['trigger'], 'platform') == 'homeassistant') or c.is_state(c.N('input_boolean.vmc_master_attese_inizializzate'), 'off'))))
    return ''.join(_o)


def m0520(c, V):
    # {%- set qc5 = 'A' -%} {{ (as_timestamp(now()) | round(1)) if qc5 == 'A' else 0 }}
    v_qc5 = J.MANCANTE
    _o = []
    v_qc5 = 'A'
    _o.append(J.testo((J.f_round(J.as_timestamp(c.now()), 1) if (J.leggi(v_qc5, 'qc5') == 'A') else 0)))
    return ''.join(_o)


def m0521(c, V):
    # {%- set e = states('input_text.vmc_master_evento_allo_scadere').split('|') -%}{{ qc5_or...
    v_e = J.MANCANTE
    _o = []
    v_e = J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_evento_allo_scadere')), 'split'), '|')
    _o.extend((J.testo(J.f_float(V['qc5_ora_dello_scadere'], 0)), '|0|', J.testo(J.f_default(J.attributo(V['trigger'], 'id'), '')), J.testo((J.concat('|', J.elemento(J.leggi(v_e, 'e'), 0), '|', J.elemento(J.leggi(v_e, 'e'), 1)) if ((J.f_length(J.leggi(v_e, 'e')) >= 3) and (J.f_float(J.elemento(J.leggi(v_e, 'e'), 1), 0) > 0)) else (J.concat('|', J.elemento(J.leggi(v_e, 'e'), 3), '|', J.elemento(J.leggi(v_e, 'e'), 4)) if (J.f_length(J.leggi(v_e, 'e')) >= 5) else '')))))
    return ''.join(_o)


def m0522(c, V):
    # {%- set evento = (trigger.id | string) if trigger.id is defined else '' -%} {%- if qc5_...
    v_scelta = V.get('scelta', J.MANCANTE)
    v_c = V.get('c', J.MANCANTE)
    v_r = V.get('r', J.MANCANTE)
    v_ns = V.get('ns', J.MANCANTE)
    v_letta = V.get('letta', J.MANCANTE)
    v_zero_all_avvio = V.get('zero_all_avvio', J.MANCANTE)
    v_nv = V.get('nv', J.MANCANTE)
    v_eseguito_senza_cambio = V.get('eseguito_senza_cambio', J.MANCANTE)
    v_spente = V.get('spente', J.MANCANTE)
    v_nr = V.get('nr', J.MANCANTE)
    v_ripristino_confermato = V.get('ripristino_confermato', J.MANCANTE)
    v_lat = V.get('lat', J.MANCANTE)
    v_latenza_nota = V.get('latenza_nota', J.MANCANTE)
    v_tasto_gia_superato = V.get('tasto_gia_superato', J.MANCANTE)
    v_evento = J.MANCANTE
    _o = []
    v_evento = (J.f_string(J.attributo(V['trigger'], 'id')) if J.t_defined(J.attributo(V['trigger'], 'id')) else '')
    if ((J.f_float(V['qc5_ora_dello_scadere'], 0) > 0) and (J.leggi(v_evento, 'evento') in ['delta_temp_ON', 'PdR Avvio -> Imposta Velocità 0', 'inquinanti_co2_voc_on', 'spia_umidita_on'])):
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
        v_letta = J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)
        v_zero_all_avvio = (((((J.leggi(v_evento, 'evento') in ['inquinanti_co2_voc_on', 'spia_umidita_on']) and (J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda')) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000')) and (J.leggi(v_letta, 'letta') in ['00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.f_abs((J.as_timestamp(c.now()) - J.as_timestamp(J.attributo(c.oggetto(c.N('input_text.vmc_master_ultima_scelta_utente')), 'last_changed'), 0))) < 0.05))
        if ((((J.elemento(J.leggi(v_scelta, 'scelta'), 2) == 'scheda') and (not J.leggi(v_zero_all_avvio, 'zero_all_avvio'))) and (J.elemento(J.leggi(v_scelta, 'scelta'), 0) in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and ((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) > J.attributo(J.leggi(v_ns, 'ns'), 'ts')) or ((J.elemento(J.leggi(v_scelta, 'scelta'), 0) == '00000') and (J.f_round((J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) == 0)))):
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'i', J.f_int(J.elemento(J.leggi(v_scelta, 'scelta'), 0)))
            J.imposta_ns(J.leggi(v_ns, 'ns'), 'ts', J.f_float(J.elemento(J.leggi(v_scelta, 'scelta'), 1), 0))
        v_nv = J.namespace(in_viaggio=False, non_in_dubbio=False)
        for v_e_1 in J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), slice(1, None, None)):
            v_x_1 = J.MANCANTE
            v_x_1 = J.chiama(J.attributo(v_e_1, 'split'), '@')
            if (((J.f_length(J.leggi(v_x_1, 'x')) in [2, 3]) and (J.elemento(J.leggi(v_x_1, 'x'), 0) == J.f_string(J.attributo(J.leggi(v_ns, 'ns'), 'i')))) and (J.f_abs((J.f_float(J.elemento(J.leggi(v_x_1, 'x'), 1), 0) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) < 0.05)):
                J.imposta_ns(J.leggi(v_nv, 'nv'), 'in_viaggio', True)
                J.imposta_ns(J.leggi(v_nv, 'nv'), 'non_in_dubbio', (J.attributo(J.leggi(v_nv, 'nv'), 'non_in_dubbio') or (J.f_length(J.leggi(v_x_1, 'x')) == 2)))
        v_eseguito_senza_cambio = (((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (not J.attributo(J.leggi(v_nv, 'nv'), 'in_viaggio'))) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.as_timestamp(J.attributo(c.oggetto(c.N('input_text.vmc_master_comandi_in_viaggio')), 'last_changed'), 0) > (J.attributo(J.leggi(v_ns, 'ns'), 'ts') + 0.05))) and (J.attributo(J.leggi(v_ns, 'ns'), 'ts') < J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_letta, 'letta'))) < J.f_float(V['qc5_ora_dello_scadere'], 0)))
        v_spente = J.f_max([J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_0')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_1')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_2')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_3')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_4')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_notturna')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_freecooling')), 'last_changed'), 0), J.as_timestamp(J.attributo(c.oggetto(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione')), 'last_changed'), 0)])
        v_nr = J.namespace(prima=0, altra=False)
        for v_t_1, v_loop_1 in J.LoopContext(J.leggi(v_r, 'r'), J.Indefinito):
            if ((v_t_1 < J.attributo(J.leggi(v_ns, 'ns'), 'ts')) and (v_t_1 > J.attributo(J.leggi(v_nr, 'nr'), 'prima'))):
                J.imposta_ns(J.leggi(v_nr, 'nr'), 'prima', v_t_1)
            if ((J.attributo(v_loop_1, 'index0') != J.attributo(J.leggi(v_ns, 'ns'), 'i')) and (J.attributo(J.leggi(v_ns, 'ns'), 'ts') < v_t_1 <= (J.leggi(v_spente, 'spente') + 0.05))):
                J.imposta_ns(J.leggi(v_nr, 'nr'), 'altra', True)
        v_ripristino_confermato = (((((((((((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_0'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_1'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_2'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_3'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_4'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_notturna'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_freecooling'), 'off')) and c.is_state(c.N('input_boolean.vmc_master_spia_velocita_iperventilazione'), 'off')) and ((-0.05) <= (J.leggi(v_spente, 'spente') - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) <= 4.15)) and (J.attributo(J.leggi(v_nr, 'nr'), 'prima') > 0)) and (J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) == J.attributo(J.leggi(v_nr, 'nr'), 'prima'))) and (not J.attributo(J.leggi(v_nr, 'nr'), 'altra'))) and ((J.leggi(v_spente, 'spente') + 0.05) < J.elemento(J.leggi(v_r, 'r'), J.f_int(J.leggi(v_letta, 'letta'))) < J.f_float(V['qc5_ora_dello_scadere'], 0)))
        v_lat = J.elemento(J.chiama(J.attributo(c.states(c.N('input_text.vmc_master_comandi_in_viaggio')), 'split'), '|'), 0)
        v_latenza_nota = ((-1) if J.chiama(J.attributo(J.leggi(v_lat, 'lat'), 'endswith'), 't') else J.f_float(J.leggi(v_lat, 'lat'), (-1)))
        v_tasto_gia_superato = (((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.f_abs((J.elemento(J.leggi(v_c, 'c'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))) >= 0.05)) and (J.leggi(v_latenza_nota, 'latenza_nota') >= 0)) and (J.leggi(v_letta, 'letta') in ['00000', '00001', '00002', '00003', '00004', '00005', '00006', '00007'])) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) != J.leggi(v_letta, 'letta'))) and (J.f_round((J.f_round(J.as_timestamp(c.now()), 1) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) >= J.f_round(J.f_max([(J.leggi(v_latenza_nota, 'latenza_nota') + 1), 8]), 1))) and (J.f_round((J.f_round(J.as_timestamp(J.attributo(c.oggetto(c.N('sensor.vmc_master_status_ventola')), 'last_reported'), 0), 1) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')), 1) >= J.f_round((J.leggi(v_latenza_nota, 'latenza_nota') + 1), 1)))
        _o.append(J.testo((J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) if (((((((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.concat('0000', J.attributo(J.leggi(v_ns, 'ns'), 'i')) != J.leggi(v_letta, 'letta'))) and ((J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) < J.attributo(J.leggi(v_ns, 'ns'), 'ts')) or (J.attributo(J.leggi(v_nv, 'nv'), 'non_in_dubbio') and ((J.elemento(J.leggi(v_r, 'r'), J.attributo(J.leggi(v_ns, 'ns'), 'i')) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) >= 0.05)))) and (not J.leggi(v_eseguito_senza_cambio, 'eseguito_senza_cambio'))) and (not J.leggi(v_ripristino_confermato, 'ripristino_confermato'))) and ((J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ts')) < 12)) and (not J.leggi(v_tasto_gia_superato, 'tasto_gia_superato'))) else J.leggi(v_letta, 'letta'))))
    return ''.join(_o)


def m0523(c, V):
    # {{ (states('sensor.vmc_master_status_ventola').split(',') + ['', ''])[1] }}
    _o = []
    _o.append(J.testo(J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1)))
    return ''.join(_o)


def m0524(c, V):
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
    _o.append(J.testo((J.f_min([J.f_max([J.f_round((12.05 - (J.as_timestamp(c.now()) - J.attributo(J.leggi(v_ns, 'ns'), 'ts'))), 2), 0]), 2]) if ((J.attributo(J.leggi(v_ns, 'ns'), 'i') >= 0) and (J.attributo(J.leggi(v_ns, 'ns'), 'ts') > 0)) else 2)))
    return ''.join(_o)


def m0525(c, V):
    # {{ qc5_secondi_al_giro }}
    _o = []
    _o.append(J.testo(V['qc5_secondi_al_giro']))
    return ''.join(_o)


def m0526(c, V):
    # {{ (states('sensor.vmc_master_status_ventola').split(',') + ['', ''])[1] not in [qc5_co...
    _o = []
    _o.append(J.testo((J.elemento((J.chiama(J.attributo(c.states(c.N('sensor.vmc_master_status_ventola')), 'split'), ',') + ['', '']), 1) not in [V['qc5_codice_al_giro'], ''])))
    return ''.join(_o)


def m0527(c, V):
    # {{ not wait.completed }}
    _o = []
    _o.append(J.testo((not J.attributo(V['wait'], 'completed'))))
    return ''.join(_o)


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
