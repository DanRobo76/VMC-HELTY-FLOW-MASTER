"""Prova da capo a fondo del Segnale Luminoso (10.3.1) su Home Assistant vero.

Avvia Home Assistant con la VMC nativa (variante ``nativa4``) e la VMC finta (``fakevmc``, con il
Black-Out vero: la VMC si spegne e riparte), aggiunge una lampadina a colori finta
(``light.sim_lampadina``, servizi ``light.turn_on``/``turn_off`` che si comportano come una
lampadina vera: colore, luminosità, spenta, «non risponde» quando non è raggiungibile) e prova
un caso per processo figlio (fork), come ``runner.py``. Ogni caso controlla il testo del sensore
«Segnale Luminoso in Corso», le chiamate alla lampadina e com'è la lampadina alla fine.

Uso (dalla cartella del simulatore, con il Python di Home Assistant):

    VMC_RADICE=<repository> python segnale_e2e.py <uscita.json> <cfg_base> [regex dei casi]

``cfg_base`` è una configurazione di ``build_config.py``; la copia per la variante si prepara in
``<uscita>.cfg`` (cancellarla se cambia il codice dell'integrazione). Il risultato: un riepilogo
a schermo (PASSA/NON PASSA per ogni controllo) e il dettaglio in ``<uscita.json>``.
"""

import asyncio
import json
import os
import re
import shutil
import sys
import traceback

import fakevmc
import runner
import scen
import simlib
import vclock
from simlib import st, svc, wait

VMC = fakevmc.VMC
LUCE = 'light.sim_lampadina'
INVIO = 'switch.vmc_master_segnale_luminoso'
SCELTA = 'select.vmc_master_selected_light_entity'
STATI = 'select.vmc_master_segnale_luminoso_stati'
LUMINOSITA = 'number.vmc_master_segnale_luminoso_luminosita'
INIZIO = 'time.vmc_master_segnale_luminoso_start_time'
FINE = 'time.vmc_master_segnale_luminoso_end_time'
IN_CORSO = 'sensor.vmc_master_segnale_luminoso_in_corso'
NOTIFICA = 'vmc_master_aggiorna_entita_lampadina_segnale_luminoso'
VERDE, BIANCO, ROSSO = (40, 255, 0), (255, 255, 255), (255, 0, 0)
# com'è la lampadina prima del segnale: accesa, arancio tenue, metà luminosità
DI_PRIMA = dict(color_mode='hs', hs_color=(30.0, 50.0), brightness=128)
BIANCO_CALDO = dict(color_mode='color_temp', color_temp_kelvin=2700, hs_color=(30.0, 60.0), brightness=255)

CHIAMATE = []        # (istante virtuale, servizio, dati)
LAMPADINA = {'raggiungibile': True}
CONTROLLI = []       # (nome, esito, dettaglio)


def _ora():
    return round(vclock._V[0], 2)


def _attributi(**altri):
    return {'supported_color_modes': ['hs', 'color_temp'], 'friendly_name': 'Lampadina finta', **altri}


def luce(stato, **attributi):
    """La lampadina cambiata da altri (la corrente che torna, l'app della lampadina)."""
    simlib.HASS.states.async_set(LUCE, stato, _attributi(**attributi))


async def _servizio_luce(chiamata):
    from homeassistant.exceptions import HomeAssistantError
    from homeassistant.util import color as color_util
    CHIAMATE.append((_ora(), chiamata.service, {k: v for k, v in chiamata.data.items() if k != 'entity_id'}))
    if not LAMPADINA['raggiungibile']:
        raise HomeAssistantError('la lampadina non risponde')
    attuale = simlib.HASS.states.get(LUCE)
    attributi = dict(attuale.attributes) if attuale is not None else _attributi()
    if chiamata.service == 'turn_off':
        for chiave in ('color_mode', 'hs_color', 'brightness', 'color_temp_kelvin', 'rgb_color', 'effect'):
            attributi.pop(chiave, None)
        stato = 'off'
    else:
        dati = chiamata.data
        if 'rgb_color' in dati:
            attributi.pop('color_temp_kelvin', None)
            attributi.update(color_mode='hs', rgb_color=list(dati['rgb_color']),
                             hs_color=color_util.color_RGB_to_hs(*dati['rgb_color']))
        if 'hs_color' in dati:
            attributi.update(color_mode='hs', hs_color=tuple(dati['hs_color']))
        if 'brightness_pct' in dati:
            attributi['brightness'] = round(dati['brightness_pct'] * 255 / 100)
        if 'brightness' in dati:
            attributi['brightness'] = dati['brightness']
        if 'color_temp_kelvin' in dati:
            attributi.update(color_mode='color_temp', color_temp_kelvin=dati['color_temp_kelvin'])
        stato = 'on'
    simlib.HASS.states.async_set(LUCE, stato, attributi, context=chiamata.context)


def controlla(nome, esito, dettaglio=''):
    CONTROLLI.append((nome, bool(esito), str(dettaglio)[:600]))


def com_e():
    s = simlib.HASS.states.get(LUCE)
    if s is None:
        return None
    return (s.state, s.attributes.get('hs_color'), s.attributes.get('brightness'), s.attributes.get('color_mode'))


def verde_al(percento):
    s = simlib.HASS.states.get(LUCE)
    hs = s.attributes.get('hs_color') or (None, None)
    return (s.state == 'on' and hs[0] is not None and abs(hs[0] - 110.6) < 1
            and s.attributes.get('brightness') == round(percento * 255 / 100))


def chiamate_dal(t):
    return [c for c in CHIAMATE if c[0] >= t]


def colori(chiamate):
    return [(tuple(c[2].get('rgb_color', ())), c[2].get('brightness_pct')) for c in chiamate if c[1] == 'turn_on']


async def utente(dominio, servizio, entita, **dati):
    from homeassistant.core import Context
    await simlib.HASS.services.async_call(dominio, servizio, {'entity_id': entita, **dati}, blocking=True,
                                          context=Context(user_id=simlib.UTENTE))
    await wait(1)


async def script(chiave):
    from homeassistant.core import Context
    await runner.VARIANTE.script(simlib.HASS, f'script.vmc_master_{chiave}', {}, Context(user_id=simlib.UTENTE))
    await wait(1)


async def segnale_acceso(stati='Tutti gli Stati'):
    """La lampadina accesa (arancio tenue), scelta; fascia tutto il giorno; Invio su ON."""
    luce('on', **DI_PRIMA)
    await wait(1)
    await utente('select', 'select_option', SCELTA, option=LUCE)
    await utente('time', 'set_value', INIZIO, time='00:00:00')
    await utente('time', 'set_value', FINE, time='00:00:00')
    await utente('select', 'select_option', STATI, option=stati)
    await utente('switch', 'turn_on', INVIO)
    await wait(3)


async def attendi_online(massimo=180):
    for _ in range(massimo):
        if st('sensor.vmc_master_status_ip_interfaccia') == 'ON-Line':
            return True
        await wait(1)
    return False


async def attendi_offline(massimo=120):
    for _ in range(massimo):
        if st('sensor.vmc_master_status_ip_interfaccia') != 'ON-Line':
            return True
        await wait(1)
    return False


# ----------------------------------------------------------------------------------- i casi
async def caso_base():
    await segnale_acceso()
    controlla('testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('lampadina verde al 60 %', verde_al(60), com_e())
    controlla('una sola chiamata, verde 60 %', colori(CHIAMATE) == [(VERDE, 60)], CHIAMATE)


async def caso_black_out_solo_vmc():
    """Black-Out della sola VMC (la lampadina resta alimentata)."""
    await segnale_acceso()
    VMC.power(False)
    t_off = _ora()
    await attendi_offline()
    await wait(30)
    controlla('Black-Out: testo «Bianco, lampeggio veloce»', st(IN_CORSO) == 'Bianco, lampeggio veloce', st(IN_CORSO))
    lampeggio = colori(chiamate_dal(t_off))
    controlla('Black-Out: bianco dal 6 % al 60 % (la Luminosità del Profilo)',
              set(lampeggio) == {(BIANCO, 60), (BIANCO, 6)}, sorted(set(lampeggio)))
    VMC.power(True)
    controlla('la VMC torna ON-Line', await attendi_online(), st('sensor.vmc_master_status_ip_interfaccia'))
    await wait(20)
    t = _ora()
    controlla('dopo il Black-Out: testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('dopo il Black-Out: lampadina verde al 60 %', verde_al(60), com_e())
    await wait(30)
    controlla('dopo il Black-Out: nessun lampeggio rimasto', chiamate_dal(t) == [], chiamate_dal(t))


async def caso_black_out_casa_lampadina_spenta():
    """Black-Out di tutta la casa: la lampadina resta senza corrente (non disponibile) e torna
    spenta dopo che la VMC è già di nuovo ON-Line."""
    await segnale_acceso()
    VMC.power(False)
    LAMPADINA['raggiungibile'] = False
    await wait(5)
    luce('unavailable')
    await wait(60)
    VMC.power(True)
    await attendi_online()
    await wait(30)
    controlla('VMC ON-Line, lampadina ancora senza corrente: «Lampadina non disponibile»',
              st(IN_CORSO) == 'Lampadina non disponibile', st(IN_CORSO))
    LAMPADINA['raggiungibile'] = True
    luce('off')
    await wait(15)
    controlla('lampadina tornata spenta: testo «Verde fisso» (non «In pausa»)', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('lampadina tornata spenta: verde al 60 %', verde_al(60), com_e())


async def caso_black_out_casa_lampadina_accesa():
    """Black-Out di tutta la casa, la lampadina resta «accesa» per Home Assistant ma non
    risponde; torna con il suo colore di partenza (bianco caldo, piena) dopo la VMC."""
    await segnale_acceso()
    VMC.power(False)
    LAMPADINA['raggiungibile'] = False
    await wait(60)
    VMC.power(True)
    await attendi_online()
    await wait(30)
    LAMPADINA['raggiungibile'] = True
    luce('on', **BIANCO_CALDO)
    await wait(15)
    controlla('lampadina riaccesa bianco caldo: torna verde al 60 %', verde_al(60), com_e())
    controlla('testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))


async def caso_lampadina_che_non_risponde():
    """Black-Out della sola VMC; al ritorno la lampadina non risponde per 25 s (Wi-Fi che si
    ricollega): il verde arriva al tentativo dopo."""
    await segnale_acceso()
    VMC.power(False)
    await attendi_offline()
    await wait(30)
    LAMPADINA['raggiungibile'] = False
    VMC.power(True)
    await attendi_online()
    await wait(5)
    t = _ora()
    await wait(20)
    LAMPADINA['raggiungibile'] = True
    await wait(12)
    controlla('lampadina di nuovo raggiungibile: verde al 60 % entro 10 s', verde_al(60), com_e())
    controlla('i tentativi sono verde 60 %', set(colori(chiamate_dal(t))) <= {(VERDE, 60)}, colori(chiamate_dal(t)))


async def caso_invio_spento():
    await segnale_acceso()
    await utente('switch', 'turn_off', INVIO)
    await wait(2)
    controlla('Invio su OFF: lampadina spenta (prima era accesa)', com_e()[0] == 'off', com_e())
    controlla('Invio su OFF: testo «Spento»', st(IN_CORSO) == 'Spento', st(IN_CORSO))
    # di nuovo, con la lampadina che non risponde per 15 s
    luce('on', **DI_PRIMA)
    await utente('switch', 'turn_on', INVIO)
    await wait(3)
    LAMPADINA['raggiungibile'] = False
    await utente('switch', 'turn_off', INVIO)
    await wait(15)
    LAMPADINA['raggiungibile'] = True
    await wait(11)
    controlla('Invio su OFF con la lampadina che non risponde: si spegne appena risponde', com_e()[0] == 'off', com_e())


async def caso_panic_button():
    await segnale_acceso()
    await script('bottone_panico')
    await wait(10)
    controlla('Panic Button: Invio su OFF', st(INVIO) == 'off', st(INVIO))
    controlla('Panic Button: lampadina spenta', com_e()[0] == 'off', com_e())


async def caso_profilo_inizializzazione():
    from homeassistant.components.persistent_notification.helpers import _async_get_or_create_notifications
    luce('on', **DI_PRIMA)
    await wait(1)
    controlla('di partenza Invio su OFF', st(INVIO) == 'off', st(INVIO))
    await script('profilo_inizializzazione')
    await wait(60)
    notifiche = _async_get_or_create_notifications(simlib.HASS)
    controlla('Profilo Inizializzazione: Invio su ON', st(INVIO) == 'on', st(INVIO))
    controlla('Profilo Inizializzazione: Luminosità 60', st(LUMINOSITA) == '60.0', st(LUMINOSITA))
    controlla('notifica per scegliere la lampadina (una sola)',
              notifiche.get(NOTIFICA, {}).get('message') == "Aggiornare Manualmente l'Entità Lampadina Segnale Luminoso"
              and sum(1 for k in notifiche if 'lampadina' in k) == 1, {k: v.get('message') for k, v in notifiche.items()})
    await utente('select', 'select_option', SCELTA, option=LUCE)
    await wait(3)
    controlla('lampadina scelta: la notifica sparisce', NOTIFICA not in notifiche, list(notifiche))
    # il Profilo Inizializzazione cambia le impostazioni della VMC: la lampadina mostra lo stato
    # che la scheda mostra adesso (Stato LED Interfaccia e velocità), al 60 %
    modulo = sys.modules['custom_components.vmc_master.nativa.segnale']
    situazione = modulo.SITUAZIONI[modulo.chiave_situazione(
        st('sensor.vmc_master_stato_led_interfaccia'),
        st('sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'))]
    t = _ora()
    await wait(6)
    picchi = {c[1] for c in colori(chiamate_dal(t))} | ({60} if situazione.ritmo == 'fisso' and verde_al(60) else set())
    controlla(f'lampadina scelta: «{situazione.nome}» (lo stato della scheda), punto alto 60 %',
              st(IN_CORSO) == situazione.nome and max(picchi or {0}) == 60, (st(IN_CORSO), sorted(picchi), com_e()))


async def caso_luminosita():
    await segnale_acceso()
    await utente('number', 'set_value', LUMINOSITA, value=30)
    await wait(2)
    controlla('Luminosità 30: verde al 30 %', verde_al(30), com_e())
    VMC.power(False)
    t = _ora()
    await attendi_offline()
    await wait(20)
    controlla('Luminosità 30, Black-Out: bianco dal 3 % al 30 %',
              set(colori(chiamate_dal(t))) == {(BIANCO, 30), (BIANCO, 3)}, sorted(set(colori(chiamate_dal(t)))))
    await utente('number', 'set_value', LUMINOSITA, value=100)
    t = _ora()
    await wait(5)
    controlla('Luminosità 100, Black-Out: bianco dal 10 % al 100 %',
              set(colori(chiamate_dal(t))) == {(BIANCO, 100), (BIANCO, 10)}, sorted(set(colori(chiamate_dal(t)))))


async def caso_solo_allerte():
    await segnale_acceso('Solo Allerte')
    controlla('Solo Allerte senza allerte: «In attesa di un\'allerta»', st(IN_CORSO) == "In attesa di un'allerta", st(IN_CORSO))
    controlla('Solo Allerte senza allerte: la lampadina resta com\'era', com_e() == ('on', (30.0, 50.0), 128, 'hs'), com_e())
    VMC.power(False)
    t = _ora()
    await attendi_offline()
    await wait(20)
    controlla('Solo Allerte, Black-Out: lampeggio bianco', set(colori(chiamate_dal(t))) == {(BIANCO, 60), (BIANCO, 6)},
              sorted(set(colori(chiamate_dal(t)))))
    VMC.power(True)
    await attendi_online()
    await wait(20)
    controlla('Solo Allerte, VMC di nuovo ON-Line: la lampadina torna com\'era',
              com_e() == ('on', (30.0, 50.0), 128, 'hs') and st(IN_CORSO) == "In attesa di un'allerta", (com_e(), st(IN_CORSO)))


async def caso_fascia_oraria():
    import datetime as dt
    from homeassistant.util import dt as dt_util
    await segnale_acceso()
    adesso = dt_util.now()
    inizio = (adesso + dt.timedelta(minutes=2)).replace(second=0, microsecond=0)
    fine = inizio + dt.timedelta(minutes=2)
    await utente('time', 'set_value', INIZIO, time=inizio.strftime('%H:%M:%S'))
    await utente('time', 'set_value', FINE, time=fine.strftime('%H:%M:%S'))
    await wait(2)
    controlla('prima della fascia: «Fuori fascia oraria», lampadina com\'era',
              st(IN_CORSO) == 'Fuori fascia oraria' and com_e() == ('on', (30.0, 50.0), 128, 'hs'), (st(IN_CORSO), com_e()))
    await wait((inizio - dt_util.now()).total_seconds() + 2)
    controlla('all\'Ora Inizio: «Verde fisso» al 60 %', st(IN_CORSO) == 'Verde fisso' and verde_al(60), (st(IN_CORSO), com_e()))
    await wait((fine - dt_util.now()).total_seconds() + 2)
    controlla('all\'Ora Fine: la lampadina torna com\'era (accesa, arancio tenue)',
              com_e() == ('on', (30.0, 50.0), 128, 'hs') and st(IN_CORSO) == 'Fuori fascia oraria', (com_e(), st(IN_CORSO)))


# ------------------------------------------- allineamento con la scheda (LED della gif)
LED = 'sensor.vmc_master_stato_led_interfaccia'
VEL = 'sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'
FREE = 'sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'
CAMPIONI = []


def _modulo():
    return sys.modules['custom_components.vmc_master.nativa.segnale']


def atteso():
    m = _modulo()
    return m.SITUAZIONI[m.chiave_situazione(st(LED), st(VEL))].nome


async def campiona(durata, passo=1.0):
    """Ogni ``passo`` s: velocità, LED della scheda, testo del Free, testo del sensore del
    segnale e quello atteso dal LED (la gif); i disallineamenti (oltre 2 s di fila)."""
    fuori = 0
    peggiore = 0
    for _ in range(int(durata / passo)):
        riga = (_ora(), st(VEL), st(LED), st(FREE), st(IN_CORSO), atteso())
        CAMPIONI.append(riga)
        fuori = fuori + passo if riga[4] != riga[5] else 0
        peggiore = max(peggiore, fuori)
        await wait(passo)
    return peggiore


async def azioni(lista):
    for a in lista:
        await runner.do_action(a)


async def caso_free_heating_spento():
    """Free Heating in corso (Velocità Free), la temperatura esterna diventa sfavorevole (Free
    arrestato), poi si spegne l'interruttore del Free Heating: la lampadina segue la gif."""
    import alerts
    await azioni(alerts.free_setup('H') + [('press', 7)])
    await wait(90)
    await segnale_acceso()
    peggiore = await campiona(10)
    await azioni(alerts.FREE_UNFAV['H'])
    peggiore = max(peggiore, await campiona(70))
    await azioni([('switch', 'input_boolean.vmc_master_opzioni_accendi_spegni_vmc_vs_freeheating', False)])
    peggiore = max(peggiore, await campiona(120))
    controlla('Free Heating: la lampadina segue sempre la gif (al massimo 2 s di ritardo)', peggiore <= 2,
              f'peggiore {peggiore} s')


def lampadina_allineata():
    """La lampadina mostra il colore della situazione attesa (la gif): fissa, il colore e la
    luminosità; con il ritmo, l'ultima chiamata ha il colore della situazione."""
    from homeassistant.util import color as color_util
    m = _modulo()
    if st(INVIO) == 'off':
        # Invio spento (anche dal Panic Button): la lampadina spenta (10.3.1)
        return st(IN_CORSO) == m.SPENTO and st(LUCE) == 'off'
    situazione = m.SITUAZIONI[m.chiave_situazione(st(LED), st(VEL))]
    if st(IN_CORSO) != situazione.nome:
        return False
    if situazione.ritmo == m.FISSO:
        # controllo indipendente dal codice provato (vale anche sulla 10.3.0): accesa,
        # stessa tinta e la luminosità scelta (60 %)
        stato = simlib.HASS.states.get(LUCE)
        if stato is None or stato.state != 'on' or not stato.attributes.get('hs_color'):
            return False
        tinta = color_util.color_RGB_to_hs(*situazione.colore)
        scarto = abs(stato.attributes['hs_color'][0] - tinta[0]) % 360
        return (min(scarto, 360 - scarto) < 2 and abs(stato.attributes['hs_color'][1] - tinta[1]) < 2
                and abs((stato.attributes.get('brightness') or 0) - round(60 * 255 / 100)) <= 3)
    ultime = [c for c in CHIAMATE if c[1] == 'turn_on']
    return bool(ultime) and tuple(ultime[-1][2].get('rgb_color', ())) == situazione.colore


async def scenario_con_segnale(sc):
    """Uno scenario dei 17.264 (gen.py) con il Segnale Luminoso acceso: ogni secondo la
    lampadina deve mostrare quello che mostra la gif della scheda (al massimo 2 s di ritardo,
    il tempo di una chiamata)."""
    for a in sc.get('setup', []):
        await runner.do_action(a)
    await wait(sc.get('settle', 90))
    await segnale_acceso()
    t0 = vclock._V[0]
    fuori = peggiore = 0
    peggiori = []
    traccia = []         # i cambi di (velocità, LED, testo della lampadina) e gli interruttori
    eventi = sorted(sc['timeline'], key=lambda x: x[0])
    i = 0
    while vclock._V[0] - t0 < sc['end']:
        while i < len(eventi) and eventi[i][0] <= vclock._V[0] - t0:
            azione = eventi[i][1]
            if azione[0] in ('switch', 'script'):
                traccia.append((round(vclock._V[0] - t0), azione[0], azione[1].split('.')[-1], azione[2] if len(azione) > 2 else None))
            await runner.do_action(azione); i += 1
        adesso = (st(VEL), st(LED), st(IN_CORSO))
        if not traccia or traccia[-1][1:] != adesso:
            traccia.append((round(vclock._V[0] - t0),) + adesso)
        ok = lampadina_allineata()
        fuori = 0 if ok else fuori + 1
        if fuori > peggiore:
            peggiore = fuori
            peggiori = (round(vclock._V[0] - t0), st(VEL), st(LED), st(IN_CORSO), atteso(), com_e())
        await wait(1)
    controlla(f"{sc['id']}: lampadina come la gif", peggiore <= 2, f'{peggiore} s, {peggiori}')
    CONTROLLI.append(('traccia', True, traccia))
    # alla fine: le voci di «Allerta Monitoraggio Totale» (perché la gif è «VMC ferma con un'altra allerta»)
    voci = ['alert_monitoraggio_black_out', 'alert_monitoraggio_umidita', 'umidita_interna_status',
            'umidita_esterna_status', 'alert_monitoraggio_co2', 'alert_monitoraggio_voc', 'alert_monitoraggio_pdr',
            'alert_monitoraggio_congelamento', 'congelamento_verifica_soglia', 'alert_monitoraggio_delta',
            'delta_temp_verifica_soglia', 'alert_monitoraggio_free_heating_o_free_cooling_disabilitato',
            'alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi',
            'alert_monitoraggio_offset_tutti_min', 'alert_monitoraggio_totale', 'temp_interna_status', 'temp_esterna_status']
    CONTROLLI.append(('allerte', True, {v: st(f'sensor.vmc_master_{v}') for v in voci}))


CASI = {k[5:]: v for k, v in dict(globals()).items() if k.startswith('caso_')}


# ---------------------------------------------------------------------------- esecuzione
def figlio(nome, wfd):
    try:
        simlib.fork_prepare_child()
        risultato = VMC.loop.run_until_complete(_esegui(nome))
    except BaseException:
        risultato = dict(caso=nome, errore=traceback.format_exc()[-3000:], controlli=CONTROLLI)
    with os.fdopen(wfd, 'wb') as f:
        f.write(json.dumps(risultato).encode())
    os._exit(0)


async def _esegui(nome):
    CHIAMATE.clear(); CONTROLLI.clear(); CAMPIONI.clear()
    await CASI[nome]()
    return dict(caso=nome, controlli=CONTROLLI, chiamate=CHIAMATE[-60:], campioni=CAMPIONI)


def main():
    uscita, cfg_base = sys.argv[1], sys.argv[2]
    filtro = re.compile(sys.argv[3]) if len(sys.argv) > 3 else None
    # «famiglie:<regex>»: gli scenari di gen.py con quell'id, con il Segnale Luminoso acceso
    scenari = None
    if len(sys.argv) > 3 and sys.argv[3].startswith('famiglie:'):
        import gen
        scelta = re.compile(sys.argv[3][len('famiglie:'):])
        scenari = {sc['id']: sc for fam in gen.all_scenarios().values() for sc in fam if scelta.search(sc['id'])}
        filtro = None
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    cfg = uscita + '.cfg'
    var = runner.carica_variante('varianti.nativa4')
    if not os.path.exists(os.path.join(cfg, '.preparata')):
        shutil.rmtree(cfg, ignore_errors=True)
        shutil.copytree(cfg_base, cfg)
        var.prepara_configurazione(cfg)
        open(os.path.join(cfg, '.preparata'), 'w').close()
    import logging
    logging.disable(logging.CRITICAL)
    loop = vclock.VLoop(); asyncio.set_event_loop(loop)
    simlib.installa_esecutori(loop)

    async def avvio():
        hass = await simlib.boot(cfg, var, None)
        for servizio in ('turn_on', 'turn_off'):
            hass.services.async_register('light', servizio, _servizio_luce)
        await scen.base_setup()
        await wait(300)
    loop.run_until_complete(avvio())
    risultati = []
    nomi = list(scenari) if scenari is not None else [n for n in CASI if not filtro or filtro.search(n)]
    if scenari is not None:
        for nome, sc in scenari.items():
            CASI[nome] = (lambda sc=sc: scenario_con_segnale(sc))
    import select as _sel
    in_corso = {}
    while nomi or in_corso:
        while nomi and len(in_corso) < nproc:
            nome = nomi.pop(0)
            r, w = os.pipe()
            pid = os.fork()
            if pid == 0:
                os.close(r); figlio(nome, w)
            os.close(w)
            in_corso[r] = (pid, nome, [])
        pronti, _, _ = _sel.select(list(in_corso), [], [], 1.0)
        for r in pronti:
            pid, nome, pezzi = in_corso[r]
            chunk = os.read(r, 1 << 20)
            if chunk:
                pezzi.append(chunk); continue
            os.close(r); os.waitpid(pid, 0); del in_corso[r]
            dati = b''.join(pezzi)
            risultati.append(json.loads(dati) if dati else dict(caso=nome, errore='nessun risultato', controlli=[]))
            if scenari is not None and len(risultati) % 50 == 0:
                print(f'{len(risultati)}/{len(scenari)}', flush=True)
    json.dump(risultati, open(uscita, 'w'), ensure_ascii=False)
    passati = falliti = 0
    for ris in sorted(risultati, key=lambda r: r['caso']):
        ris['controlli'] = [c for c in ris['controlli'] if c[0] not in ('traccia', 'allerte')]  # nel json restano
        if scenari is not None and not ris.get('errore') and all(e for _, e, _ in ris['controlli']):
            passati += len(ris['controlli'])
            continue
        print(f"== {ris['caso']}")
        if ris.get('errore'):
            print('   ERRORE:', ris['errore'].splitlines()[-1]); falliti += 1
        for nome, esito, dettaglio in ris['controlli']:
            print(f"   {'PASSA    ' if esito else 'NON PASSA'} {nome}" + ('' if esito else f'  [{dettaglio}]'))
            passati += esito; falliti += not esito
    print(f'controlli: {passati} passano, {falliti} non passano')


if __name__ == '__main__':
    main()
