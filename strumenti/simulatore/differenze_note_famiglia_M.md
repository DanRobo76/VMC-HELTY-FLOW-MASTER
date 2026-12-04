# Differenze note della famiglia M (package contro versione nativa)

Il giro della famiglia M (131 scenari di `gen_mancanti.py` più la riga `__avvio__`) con il package
YAML sul lato A (`varianti.identica`) e l'integrazione nativa della fase 4 sul lato B
(`varianti.nativa4`):

    VMC_RADICE=<repository> python differenziale.py <uscita> '^M\|' 0 1 \
        --variante varianti.nativa4 --coda 60 \
        --mappa <repository>/tests/nativa/motore/aiutanti_fase1.csv

Esito atteso dalla 10.3.7: **132 in comune, 52 identici, 80 diversi**: 73 `[ordine]`, 6 `[C]`, 1
`[F, I, S]`. Dalla 10.3.0 alla 10.3.6 erano 77 diversi (70 `[ordine]`, 6 `[C]`, 1 `[F, I, S]`): nel
corpo della PR #62 (10.3.1) «ordine allo stesso istante, campo Cambia IP, nome del popup».
Con `confronta.py --ordine-esterno` (le voci interne del motore confrontate per entità) restano 7
diversi, gli stessi nella 10.3.6 e nella 10.3.7: i 6 `[C]` e l'avvio.

Qualsiasi altra differenza è nuova e va spiegata.

## 1. Avvio (`__avvio__`, `[F, I, S]`)

Tre entità hanno attributi diversi nello stato dopo il setup (`I`), nello stato al fork (`F`) e,
per la versione, nel primo cambio di stato (`S` a 0,05 s, quando legge la versione):

| Entità | Package (A) | Nativa (B) |
|---|---|---|
| `sensor.vmc_master_versione_corrente` | friendly_name «Package Ver.» | friendly_name «Versione» |
| `binary_sensor.vmc_master_popup_versione_corrente_vs_repository` | friendly_name «PopUp Notifica Aggiornamento Package» | friendly_name «PopUp Notifica Aggiornamento» |
| `sensor.vmc_master_entita_escluse_recorder` | attributo `options` con 4 voci in più (428 nella 10.3.7) | 424 voci |

Le 4 voci in più sono le entità del campo «Cambia IP VMC», che la versione nativa non ha dalla
b46: `automation.vmc_master_cambio_ip_vmc_riavvio_di_h_a`, `sensor.vmc_master_verifica_ip_inserito`,
`input_text.vmc_master_ip_insert`, `input_text.vmc_master_ip_insert_esito`.

## 2. Campo «Cambia IP VMC» (`[C]`, 6 scenari)

Chiamate che ci sono solo sul lato A: dalla b46 la versione nativa non ha il campo e gli scenari
`IP` provano solo il package.

| Scenario | Chiamate solo nel package |
|---|---|
| `M\|IP\|ALTRO_DISPOSITIVO` | `vmc_master.verifica_ip` |
| `M\|IP\|NOME_DIVERSO` | `vmc_master.verifica_ip` |
| `M\|IP\|NON_RISPONDE` | `vmc_master.verifica_ip` |
| `M\|IP\|CODA` | 2 `vmc_master.verifica_ip`, `shell_command.vmc_master_rimuovi_caratteri_di_ritorno`, `shell_command.vmc_master_aggiorna_indirizzo_ip`, `homeassistant.restart` |
| `M\|IP\|OK` | `vmc_master.verifica_ip`, `shell_command.vmc_master_rimuovi_caratteri_di_ritorno`, `shell_command.vmc_master_aggiorna_indirizzo_ip`, `homeassistant.restart` |
| `M\|IP\|OK_OFFLINE` | come `M\|IP\|OK` |

## 3. Ordine allo stesso istante (`[ordine]`, 73 scenari)

Le voci sono le stesse sui due lati, cambia solo l'ordine allo stesso istante: gli stati delle
logiche del motore (`automation.*`, attributo `current`) e le scritture dei valori interni (`MS`)
non passano dal bus e arrivano prima degli eventi che Home Assistant tiene ancora in coda (per
esempio la scrittura senza cambio `R` dell'interruttore di una finestra). Con `--ordine-esterno`
non restano.

- `AUD` (25): `BO|-`, `CO2|-`, `CO2|CATEGORIA`, `CO2|FUORI`, `CO2|NOTTE`, `CO2|NOTTE_FUORI`,
  `CO2|SPENTO`, `CO2|VOLUME`, `CONGP|-`, `CONG|-`, `DELTAP|-`, `DELTA|-`, `FREEC|-`, `FREEH|-`,
  `PDR|-`, `UMIDA|-`, `UMIDS|-`, `VEL|-`, `VEL|CATEGORIA`, `VEL|FUORI`, `VEL|NOTTE`,
  `VEL|NOTTE_FUORI`, `VEL|SPENTO`, `VEL|VOLUME`, `VOC|-`;
- `FIN` (2): `TEMPI`, `TIMER`;
- `NOT` (13): `ERR_CO2`, `ERR_TE`, `ERR_TE|SENZA_TELEFONO`, `ERR_TI`, `ERR_UE`, `ERR_UI`, `FILTRO`,
  `MEDIA_PLAYER`, `MEDIA_PLAYER|SENZA_TELEFONO`, `TELEFONO_TOLTO`, `VEL`, `VEL|NOTIFICA_SPENTA`,
  `VEL|SERVIZIO_MANCANTE`;
- `PRO` (2): `profilo_inizializzazione|0`, `profilo_inizializzazione|2`;
- `RIE` (14): `BO`, `CO2`, `CO2_DURANTE`, `CONG`, `CONGP`, `DELTA`, `DELTAP`, `FREEH`, `NONE`, `PDR`,
  `SENZA_RIEPILOGO`, `SPENTO`, `UMIDA`, `VOC`;
- `UI` (16): `opzione_finestra_audio`, `opzioni_avvisi`, `opzioni_calendario`,
  `opzioni_calendario_main`, `opzioni_elementi_chimici`, `opzioni_free_heating_o_free_cooling`,
  `opzioni_interruttore_calendario`, `opzioni_interruttore_monitoraggio_sensori_extra`,
  `opzioni_interruttore_offset_sensori`, `opzioni_interruttore_sensori_vmc_interni`,
  `opzioni_lettura_sensori`, `opzioni_monitoraggio_sensori`, `opzioni_offset_sensori`,
  `opzioni_punto_di_rugiada`, `opzioni_scelta_sensori`, `opzioni_vmc`;
- `VAR` (1): `SENSORI`.

Dalla 10.3.7 sono 3 in più, della stessa classe: `M|PRO|profilo_inizializzazione|0`,
`M|PRO|profilo_inizializzazione|2` e `M|UI|opzioni_offset_sensori`. Aprendo la finestra Opzioni il
motore scrive le ultime aperture della finestra (valore interno nuovo,
`input_text.vmc_master_ultime_aperture_finestra_opzioni` di oggi) prima della `R` dell'interruttore
della finestra, che Home Assistant consegna dopo. In `M|FIN|TEMPI` la prima differenza è ora la
stessa, all'apertura di Opzioni (t = 10 s), invece di t = 15 s.

## Valori casuali

Dalla 10.3.7 lo stato delle ultime aperture della finestra Opzioni è fatto degli id dei contesti
delle ultime corse, casuali e diversi sui due lati: la traccia li scrive come numeri nell'ordine in
cui compaiono (`tracce.Traccia.valore`, «#0 #1 ...»), così il confronto vede se le corse sono le
stesse.
