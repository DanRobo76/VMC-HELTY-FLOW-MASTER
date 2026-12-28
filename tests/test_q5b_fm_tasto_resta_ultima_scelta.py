"""Quattro scelte Q5b (FM, 3 casi del primo giro a quattro scelte di GitHub ancora sbagliati sul codice 80543a3): con
l'ultima scelta che è un tasto della finestra Telecomando già tolto dal viaggio, la lettura della sua velocità (il suo
arrivo vero) non lo trasforma in una scelta letta (Registro Comandi e Scelte, valore dell'ultima scelta nel ramo
«Velocità letta cambiata ... -> scelta dall'App Air Guard o dal telecomando della VMC»).

Caso ``T4|UMID|s3|a6|L3.7|press|0|44.0|card_u|1|51.1|press|1|52.2|press|0|55.3`` (gemelli con i tasti 3 e 6): App 0
a 44,0, copia della memoria Velocità 0 a 50,0 (VMC già a 0), tasto 1 a 51,1, App 1 letta a 53,0 presa per l'arrivo del
tasto (QC13 B), copia letta a 53,95, arrivo vero del tasto letto a 55,0: diventava «00001|…|lettura» e il tasto non si
vedeva più; la Velocità 0 dall'App letta a 56,0 era presa per un secondo arrivo della copia
(``arrivo_comando_gia_letto``) e si perdeva (finale 1, atteso 0).

Foglio Logiche A27 N.B. «UNA VELOCITA' SCELTA DALL'APP AIR GUARD O DAL TELECOMANDO DELLA VMC UGUALE A QUELLA DI UN
COMANDO DELL'AUTOMAZIONE MANDATO PRIMA DI UN'ALTRA SCELTA DALL'APP PUO' ESSERE PRESA PER L'ARRIVO DI QUEL COMANDO»
(QC11 = C: solo con un'altra scelta dall'App in mezzo, senza tasti); qui c'è il tasto 1 in mezzo e la Velocità 0
conta.

Il tasto resta l'ultima scelta solo se la velocità letta prima (quella che cambia ora) è stata letta per la prima volta
dopo la lettura della velocità del tasto ed è di un comando dell'automazione mandato fino a 8 s prima del tasto (la VMC
esegue in ordine: quel comando è arrivato prima del tasto, e la lettura di prima della velocità del tasto era una scelta
dall'App uguale); con la velocità di prima portata da un comando mandato dopo il tasto la lettura è una scelta nuova
(controllo dal caso ``X|CO2|s0|a2|L0.5|card_u|0|24.0|press|0|34.3|card_u|1|41.6|press|1|42.6``, giusto su 80543a3).

Le sequenze passano per il Registro nei due modi (``_sequenza``). La prova «rilievo» fallisce sul codice 80543a3 e
passa dopo; le prove «controllo» passano su tutti e due.
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .test_v10313_registro import INIZIO, SCELTA, _sequenza

I = INIZIO


async def test_rilievo_tasto_in_mezzo_dopo_il_suo_arrivo(hass: HomeAssistant, freezer) -> None:
    """Il caso in piccolo (ore meno 43 s): l'arrivo del tasto letto a 12,0 lascia il tasto come ultima scelta e la
    Velocità 0 letta a 13,0 è una scelta (80543a3: «00001|…12.0|lettura»)."""
    eventi = [("lettura", 0.0, 3), ("lettura", 1.0, 0), ("comando", 7.0, 0), ("tasto", 8.1, 1), ("lettura", 10.0, 1),
              ("lettura", 10.95, 0), ("lettura", 12.0, 1), ("lettura", 13.0, 0)]
    dopo = _sequenza(hass, freezer, eventi)
    assert dopo[-2][SCELTA].startswith("00001|") and dopo[-2][SCELTA].endswith("|scheda")
    assert dopo[-1][SCELTA] == f"00000|{I + 13.0}|lettura"


async def test_controllo_senza_tasti_in_mezzo(hass: HomeAssistant, freezer) -> None:
    """Senza tasti (comando 1 letto a 1,5, App 0 a 3,0, App 3 a 5,0) la Velocità 1 letta di nuovo a 6,0 è l'arrivo del
    comando (QC11 C), come prima."""
    eventi = [("lettura", 0.0, 0), ("comando", 1.0, 1), ("lettura", 1.5, 1), ("lettura", 3.0, 0),
              ("lettura", 5.0, 3), ("lettura", 6.0, 1)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00003|{I + 5.0}|lettura"


async def test_controllo_tasto_arrivato_poi_un_comando_dopo_il_tasto(hass: HomeAssistant, freezer) -> None:
    """Tasto 0 a 1,0 letto a 2,0 (arrivato), comando 1 a 10,0 letto a 10,95, Velocità 0 dall'App letta a 12,0: è una
    scelta nuova, con l'ora della lettura (come su 80543a3)."""
    eventi = [("lettura", 0.0, 1), ("tasto", 1.0, 0), ("lettura", 2.0, 0), ("comando", 10.0, 1), ("lettura", 10.95, 1),
              ("lettura", 12.0, 0)]
    assert _sequenza(hass, freezer, eventi)[-1][SCELTA] == f"00000|{I + 12.0}|lettura"
