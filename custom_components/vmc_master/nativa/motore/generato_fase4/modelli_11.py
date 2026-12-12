"""Modelli Jinja del package, tradotti in Python (parte 11 di 11).

Generato da tests/nativa/motore/traduci.py dal package della b42: non modificare a mano.
"""

# ruff: noqa
# fmt: off

from .. import jinja as J


def m1253(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_input1_freeheating = V.get('input1_freeheating', J.MANCANTE)
    v_input2_freeheating = V.get('input2_freeheating', J.MANCANTE)
    v_check = V.get('check', J.MANCANTE)
    v_mese_corrente = V.get('mese_corrente', J.MANCANTE)
    v_months_freeheating = V.get('months_freeheating', J.MANCANTE)
    v_interval_1_freeheating = V.get('interval_1_freeheating', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_input1_freeheating = c.states(c.N('sensor.vmc_master_mese_1_fascia_freeheating'))
        _o.append('\n  ')
        v_input2_freeheating = c.states(c.N('sensor.vmc_master_mese_2_fascia_freeheating'))
        _o.append('\n  ')
        v_check = c.states(c.N('sensor.vmc_master_status_check_freeheating_freecooling'))
        _o.append('\n  ')
        v_mese_corrente = J.elemento(['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre'], (J.attributo(c.now(), 'month') - 1))
        _o.append('\n  ')
        if (((J.leggi(v_input1_freeheating, 'input1_freeheating') in J.leggi(v_stati, 'stati')) or (J.leggi(v_input2_freeheating, 'input2_freeheating') in J.leggi(v_stati, 'stati'))) or (J.leggi(v_check, 'check') in J.leggi(v_stati, 'stati'))):
            _o.append('\n    Non disponibile\n  ')
        else:
            _o.append('      \n    ')
            if (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Gennaio'):
                _o.append('\n      ')
                v_months_freeheating = ['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Febbraio'):
                _o.append('\n      ')
                v_months_freeheating = ['Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Marzo'):
                _o.append('\n      ')
                v_months_freeheating = ['Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Aprile'):
                _o.append('\n      ')
                v_months_freeheating = ['Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Maggio'):
                _o.append('\n      ')
                v_months_freeheating = ['Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Giugno'):
                _o.append('\n      ')
                v_months_freeheating = ['Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Luglio'):
                _o.append('\n      ')
                v_months_freeheating = ['Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Agosto'):
                _o.append('\n      ')
                v_months_freeheating = ['Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Settembre'):
                _o.append('\n      ')
                v_months_freeheating = ['Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Ottobre'):
                _o.append('\n      ')
                v_months_freeheating = ['Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Novembre'):
                _o.append('\n      ')
                v_months_freeheating = ['Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freeheating, 'input1_freeheating') == 'Dicembre'):
                _o.append('\n      ')
                v_months_freeheating = ['Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre']
                _o.append('\n      ')
                v_interval_1_freeheating = J.elemento(J.leggi(v_months_freeheating, 'months_freeheating'), slice(J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input1_freeheating, 'input1_freeheating')), (J.chiama(J.attributo(J.leggi(v_months_freeheating, 'months_freeheating'), 'index'), J.leggi(v_input2_freeheating, 'input2_freeheating')) + 1), None))
                _o.append('\n    ')
            _o.append('\n    ')
            if (J.leggi(v_check, 'check') == 'OK'):
                _o.append('\n      ')
                if (J.leggi(v_mese_corrente, 'mese_corrente') in J.leggi(v_interval_1_freeheating, 'interval_1_freeheating')):
                    _o.append('\n        OK\n      ')
                else:
                    _o.append('\n        -\n      ')
                _o.append('\n    ')
            else:
                _o.append('\n      NOT OK\n    ')
            _o.append('\n  ')
        _o.append('      \n')
    return ''.join(_o)


def m1254(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_input1_freecooling = V.get('input1_freecooling', J.MANCANTE)
    v_input2_freecooling = V.get('input2_freecooling', J.MANCANTE)
    v_check = V.get('check', J.MANCANTE)
    v_mese_corrente = V.get('mese_corrente', J.MANCANTE)
    v_months_freecooling = V.get('months_freecooling', J.MANCANTE)
    v_interval_1_freecooling = V.get('interval_1_freecooling', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_input1_freecooling = c.states(c.N('sensor.vmc_master_mese_1_fascia_freecooling'))
        _o.append('\n  ')
        v_input2_freecooling = c.states(c.N('sensor.vmc_master_mese_2_fascia_freecooling'))
        _o.append('\n  ')
        v_check = c.states(c.N('sensor.vmc_master_status_check_freeheating_freecooling'))
        _o.append('\n  ')
        v_mese_corrente = J.elemento(['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre'], (J.attributo(c.now(), 'month') - 1))
        _o.append('\n  ')
        if (((J.leggi(v_input1_freecooling, 'input1_freecooling') in J.leggi(v_stati, 'stati')) or (J.leggi(v_input2_freecooling, 'input2_freecooling') in J.leggi(v_stati, 'stati'))) or (J.leggi(v_check, 'check') in J.leggi(v_stati, 'stati'))):
            _o.append('\n    Non disponibile\n  ')
        else:
            _o.append('      \n    ')
            if (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Gennaio'):
                _o.append('\n      ')
                v_months_freecooling = ['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Febbraio'):
                _o.append('\n      ')
                v_months_freecooling = ['Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Marzo'):
                _o.append('\n      ')
                v_months_freecooling = ['Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Aprile'):
                _o.append('\n      ')
                v_months_freecooling = ['Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Maggio'):
                _o.append('\n      ')
                v_months_freecooling = ['Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Giugno'):
                _o.append('\n      ')
                v_months_freecooling = ['Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Luglio'):
                _o.append('\n      ')
                v_months_freecooling = ['Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Agosto'):
                _o.append('\n      ')
                v_months_freecooling = ['Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Settembre'):
                _o.append('\n      ')
                v_months_freecooling = ['Settembre', 'Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Ottobre'):
                _o.append('\n      ')
                v_months_freecooling = ['Ottobre', 'Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Novembre'):
                _o.append('\n      ')
                v_months_freecooling = ['Novembre', 'Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            elif (J.leggi(v_input1_freecooling, 'input1_freecooling') == 'Dicembre'):
                _o.append('\n      ')
                v_months_freecooling = ['Dicembre', 'Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre']
                _o.append('\n      ')
                v_interval_1_freecooling = J.elemento(J.leggi(v_months_freecooling, 'months_freecooling'), slice(J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input1_freecooling, 'input1_freecooling')), (J.chiama(J.attributo(J.leggi(v_months_freecooling, 'months_freecooling'), 'index'), J.leggi(v_input2_freecooling, 'input2_freecooling')) + 1), None))
                _o.append('\n    ')
            _o.append('\n    ')
            if (J.leggi(v_check, 'check') == 'OK'):
                _o.append('\n      ')
                if (J.leggi(v_mese_corrente, 'mese_corrente') in J.leggi(v_interval_1_freecooling, 'interval_1_freecooling')):
                    _o.append('\n        OK\n      ')
                else:
                    _o.append('\n        -\n      ')
                _o.append('\n    ')
            else:
                _o.append('\n      NOT OK\n    ')
            _o.append('\n  ')
        _o.append('      \n')
    return ''.join(_o)


def m1255(c, V):
    # {% set stati = ["sconosciuto", "unknown", "", none, "unavailable", "Non disponibile"] %...
    v_input1 = V.get('input1', J.MANCANTE)
    v_input2 = V.get('input2', J.MANCANTE)
    v_interruttore_freecooling = V.get('interruttore_freecooling', J.MANCANTE)
    v_interruttore_freeheating = V.get('interruttore_freeheating', J.MANCANTE)
    v_stati = J.MANCANTE
    _o = []
    v_stati = ['sconosciuto', 'unknown', '', None, 'unavailable', 'Non disponibile']
    _o.append(' ')
    if (c.states(c.N('sensor.vmc_master_sensori_memorizzata')) in J.leggi(v_stati, 'stati')):
        _o.append('\n  Non disponibile\n')
    else:
        _o.append('\n  ')
        v_input1 = c.states(c.N('sensor.vmc_master_status_freeheating'))
        _o.append('\n  ')
        v_input2 = c.states(c.N('sensor.vmc_master_status_freecooling'))
        _o.append('\n  ')
        v_interruttore_freecooling = c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freecooling'))
        _o.append('\n  ')
        v_interruttore_freeheating = c.states(c.N('switch.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating'))
        _o.append('   \n  ')
        if ((J.leggi(v_input1, 'input1') in J.leggi(v_stati, 'stati')) or (J.leggi(v_input2, 'input2') in J.leggi(v_stati, 'stati'))):
            _o.append('\n    Non disponibile\n  ')
        else:
            _o.append('     \n    ')
            if ((J.leggi(v_input1, 'input1') == 'OK') and (J.leggi(v_interruttore_freeheating, 'interruttore_freeheating') == 'on')):
                _o.append('\n      Free Heating\n    ')
            elif ((J.leggi(v_input2, 'input2') == 'OK') and (J.leggi(v_interruttore_freecooling, 'interruttore_freecooling') == 'on')):
                _o.append('\n      Free Cooling\n    ')
            else:
                _o.append('\n      Disabilitata\n    ')
            _o.append('\n  ')
        _o.append('    \n')
    return ''.join(_o)


def m1256(c, V):
    # {{ states('input_select.vmc_master_speed_1_fascia_calendario') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_speed_1_fascia_calendario')), '')))
    return ''.join(_o)


def m1257(c, V):
    # {{ states('input_select.vmc_master_speed_2_fascia_calendario') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_speed_2_fascia_calendario')), '')))
    return ''.join(_o)


def m1258(c, V):
    # {{ states('input_select.vmc_master_mese_1_fascia_freeheating') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_mese_1_fascia_freeheating')), '')))
    return ''.join(_o)


def m1259(c, V):
    # {{ states('input_select.vmc_master_mese_2_fascia_freeheating') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_mese_2_fascia_freeheating')), '')))
    return ''.join(_o)


def m1260(c, V):
    # {{ states('input_select.vmc_master_mese_1_fascia_freecooling') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_mese_1_fascia_freecooling')), '')))
    return ''.join(_o)


def m1261(c, V):
    # {{ states('input_select.vmc_master_mese_2_fascia_freecooling') | default('') }}
    _o = []
    _o.append(J.testo(J.f_default(c.states(c.N('select.vmc_master_mese_2_fascia_freecooling')), '')))
    return ''.join(_o)
