"""Prova da capo a fondo del Segnale Luminoso (10.3.2) su Home Assistant vero.

Avvia Home Assistant con la VMC nativa (variante ``nativa4``) e la VMC finta (``fakevmc``, con il
Black-Out vero: la VMC si spegne e riparte), aggiunge una lampadina a colori finta
(``light.sim_lampadina``, servizi ``light.turn_on``/``turn_off`` che si comportano come una
lampadina vera: colore, luminosità, spenta, «non risponde» quando non è raggiungibile; dalla
10.3.7 anche ``light.sim_lampadina_2`` e il gruppo finto ``light.sim_gruppo`` con le due, per
``caso_gruppo``) e prova un caso per processo figlio (fork), come ``runner.py``. Ogni caso controlla il testo del sensore
«Segnale Luminoso in Corso», le chiamate alla lampadina e com'è la lampadina alla fine.

Dalla 10.3.2 il controllo è indipendente dal codice provato (prima l'atteso veniva dalle
situazioni del modulo del segnale, cioè dal codice stesso):
- la gif attesa è quella che la scheda nativa del repository provato
  (``nativa/scheda_nativa.txt``) mostra adesso, dalle condizioni di tutte le card
  ``conditional`` che contengono ciascuna delle 25 intestazioni;
- colore, ritmo e testo dalla gif (tabelle ``GIF_FERMA``/``GIF_IN_FUNZIONE``: il LED della
  gif fermo o lampeggiante, il flusso del colore dell'allerta); luminosità dalla «Luminosità
  Lampadina»: la luce fissa e il punto alto del ritmo al suo valore, il punto basso un decimo
  (almeno 1 %); «Solo Allerte» con la gif verde, fuori fascia oraria o senza la lampadina
  scelta: la lampadina com'era; Invio su OFF: spenta;
- la lampadina osservata: il suo stato (colore, luminosità) e le chiamate ``light.turn_on``
  per il ritmo (lampeggio: punto alto e punto basso ogni 0,5 s, senza transizione; respiro:
  ogni 2 s con la transizione di 2 s).
Ogni caso confronta ogni 0,25 s virtuali (``PASSO``), da quando Invio Segnale Luminoso si
accende: un disallineamento più lungo di 1 s (``SOGLIA``) non passa. Non contano i momenti con
la lampadina non raggiungibile o non disponibile (non può mostrare nulla) e, quando torna
raggiungibile senza cambiare stato, fino alla prima chiamata e al massimo per ``RIPROVA`` s
(il segnale lo sa solo al tentativo dopo).

Uso (dalla cartella del simulatore, con il Python di Home Assistant):

    VMC_RADICE=<repository> python segnale_e2e.py <uscita.json> <cfg_base> [regex dei casi] [processi]

``cfg_base`` è una configurazione di ``build_config.py``; la copia per la variante si prepara in
``<uscita>.cfg`` (cancellarla se cambia il codice dell'integrazione). Il risultato: un riepilogo
a schermo (PASSA/NON PASSA per ogni controllo) e il dettaglio in ``<uscita.json>``.
"""

import asyncio
import colorsys
import functools
import json
import os
import re
import shutil
import sys
import traceback

import yaml

import fakevmc
import runner
import scen
import simlib
import vclock
from simlib import st, wait
from varianti.nativa4 import RADICE

VMC = fakevmc.VMC
LUCE = 'light.sim_lampadina'
# caso_gruppo (10.3.7): una seconda lampadina finta e un gruppo finto con le due (lo stato con
# l'attributo ``entity_id`` come i gruppi di luci; una chiamata al gruppo va alle due lampadine)
LUCE_2 = 'light.sim_lampadina_2'
GRUPPO = 'light.sim_gruppo'
MEMBRI_GRUPPO = (LUCE, LUCE_2)
INVIO = 'switch.vmc_master_segnale_luminoso'
SCELTA = 'select.vmc_master_selected_light_entity'
STATI = 'select.vmc_master_segnale_luminoso_stati'
LUMINOSITA = 'number.vmc_master_segnale_luminoso_luminosita'
INIZIO = 'time.vmc_master_segnale_luminoso_start_time'
FINE = 'time.vmc_master_segnale_luminoso_end_time'
IN_CORSO = 'sensor.vmc_master_segnale_luminoso_in_corso'
NOTIFICA = 'vmc_master_aggiorna_entita_lampadina_segnale_luminoso'
IP = 'sensor.vmc_master_status_ip_interfaccia'
LED = 'sensor.vmc_master_stato_led_interfaccia'
VEL = 'sensor.vmc_master_status_ventola_lettura_codice_interpretato_interfaccia'
FREE = 'sensor.vmc_master_alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi'
CNE = 'binary_sensor.vmc_master_spia_calendario_comando_non_eseguito'
SPIE = tuple(f'binary_sensor.vmc_master_spia_velocita_{s}' for s in
             ('0', '1', '2', '3', '4', 'notturna', 'iperventilazione', 'freecooling'))
SOLO_ALLERTE = 'Solo Allerte'
IN_ATTESA = "In attesa di un'allerta"
# com'è la lampadina prima del segnale: accesa, arancio tenue, metà luminosità
DI_PRIMA = dict(color_mode='hs', hs_color=(30.0, 50.0), brightness=128)
COM_ERA = ('on', (30.0, 50.0), 128, 'hs')
BIANCO_CALDO = dict(color_mode='color_temp', color_temp_kelvin=2700, hs_color=(30.0, 60.0), brightness=255)

PASSO = 0.25         # s virtuali fra due confronti lampadina <-> gif
SOGLIA = 1.0         # s: il disallineamento più lungo ammesso (il tempo di una chiamata)
RIPROVA = 10         # s: «riprova ogni 10 s» (scheda, voce 23 del Pannello Informazioni)
SCHEDA = RADICE / 'custom_components' / 'vmc_master' / 'nativa' / 'scheda_nativa.txt'

CHIAMATE = []        # (istante virtuale, servizio, dati): le chiamate a ``LUCE``
ALTRE = []           # (istante virtuale, entità, servizio, dati): le chiamate a ``LUCE_2`` e a ``GRUPPO``
CONTROLLI = []       # (nome, esito, dettaglio)
CAMPIONI = []        # caso_free_heating_spento: le righe del confronto quando cambiano
ULTIMA_UTENTE = [None]   # (stato, attributi, last_changed di Invio): la lampadina cambiata da altri


class _Lampadina(dict):
    """``raggiungibile``: la lampadina risponde alle chiamate; ``tornata``: l'istante in cui è
    tornata raggiungibile senza cambiare stato (il segnale lo sa al tentativo dopo)."""

    def __setitem__(self, chiave, valore):
        if chiave == 'raggiungibile' and valore and not self.get('raggiungibile'):
            super().__setitem__('tornata', vclock._V[0])
        super().__setitem__(chiave, valore)


LAMPADINA = _Lampadina(raggiungibile=True, tornata=None)


def _ora():
    return round(vclock._V[0], 2)


def _attributi(**altri):
    return {'supported_color_modes': ['hs', 'color_temp'], 'friendly_name': 'Lampadina finta', **altri}


def luce(stato, **attributi):
    """La lampadina cambiata da altri (la corrente che torna, l'app della lampadina)."""
    invio = simlib.HASS.states.get(INVIO)
    ULTIMA_UTENTE[0] = (stato, dict(attributi), invio.last_changed if invio else None)
    LAMPADINA['tornata'] = None
    simlib.HASS.states.async_set(LUCE, stato, _attributi(**attributi))


async def _servizio_luce(chiamata):
    """``light.turn_on``/``turn_off`` delle lampadine finte. Ogni entità diversa da ``LUCE_2`` e
    ``GRUPPO`` è ``LUCE`` (come prima della 10.3.7); una chiamata a ``GRUPPO`` va alle due
    lampadine, come fa un gruppo di luci."""
    from homeassistant.exceptions import HomeAssistantError
    entita = chiamata.data.get('entity_id', LUCE)
    dati = {k: v for k, v in chiamata.data.items() if k != 'entity_id'}
    bersagli = []
    for e in [entita] if isinstance(entita, str) else list(entita):
        if e == GRUPPO:
            ALTRE.append((_ora(), GRUPPO, chiamata.service, dati))
            bersagli += MEMBRI_GRUPPO
        else:
            bersagli.append(e if e == LUCE_2 else LUCE)
    for e in bersagli:
        if e == LUCE_2:
            ALTRE.append((_ora(), LUCE_2, chiamata.service, dati))
        else:
            CHIAMATE.append((_ora(), chiamata.service, dati))
            if not LAMPADINA['raggiungibile']:
                raise HomeAssistantError('la lampadina non risponde')
            LAMPADINA['tornata'] = None
        _applica(e, chiamata.service, dati, chiamata.context)


def _applica(entita, servizio, dati, contesto):
    """La lampadina finta ``entita`` dopo la chiamata: colore, luminosità, spenta."""
    from homeassistant.util import color as color_util
    attuale = simlib.HASS.states.get(entita)
    attributi = dict(attuale.attributes) if attuale is not None else _attributi()
    if servizio == 'turn_off':
        for chiave in ('color_mode', 'hs_color', 'brightness', 'color_temp_kelvin', 'rgb_color', 'effect'):
            attributi.pop(chiave, None)
        stato = 'off'
    else:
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
    simlib.HASS.states.async_set(entita, stato, attributi, context=contesto)


def controlla(nome, esito, dettaglio=''):
    CONTROLLI.append((nome, bool(esito), str(dettaglio)[:600]))


# ------------------------------------------------------- la gif della scheda (indipendente)
@functools.cache
def intestazioni():
    """Le 25 intestazioni della scheda nativa (header con un'immagine di «Intestazione»), in
    ordine di documento, ognuna con le condizioni di tutte le card ``conditional`` che la
    contengono."""
    class Lettore(yaml.SafeLoader):
        pass

    def qualsiasi(lettore, _suffisso, nodo):   # i tag della scheda (!include, ...) come dati
        if isinstance(nodo, yaml.ScalarNode):
            return lettore.construct_scalar(nodo)
        if isinstance(nodo, yaml.SequenceNode):
            return lettore.construct_sequence(nodo)
        return lettore.construct_mapping(nodo)

    Lettore.add_multi_constructor('!', qualsiasi)
    scheda = yaml.load(SCHEDA.read_text(encoding='utf-8'), Loader=Lettore)
    trovate = []

    def visita(nodo, condizioni):
        if isinstance(nodo, dict):
            if nodo.get('type') == 'conditional' and isinstance(nodo.get('conditions'), list):
                condizioni = condizioni + nodo['conditions']
            testata = nodo.get('header')
            if isinstance(testata, dict) and 'Intestazione' in str(testata.get('image', '')):
                trovate.append((testata['image'].split('/')[-1].split('?')[0].replace('.webp', ''), condizioni))
            for chiave, valore in nodo.items():
                if chiave != 'conditions':
                    visita(valore, condizioni)
        elif isinstance(nodo, list):
            for valore in nodo:
                visita(valore, condizioni)

    visita(scheda, [])
    assert len(trovate) == 25, f'intestazioni nella scheda: {len(trovate)}'
    return trovate


def _elenco(valore):
    return [str(v) for v in (valore if isinstance(valore, list) else [valore])]


def _vera(condizione):
    """Una condizione di card conditional come la valuta il frontend (entità che non c'è:
    «unavailable»)."""
    tipo = condizione.get('condition', 'state')
    if tipo in ('and', 'or'):
        esiti = [_vera(c) for c in condizione['conditions']]
        return all(esiti) if tipo == 'and' else any(esiti)
    if tipo != 'state':
        raise ValueError(f'condizione non prevista: {condizione}')
    valore = st(condizione['entity'])
    valore = 'unavailable' if valore is None else valore
    if 'state' in condizione:
        return valore in _elenco(condizione['state'])
    return valore not in _elenco(condizione['state_not'])


def gif_mostrate():
    """Le intestazioni che la scheda mostra adesso, dall'alto in basso."""
    return [gif for gif, condizioni in intestazioni() if all(_vera(c) for c in condizioni)]


# la gif -> (colore, ritmo, testo del sensore «Segnale Luminoso in Corso»): voce 22 del
# Pannello Informazioni e README («verde: nessuna allerta; azzurro: Umidità; rosso: CO₂/VOC;
# giallo: Congelamento, Δ Temp., P. di Rugiada o Free arrestato; viola lampeggiante: VMC OFF-Line,
# anche nel ripristino della velocità dopo un Black-Out, o Comando non eseguito nel Calendario»;
# dalla 10.3.5 il LED della gif è verde senza allerte e viola con la VMC OFF-Line, come la lampadina)
GIF_FERMA = {        # il LED della gif con la VMC ferma o OFF-Line
    'ferma_off_line': ('viola', 'lampeggio', 'Viola, lampeggio veloce'),
    'ferma_normale': ('verde', 'respiro', 'Verde, respiro lento'),
    'ferma_allerta': ('giallo', 'lampeggio', 'Giallo, lampeggio veloce'),
    'ferma_allerta_lenta': ('giallo', 'respiro', 'Giallo, respiro lento'),
}
GIF_IN_FUNZIONE = {  # il flusso della gif con la VMC in funzione (prima parola del nome): fisso
    'normale': ('verde', 'fisso', 'Verde fisso'),
    'umidita': ('azzurro', 'fisso', 'Azzurro fisso'),
    'inquinanti': ('rosso', 'fisso', 'Rosso fisso'),
    'allerta': ('giallo', 'fisso', 'Giallo fisso'),
}
MEZZO_PERIODO = {'lampeggio': 0.5, 'respiro': 2.0}
TRANSIZIONE = {'lampeggio': None, 'respiro': 2.0}


def aspetto(gif):
    return GIF_FERMA.get(gif) or GIF_IN_FUNZIONE[gif.split('_')[0]]


def famiglia_hs(tinta, saturazione):
    """Tinta 0-360 e saturazione 0-100 -> nome del colore."""
    if saturazione < 15:
        return 'bianco'
    for nome, da, a in (
        ('verde', 80, 150), ('azzurro', 165, 210), ('giallo', 40, 65), ('viola', 255, 300)
    ):
        if da <= tinta <= a:
            return nome
    if tinta >= 345 or tinta <= 15:
        return 'rosso'
    return f'altro({tinta:.0f},{saturazione:.0f})'


def famiglia_rgb(rgb):
    tinta, saturazione, _v = colorsys.rgb_to_hsv(*(x / 255 for x in rgb))
    return famiglia_hs(tinta * 360, saturazione * 100)


def punto_alto():
    """La «Luminosità Lampadina» (%), almeno 1."""
    valore = st(LUMINOSITA)
    return None if valore in (None, 'unknown', 'unavailable') else max(1, round(float(valore)))


def punto_basso_valido(alta, percento):
    """Il punto basso del ritmo: un decimo del punto alto (arrotondato), almeno 1 %."""
    return percento in {max(1, int(alta / 10 + 0.5)), max(1, -int(-(alta / 10 - 0.5)))}


def osservata(t):
    """Com'è la lampadina finta all'istante t: ('spenta',) o (colore, ritmo, luminosità in %);
    ritmo 'fisso_o_lampeggio' nei primi 0,5 s di una chiamata senza transizione (il primo
    punto alto del lampeggio e la luce fissa non si distinguono ancora)."""
    stato = simlib.HASS.states.get(LUCE)
    if stato is None or stato.state != 'on':
        return ('spenta',)
    hs = stato.attributes.get('hs_color')
    luminosita = stato.attributes.get('brightness')
    if not hs or luminosita is None:
        return ('altro', stato.state, str(dict(stato.attributes))[:120])
    colore, percento = famiglia_hs(*hs), round(luminosita * 100 / 255, 1)
    accensioni = [c for c in CHIAMATE if c[1] == 'turn_on' and c[0] <= t + 1e-6]
    ultima = accensioni[-1] if accensioni else None
    if ultima and ultima[2].get('rgb_color') and famiglia_rgb(ultima[2]['rgb_color']) == colore \
            and abs(percento - ultima[2].get('brightness_pct', -99)) <= 0.5:
        dati = ultima[2]
        for ritmo, mezzo in MEZZO_PERIODO.items():
            if dati.get('transition') != TRANSIZIONE[ritmo] or t - ultima[0] > mezzo + 0.01:
                continue
            prima = accensioni[-2] if len(accensioni) > 1 else None
            if prima and prima[2].get('rgb_color') == dati['rgb_color'] \
                    and prima[2].get('transition') == dati.get('transition') \
                    and abs(ultima[0] - prima[0] - mezzo) <= 0.02 \
                    and prima[2].get('brightness_pct') != dati['brightness_pct']:
                return (colore, ritmo, (dati['brightness_pct'], prima[2].get('brightness_pct')))
            return (colore, 'respiro' if ritmo == 'respiro' else 'fisso_o_lampeggio', (dati['brightness_pct'],))
    return (colore, 'fisso', (percento,))


def _uguale(stato, voluto, attributi):
    if stato.state != voluto:
        return False
    if voluto != 'on':
        return True
    if abs((stato.attributes.get('brightness') or -99) - attributi.get('brightness', -99)) > 1:
        return False
    if attributi.get('color_mode') == 'color_temp':
        return (stato.attributes.get('color_mode') == 'color_temp'
                and stato.attributes.get('color_temp_kelvin') == attributi.get('color_temp_kelvin'))
    hs, hs0 = stato.attributes.get('hs_color'), attributi.get('hs_color')
    return bool(hs and hs0) and abs(hs[0] - hs0[0]) < 1 and abs(hs[1] - hs0[1]) < 1


def com_era():
    """La lampadina com'era prima del segnale (arancio tenue di ``segnale_acceso``) o come l'ha
    cambiata per ultima la prova (la corrente che torna, ``luce``)."""
    stato = simlib.HASS.states.get(LUCE)
    if stato is None:
        return False
    utente = ULTIMA_UTENTE[0]
    return _uguale(stato, 'on', DI_PRIMA) or (utente is not None and _uguale(stato, utente[0], utente[1]))


def in_fascia():
    """Dentro la fascia oraria (Ora Inizio uguale a Ora Fine: tutto il giorno)."""
    from homeassistant.util import dt as dt_util
    inizio, fine = st(INIZIO), st(FINE)
    if inizio == fine:
        return True
    adesso = dt_util.now().strftime('%H:%M:%S')
    return inizio <= adesso < fine if inizio < fine else (adesso >= inizio or adesso < fine)


def _come_attesa(attesa, vista):
    colore, ritmo, alta = attesa
    if vista[0] != colore or len(vista) < 3:
        return False
    punti = vista[2]
    if ritmo == 'fisso':
        return vista[1] in ('fisso', 'fisso_o_lampeggio') and abs(punti[0] - alta) <= 0.5
    if vista[1] == 'fisso_o_lampeggio':
        return ritmo == 'lampeggio' and punti == (alta,)
    return (vista[1] == ritmo and alta in punti
            and all(p == alta or punto_basso_valido(alta, p) for p in punti))


def confronta(t=None):
    """(esito, motivo, atteso, osservato) adesso. esito None: non si può dire (lampadina non
    raggiungibile o non disponibile, nessuna gif)."""
    t = vclock._V[0] if t is None else t
    stato = simlib.HASS.states.get(LUCE)
    gif = gif_mostrate()
    if stato is None or stato.state == 'unavailable' or not LAMPADINA['raggiungibile'] \
            or (LAMPADINA['tornata'] is not None and t - LAMPADINA['tornata'] <= RIPROVA + PASSO):
        return None, 'lampadina non raggiungibile', None, (stato.state if stato else None)
    if st(SCELTA) not in (LUCE, GRUPPO):    # GRUPPO: LUCE è una sua lampadina
        return com_era(), 'lampadina non scelta', ('com_era',), com_e()
    if st(INVIO) != 'on':
        # Invio su OFF spegne la lampadina; se poi la cambia qualcun altro resta com'è
        utente, invio = ULTIMA_UTENTE[0], simlib.HASS.states.get(INVIO)
        cambiata = utente is not None and invio is not None and utente[2] == invio.last_changed
        vista = osservata(t)
        return (vista == ('spenta',) or (cambiata and _uguale(stato, utente[0], utente[1])),
                'Invio su OFF', ('spenta',), vista)
    if not in_fascia():
        return com_era(), 'fuori fascia oraria', ('com_era',), com_e()
    if not gif:
        return None, 'nessuna gif', None, osservata(t)
    colore, ritmo, _testo = aspetto(gif[0])
    if st(STATI) == SOLO_ALLERTE and colore == 'verde':
        return com_era(), '+'.join(gif), ('com_era',), com_e()
    attesa = (colore, ritmo, punto_alto())
    vista = osservata(t)
    return _come_attesa(attesa, vista), '+'.join(gif), attesa, vista


def atteso():
    """Il testo della situazione che mostra la gif in cima alla scheda (None: nessuna gif)."""
    gif = gif_mostrate()
    return aspetto(gif[0])[2] if gif else None


def lampadina_allineata():
    """La lampadina mostra adesso quello che mostra la gif (o non si può dire)."""
    return confronta()[0] is not False


class Misura:
    """Il confronto lampadina <-> gif ogni ``PASSO`` s, da quando Invio Segnale Luminoso si
    accende: gli episodi di disallineamento (inizio, durata, gif, atteso, osservato)."""

    def __init__(self):
        self.t0 = vclock._V[0]
        self.avviata = False
        self.fuori_da = None
        self.episodi = []
        self.campioni = 0
        self.non_raggiungibile = 0.0
        self.senza_gif = 0.0
        self.gif_viste = {}

    def campiona(self):
        self.avviata = self.avviata or st(INVIO) == 'on'
        if not self.avviata:
            return None
        rel = round(vclock._V[0] - self.t0, 2)
        esito, motivo, attesa, vista = confronta()
        self.campioni += 1
        self.gif_viste[motivo] = self.gif_viste.get(motivo, 0) + 1
        if esito is None:
            if motivo == 'nessuna gif':
                self.senza_gif += PASSO
            else:
                self.non_raggiungibile += PASSO
        if esito is False and self.fuori_da is None:
            self.fuori_da = dict(t=rel, gif=motivo, atteso=attesa, osservato=str(vista)[:120], testo=st(IN_CORSO),
                                 ip=st(IP), spie=[s.rsplit('_', 1)[-1] for s in SPIE if st(s) == 'on'])
        elif esito is not False and self.fuori_da is not None:
            self._chiudi_episodio(rel)
        return esito, motivo, attesa, vista

    def _chiudi_episodio(self, rel):
        self.fuori_da['durata'] = round(rel - self.fuori_da['t'], 2)
        self.episodi.append(self.fuori_da)
        self.fuori_da = None

    @property
    def peggiore(self):
        return max((e['durata'] for e in self.episodi), default=0.0)

    def registra(self, nome):
        if self.fuori_da is not None:
            self._chiudi_episodio(round(vclock._V[0] - self.t0, 2))
        lunghi = [e for e in self.episodi if e['durata'] > SOGLIA + 1e-9]
        controlla(nome, self.campioni > 0 and not lunghi,
                  f'peggiore {self.peggiore} s, campioni {self.campioni}; ' + json.dumps(lunghi[:3], ensure_ascii=False))
        CONTROLLI.append(('campioni', True, dict(peggiore=self.peggiore, episodi=self.episodi, campioni=self.campioni,
                                                 non_raggiungibile=self.non_raggiungibile, senza_gif=self.senza_gif,
                                                 gif_viste=self.gif_viste)))


def _con_campionatore(caso):
    """Il caso con il confronto lampadina <-> gif ogni ``PASSO`` s per tutta la sua durata."""
    @functools.wraps(caso)
    async def con_campionatore():
        misura = Misura()
        fermo = asyncio.Event()

        async def campionatore():
            while not fermo.is_set():
                misura.campiona()
                await wait(PASSO)
        compito = asyncio.ensure_future(campionatore())
        try:
            await caso()
        finally:
            fermo.set()
            compito.cancel()
        misura.registra(f'lampadina come la gif della scheda ogni {PASSO} s (al massimo {SOGLIA:.0f} s fuori)')
    return con_campionatore


# ------------------------------------------------------------------------- aiuti dei casi
def com_e(entita=LUCE):
    s = simlib.HASS.states.get(entita)
    if s is None:
        return None
    return (s.state, s.attributes.get('hs_color'), s.attributes.get('brightness'), s.attributes.get('color_mode'))


def colore_al(colore, percento, entita=LUCE):
    """La lampadina accesa, fissa, di quel colore e a quella luminosità (%)."""
    s = simlib.HASS.states.get(entita)
    hs = s.attributes.get('hs_color')
    return (s.state == 'on' and bool(hs) and famiglia_hs(*hs) == colore
            and abs((s.attributes.get('brightness') or 0) - percento * 255 / 100) <= 1)


def chiamate_dal(t):
    return [c for c in CHIAMATE if c[0] >= t]


def colori(chiamate):
    """(colore, luminosità %) delle accensioni."""
    return [(famiglia_rgb(c[2]['rgb_color']) if 'rgb_color' in c[2] else None, c[2].get('brightness_pct'))
            for c in chiamate if c[1] == 'turn_on']


def spie_accese():
    return [s.rsplit('_', 1)[-1] for s in SPIE if st(s) == 'on']


async def attendi(condizione, massimo):
    """Aspetta (al massimo ``massimo`` s) che la condizione sia vera: True se lo diventa."""
    for _ in range(int(massimo / PASSO)):
        if condizione():
            return True
        await wait(PASSO)
    return bool(condizione())


async def attendi_fine_ripristino(massimo=180):
    """VMC ON-Line e nessuna spia velocità accesa: finito il ripristino della velocità in uso
    prima del Black-Out."""
    return await attendi(lambda: st(IP) == 'ON-Line' and not spie_accese(), massimo)


async def utente(dominio, servizio, entita, **dati):
    from homeassistant.core import Context
    await simlib.HASS.services.async_call(dominio, servizio, {'entity_id': entita, **dati}, blocking=True,
                                          context=Context(user_id=simlib.UTENTE))
    await wait(1)


async def script(chiave):
    from homeassistant.core import Context
    await runner.VARIANTE.script(simlib.HASS, f'script.vmc_master_{chiave}', {}, Context(user_id=simlib.UTENTE))
    await wait(1)


async def segnale_acceso(stati='Tutti gli Stati', lampadina=LUCE):
    """La lampadina accesa (arancio tenue), scelta (o il gruppo ``lampadina``); fascia tutto il
    giorno; Invio su ON."""
    luce('on', **DI_PRIMA)
    await wait(1)
    await utente('select', 'select_option', SCELTA, option=lampadina)
    await utente('time', 'set_value', INIZIO, time='00:00:00')
    await utente('time', 'set_value', FINE, time='00:00:00')
    await utente('select', 'select_option', STATI, option=stati)
    await utente('switch', 'turn_on', INVIO)
    await wait(3)


async def attendi_online(massimo=180):
    for _ in range(massimo):
        if st(IP) == 'ON-Line':
            return True
        await wait(1)
    return False


async def attendi_offline(massimo=120):
    for _ in range(massimo):
        if st(IP) != 'ON-Line':
            return True
        await wait(1)
    return False


# ----------------------------------------------------------------------------------- i casi
async def caso_base():
    await segnale_acceso()
    controlla('testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('lampadina verde al 60 %', colore_al('verde', 60), com_e())
    controlla('una sola chiamata, verde 60 %', colori(CHIAMATE) == [('verde', 60)], CHIAMATE)


async def caso_black_out_solo_vmc():
    """Black-Out della sola VMC (la lampadina resta alimentata): viola lampeggiante con la VMC
    OFF-Line e, di nuovo ON-Line, per tutto il ripristino della velocità in uso prima del
    Black-Out (una spia velocità accesa: la scheda mostra ancora la gif ferma_off_line); finito
    il ripristino, verde fisso."""
    await segnale_acceso()
    VMC.power(False)
    t_off = _ora()
    await attendi_offline()
    await wait(30)
    controlla('Black-Out: testo «Viola, lampeggio veloce»', st(IN_CORSO) == 'Viola, lampeggio veloce', st(IN_CORSO))
    lampeggio = colori(chiamate_dal(t_off))
    controlla('Black-Out: viola dal 6 % al 60 % (la Luminosità del Profilo)',
              set(lampeggio) == {('viola', 60), ('viola', 6)}, sorted(set(lampeggio), key=str))
    VMC.power(True)
    controlla('la VMC torna ON-Line', await attendi_online(), st(IP))
    ripristino = await attendi(spie_accese, 30)
    t_rip = _ora()
    controlla('ripristino della velocità (spia velocità accesa): gif ferma_off_line, «Viola, lampeggio veloce»',
              ripristino and gif_mostrate()[:1] == ['ferma_off_line'] and st(IN_CORSO) == 'Viola, lampeggio veloce',
              (spie_accese(), gif_mostrate(), st(IN_CORSO)))
    controlla('ripristino finito (nessuna spia velocità accesa)', await attendi_fine_ripristino(), spie_accese())
    lampeggio = colori(chiamate_dal(t_rip))
    controlla('durante il ripristino: viola dal 6 % al 60 %', {('viola', 60), ('viola', 6)} <= set(lampeggio),
              sorted(set(lampeggio), key=str))
    await wait(2)
    t = _ora()
    controlla('dopo il ripristino: testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('dopo il ripristino: lampadina verde al 60 %', colore_al('verde', 60), com_e())
    await wait(30)
    controlla('dopo il ripristino: nessun lampeggio rimasto', chiamate_dal(t) == [], chiamate_dal(t))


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
    await attendi_fine_ripristino()
    await wait(2)
    controlla('lampadina tornata spenta, ripristino finito: testo «Verde fisso» (non «In pausa»)',
              st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))
    controlla('lampadina tornata spenta, ripristino finito: verde al 60 %', colore_al('verde', 60), com_e())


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
    await attendi_fine_ripristino()
    await wait(2)
    controlla('lampadina riaccesa bianco caldo, ripristino finito: torna verde al 60 %', colore_al('verde', 60), com_e())
    controlla('testo «Verde fisso»', st(IN_CORSO) == 'Verde fisso', st(IN_CORSO))


async def caso_lampadina_che_non_risponde():
    """Black-Out della sola VMC; la lampadina non risponde dal ritorno della VMC fino a 20 s
    dopo la fine del ripristino (Wi-Fi che si ricollega): il verde arriva al tentativo dopo."""
    await segnale_acceso()
    VMC.power(False)
    await attendi_offline()
    await wait(30)
    LAMPADINA['raggiungibile'] = False
    VMC.power(True)
    await attendi_online()
    await attendi_fine_ripristino()
    t = _ora()
    await wait(20)
    LAMPADINA['raggiungibile'] = True
    await wait(12)
    controlla('lampadina di nuovo raggiungibile: verde al 60 % entro 10 s', colore_al('verde', 60), com_e())
    controlla('i tentativi dopo il ripristino sono verde 60 %', set(colori(chiamate_dal(t))) <= {('verde', 60)},
              colori(chiamate_dal(t)))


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
    controlla('nessuna lampadina scelta: la lampadina resta com\'era', com_e() == COM_ERA, com_e())
    await utente('select', 'select_option', SCELTA, option=LUCE)
    await wait(3)
    controlla('lampadina scelta: la notifica sparisce', NOTIFICA not in notifiche, list(notifiche))
    # il Profilo Inizializzazione cambia le impostazioni della VMC: la lampadina mostra quello
    # che la scheda mostra adesso (la gif in cima), con il punto alto al 60 %
    await wait(6)
    gif = gif_mostrate()
    controlla(f'lampadina scelta: la gif della scheda ({"+".join(gif)}), testo «{atteso()}», punto alto 60 %',
              st(IN_CORSO) == atteso() and confronta()[0] is True and punto_alto() == 60,
              (st(IN_CORSO), confronta(), com_e()))


async def caso_luminosita():
    await segnale_acceso()
    await utente('number', 'set_value', LUMINOSITA, value=30)
    await wait(2)
    controlla('Luminosità 30: verde al 30 %', colore_al('verde', 30), com_e())
    VMC.power(False)
    t = _ora()
    await attendi_offline()
    await wait(20)
    controlla('Luminosità 30, Black-Out: viola dal 3 % al 30 %',
              set(colori(chiamate_dal(t))) == {('viola', 30), ('viola', 3)}, sorted(set(colori(chiamate_dal(t)))))
    await utente('number', 'set_value', LUMINOSITA, value=100)
    t = _ora()
    await wait(5)
    controlla('Luminosità 100, Black-Out: viola dal 10 % al 100 %',
              set(colori(chiamate_dal(t))) == {('viola', 100), ('viola', 10)}, sorted(set(colori(chiamate_dal(t)))))


async def caso_solo_allerte():
    """«Solo Allerte»: senza allerte la lampadina resta com'era; il viola lampeggiante della VMC
    OFF-Line e del ripristino dopo il Black-Out (gif ferma_off_line) è un'allerta; finito il
    ripristino la lampadina torna com'era. Black-Out di 30 s come ``caso_black_out_solo_vmc``
    (con 20 s, nel simulatore, al ritorno ON-Line non si accende nessuna spia velocità: nessun
    ripristino da provare)."""
    await segnale_acceso(SOLO_ALLERTE)
    controlla('Solo Allerte senza allerte: «In attesa di un\'allerta»', st(IN_CORSO) == IN_ATTESA, st(IN_CORSO))
    controlla('Solo Allerte senza allerte: la lampadina resta com\'era', com_e() == COM_ERA, com_e())
    VMC.power(False)
    t = _ora()
    await attendi_offline()
    await wait(30)
    controlla('Solo Allerte, Black-Out: lampeggio viola', set(colori(chiamate_dal(t))) == {('viola', 60), ('viola', 6)},
              sorted(set(colori(chiamate_dal(t)))))
    VMC.power(True)
    await attendi_online()
    ripristino = await attendi(spie_accese, 30)
    controlla('Solo Allerte, ripristino della velocità: «Viola, lampeggio veloce» (un\'allerta)',
              ripristino and st(IN_CORSO) == 'Viola, lampeggio veloce', (spie_accese(), st(IN_CORSO)))
    await attendi_fine_ripristino()
    await wait(2)
    controlla('Solo Allerte, ripristino finito: la lampadina torna com\'era',
              com_e() == COM_ERA and st(IN_CORSO) == IN_ATTESA, (com_e(), st(IN_CORSO)))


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
              st(IN_CORSO) == 'Fuori fascia oraria' and com_e() == COM_ERA, (st(IN_CORSO), com_e()))
    await wait((inizio - dt_util.now()).total_seconds() + 2)
    controlla('all\'Ora Inizio: «Verde fisso» al 60 %', st(IN_CORSO) == 'Verde fisso' and colore_al('verde', 60),
              (st(IN_CORSO), com_e()))
    await wait((fine - dt_util.now()).total_seconds() + 2)
    controlla('all\'Ora Fine: la lampadina torna com\'era (accesa, arancio tenue)',
              com_e() == COM_ERA and st(IN_CORSO) == 'Fuori fascia oraria', (com_e(), st(IN_CORSO)))


async def campiona(durata):
    """Il confronto lampadina <-> gif ogni ``PASSO`` s per ``durata`` s: il disallineamento più
    lungo; in ``CAMPIONI`` le righe (velocità, LED, testo del Free, testo del segnale, gif,
    esito) quando cambiano."""
    misura = Misura()
    for _ in range(int(durata / PASSO)):
        esito, motivo, _attesa, _vista = misura.campiona() or (None, None, None, None)
        riga = (_ora(), st(VEL), st(LED), st(FREE), st(IN_CORSO), motivo, esito)
        if not CAMPIONI or CAMPIONI[-1][1:] != riga[1:]:
            CAMPIONI.append(riga)
        await wait(PASSO)
    if misura.fuori_da is not None:
        misura._chiudi_episodio(round(vclock._V[0] - misura.t0, 2))
    return misura.peggiore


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
    controlla(f'Free Heating: la lampadina segue sempre la gif (al massimo {SOGLIA:.0f} s fuori)',
              peggiore <= SOGLIA + 1e-9, f'peggiore {peggiore} s')


def chiamate_a(entita, t):
    """Le chiamate a ``LUCE_2`` o a ``GRUPPO`` dall'istante t, come ``CHIAMATE``."""
    return [(c[0], c[2], c[3]) for c in ALTRE if c[1] == entita and c[0] >= t]


async def caso_gruppo():
    """Il gruppo di due lampadine scelto (dalla 10.3.7): colore e ritmo vanno a ogni lampadina,
    mai al gruppo; con la VMC OFF-Line le due lampeggiano viola; la seconda lampadina spenta a
    mano resta spenta e la prima continua; finito il segnale («Solo Allerte» senza allerte) la
    prima torna com'era e la seconda resta spenta, come l'ha lasciata chi l'ha spenta."""
    from homeassistant.core import Context
    simlib.HASS.states.async_set(LUCE_2, 'on', _attributi(friendly_name='Lampadina finta 2', **DI_PRIMA))
    simlib.HASS.states.async_set(GRUPPO, 'on', _attributi(friendly_name='Gruppo finto', entity_id=list(MEMBRI_GRUPPO)))
    t = _ora()
    await segnale_acceso(lampadina=GRUPPO)
    controlla('gruppo: le due lampadine verdi al 60 %, «Verde fisso»',
              colore_al('verde', 60) and colore_al('verde', 60, LUCE_2) and st(IN_CORSO) == 'Verde fisso',
              (com_e(), com_e(LUCE_2), st(IN_CORSO)))
    VMC.power(False)
    await attendi_offline()
    t_off = _ora()
    await wait(10)
    controlla('gruppo, VMC OFF-Line: le due lampadine lampeggiano viola (60 % e 6 %)',
              set(colori(chiamate_dal(t_off))) == {('viola', 60), ('viola', 6)}
              and set(colori(chiamate_a(LUCE_2, t_off))) == {('viola', 60), ('viola', 6)},
              (sorted(set(colori(chiamate_dal(t_off)))), sorted(set(colori(chiamate_a(LUCE_2, t_off))))))
    await simlib.HASS.services.async_call('light', 'turn_off', {'entity_id': LUCE_2}, blocking=True,
                                          context=Context(user_id=simlib.UTENTE))
    t_spenta = _ora()
    await wait(10)
    controlla('seconda lampadina spenta a mano: resta spenta, la prima continua a lampeggiare viola',
              com_e(LUCE_2)[0] == 'off' and [c for c in chiamate_a(LUCE_2, t_spenta) if c[1] == 'turn_on'] == []
              and set(colori(chiamate_dal(t_spenta))) == {('viola', 60), ('viola', 6)},
              (com_e(LUCE_2), chiamate_a(LUCE_2, t_spenta)[:4], sorted(set(colori(chiamate_dal(t_spenta))))))
    VMC.power(True)
    await attendi_online()
    await attendi_fine_ripristino()
    await wait(2)
    controlla('ripristino finito: la prima verde al 60 %, la seconda ancora spenta',
              colore_al('verde', 60) and com_e(LUCE_2)[0] == 'off', (com_e(), com_e(LUCE_2), st(IN_CORSO)))
    await utente('select', 'select_option', STATI, option=SOLO_ALLERTE)
    await wait(3)
    controlla('fine del segnale: la prima torna com\'era, la seconda resta spenta',
              com_e() == COM_ERA and com_e(LUCE_2)[0] == 'off' and st(IN_CORSO) == IN_ATTESA,
              (com_e(), com_e(LUCE_2), st(IN_CORSO)))
    controlla('mai una chiamata al gruppo: ogni lampadina la sua', chiamate_a(GRUPPO, t) == [], chiamate_a(GRUPPO, t)[:4])


async def calendario(v1):
    """Il Calendario come la famiglia C di ``gen.py``: fascia 1 dal minuto 1 al minuto 5 dopo
    ``t0`` alla velocità ``v1``, fascia 2 dal minuto 6 al minuto 10; ``t0`` al secondo 1 del
    minuto dopo (come ``runner.run_scenario``). Restituisce ``t0``."""
    import datetime as dt
    import gen
    from homeassistant.util import dt as dt_util
    impostazioni, orari, _fascia_2 = gen.cal_setup(v1, 3, False)
    await azioni(impostazioni)
    adesso = vclock.vtime()
    await wait((int(adesso // 60) + 1) * 60 + 1 - adesso)
    t0 = vclock._V[0]
    for entita, minuto in ((a[1], a[2]) for a in orari):
        ora = dt.datetime.fromtimestamp(vclock.START_EPOCH[0] + t0 - 1 + 60 * minuto, dt_util.DEFAULT_TIME_ZONE)
        await simlib.svc('input_datetime', 'set_datetime', {'entity_id': entita, 'time': ora.strftime('%H:%M:00')})
    await runner.do_action(('switch', gen.CAL_SW, True))
    return t0


async def caso_comando_non_eseguito():
    """Spia «Comando non eseguito all'interno del Calendario» accesa con la VMC ON-Line (dalla
    10.3.7): la VMC risponde al Ping ma la sua velocità non si legge (``VMC.mute``), il comando di
    inizio della fascia 1 non va; Stato LED e velocità restano all'ultimo valore letto, la scheda
    mostra in cima la gif ferma_off_line e la lampadina lampeggia viola («Viola, lampeggio
    veloce»); tornata leggibile la velocità il comando si ripete, la spia si spegne e la lampadina
    segue di nuovo la gif. Tempi come lo scenario «CNE|inizio» dell'oracolo dell'audit della
    10.3.5 (``mute`` da 40 s a 140 s dopo ``t0``, inizio della fascia 1 a 60 s)."""
    await segnale_acceso()
    t0 = await calendario(2)
    await wait(t0 + 40 - vclock._V[0])
    VMC.mute = True
    accesa = await attendi(lambda: st(CNE) == 'on', 60)
    controlla('spia Comando non eseguito accesa, VMC ON-Line', accesa and st(IP) == 'ON-Line', (st(CNE), st(IP)))
    t = _ora()
    await wait(5)
    controlla('spia accesa: in cima la gif ferma_off_line, testo «Viola, lampeggio veloce»',
              gif_mostrate()[:1] == ['ferma_off_line'] and st(IN_CORSO) == 'Viola, lampeggio veloce',
              (gif_mostrate(), st(LED), st(IN_CORSO)))
    controlla('spia accesa: lampeggio viola (60 % e 6 %)',
              set(colori(chiamate_dal(t))) == {('viola', 60), ('viola', 6)}, sorted(set(colori(chiamate_dal(t)))))
    await wait(t0 + 140 - vclock._V[0])
    VMC.mute = False
    spenta = await attendi(lambda: st(CNE) == 'off', 120)
    await wait(3)
    controlla('velocità di nuovo leggibile: spia spenta, la lampadina non lampeggia più viola',
              spenta and st(IN_CORSO) != 'Viola, lampeggio veloce' and lampadina_allineata(),
              (st(CNE), st(IP), st(LED), st(IN_CORSO), com_e()))


async def scenario_con_segnale(sc):
    """Uno scenario dei 17.264 (gen.py) con il Segnale Luminoso acceso: ogni ``PASSO`` s la
    lampadina deve mostrare quello che mostra la gif della scheda (al massimo ``SOGLIA`` s
    fuori, il tempo di una chiamata)."""
    for a in sc.get('setup', []):
        await runner.do_action(a)
    await wait(sc.get('settle', 90))
    await segnale_acceso()
    t0 = vclock._V[0]
    misura = Misura()
    traccia = []         # i cambi di (velocità, LED, testo della lampadina) e gli interruttori
    eventi = sorted(sc['timeline'], key=lambda x: x[0])
    i = 0
    while vclock._V[0] - t0 < sc['end'] - 1e-9:
        while i < len(eventi) and eventi[i][0] <= vclock._V[0] - t0 + 1e-9:
            azione = eventi[i][1]
            if azione[0] in ('switch', 'script'):
                traccia.append((round(vclock._V[0] - t0), azione[0], azione[1].split('.')[-1], azione[2] if len(azione) > 2 else None))
            await runner.do_action(azione); i += 1
        adesso = (st(VEL), st(LED), st(IN_CORSO))
        if not traccia or traccia[-1][1:] != adesso:
            traccia.append((round(vclock._V[0] - t0, 2),) + adesso)
        misura.campiona()
        await wait(PASSO)
    misura.registra(f"{sc['id']}: lampadina come la gif")
    CONTROLLI.append(('traccia', True, traccia))
    # alla fine: le voci di «Allerta Monitoraggio Totale» (perché la gif è «VMC ferma con un'altra allerta»)
    voci = ['alert_monitoraggio_black_out', 'alert_monitoraggio_umidita', 'umidita_interna_status',
            'umidita_esterna_status', 'alert_monitoraggio_co2', 'alert_monitoraggio_voc', 'alert_monitoraggio_pdr',
            'alert_monitoraggio_congelamento', 'congelamento_verifica_soglia', 'alert_monitoraggio_delta',
            'delta_temp_verifica_soglia', 'alert_monitoraggio_free_heating_o_free_cooling_disabilitato',
            'alert_monitoraggio_free_heating_o_free_cooling_allert_interfaccia_avvisi',
            'alert_monitoraggio_offset_tutti_min', 'alert_monitoraggio_totale', 'temp_interna_status', 'temp_esterna_status']
    CONTROLLI.append(('allerte', True, {v: st(f'sensor.vmc_master_{v}') for v in voci}))


CASI = {k[5:]: _con_campionatore(v) for k, v in dict(globals()).items() if k.startswith('caso_')}
NASCOSTI = ('traccia', 'allerte', 'campioni')   # nel json, non nel riepilogo a schermo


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
    CHIAMATE.clear(); ALTRE.clear(); CONTROLLI.clear(); CAMPIONI.clear()
    await CASI[nome]()
    return dict(caso=nome, controlli=CONTROLLI, chiamate=CHIAMATE[-60:], altre=ALTRE[-60:], campioni=CAMPIONI)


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
    intestazioni()       # la scheda del repository provato si legge prima di avviare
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
        ris['controlli'] = [c for c in ris['controlli'] if c[0] not in NASCOSTI]  # nel json restano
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
