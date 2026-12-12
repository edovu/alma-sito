# Profilo del cacciatore

Il profilo si apre con `/profilo` (o con il bottone **Profilo** della Bacheca della Gilda); con `/profilo utente` vedi quello di un altro cacciatore.
Dal profilo, il bottone **Gestisci equipaggiamento** apre il menu per cambiare arma, armatura, talismano e gemme.

## Cosa mostra

| Sezione | Contenuto |
|---|---|
| Titolo | il titolo scelto con `/titolo` (si sbloccano con gli [achievement](../achievement/index.md)) |
| :material-medal: Cacciatore | livello e posizione in classifica, punti esperienza (PE) attuali e quelli per il livello successivo, zenny, nome del Palico |
| :material-sword-cross: Combattimento | attacco del livello, affinità, moltiplicatore del critico, vita, stamina e difesa |
| :material-chart-bar: Statistiche | mostri uccisi, ciclo più alto raggiunto, attacchi, critici, ricerche, sacchi saccheggiati, spedizioni, materiali donati al villaggio |
| Equipaggiamento | arma, armatura e talismano indossati, con le gemme incastonate |
| :material-star-four-points: Abilità attive | tutte le [abilità](../abilita/index.md) con il loro livello, sommando armatura, gemme, talismano e arma |

## Le statistiche del cacciatore

| Statistica | Da cosa dipende |
|---|---|
| **Attacco** | dal livello (vedi la [tabella dei livelli](livelli.md)); in caccia si moltiplica per l'[arma](../armi/index.md) e per le abilità d'attacco |
| **Affinità** | probabilità di colpo critico: affinità dell'arma più abilità come [Occhio critico](../abilita/occhio-critico.md) |
| **Critico** | quanto vale un colpo critico: ×1,2 con le armi base, di più con le armi che hanno un critico migliore e con [Bonus critico](../abilita/bonus-critico.md); con affinità negativa i colpi "critici" diventano più deboli |
| **Vita** | 100 + 20 × livello, aumentata da [Vita su](../abilita/vita-su.md) |
| **Stamina** | il numero di attacchi per ogni mostro: 3 al livello 1, poi sale fino a 20 al livello 500; aumentata da [Stamina su](../abilita/stamina-su.md) (sempre almeno +1) |
| **Difesa** | la somma della difesa dei pezzi di [armatura](../armature/index.md), aumentata da [Difesa su](../abilita/difesa-su.md); si sottrae all'attacco del mostro quando contrattacca |

Ogni attacco costa 1 stamina, qualunque sia l'arma; il primo attacco con un'arma diversa dalla precedente costa 1 stamina in più.
[Instancabile](../abilita/instancabile.md) può non consumarla, [Ripresa](../abilita/ripresa.md) può restituirne 1 e [Tutto per tutto](../abilita/tutto-per-tutto.md) la consuma tutta in un solo colpo.

## Esperienza e livelli

- **In caccia**, ogni colpo dà esperienza in base al **tuo attacco** e all'**attacco dell'arma**: classe dell'arma, abilità e critici non contano, così a pari livello e arma ogni classe dà la stessa esperienza.
- **Quando il mostro muore**, tutti quelli che l'hanno colpito ricevono l'esperienza dell'uccisione, la stessa per tutti. Se qualcuno ha rotto la [testa](../guida/03-stati-e-danni.md#parti-del-mostro), il bonus si aggiunge dopo.
- **Limite per chi è molto sotto il livello del mostro:** l'esperienza dell'uccisione è al massimo quella di un mostro adatto al tuo livello **+20%** (e almeno 30 punti). Prende tutto chi è almeno a circa l'**83%** del livello consigliato del mostro (lo trovi nella sua pagina); per esempio, sul mostro 50 un livello 3 prende 72 punti invece di 1.593, un livello 10 ne prende 275, un livello 35 tutti i 1.593. Vale solo per i mostri della caccia; il messaggio di vittoria mostra l'esperienza piena e avvisa se qualcuno ne ha presa meno.
- Il bottone **Ricerca**, al posto dell'attacco, dà l'esperienza dell'uccisione (con lo stesso limite) più quella di 2 colpi di stamina.
- [Saggezza](../abilita/saggezza.md) aumenta l'esperienza guadagnata.
- Il livello massimo è 500.

Alcune tappe (tutti i livelli nella [tabella dei livelli](livelli.md)):


| Livello | PE totali | Attacco base | Vita | Stamina |
|---|---|---|---|---|
| 1 | 0 | 11 | 120 | 3 |
| 2 | 164 | 11 | 140 | 3 |
| 3 | 297 | 12 | 160 | 3 |
| 5 | 686 | 13 | 200 | 3 |
| 10 | 3.065 | 16 | 300 | 3 |
| 20 | 14.722 | 24 | 500 | 3 |
| 30 | 37.590 | 32 | 700 | 3 |
| 40 | 77.069 | 41 | 900 | 4 |
| 50 | 128.581 | 51 | 1.100 | 4 |
| 75 | 354.114 | 80 | 1.600 | 5 |
| 100 | 744.306 | 115 | 2.100 | 6 |
| 150 | 2.209.480 | 201 | 3.100 | 8 |
| 200 | 5.114.700 | 310 | 4.100 | 9 |
| 250 | 10.321.431 | 441 | 5.100 | 11 |
| 300 | 21.214.243 | 649 | 6.100 | 13 |
| 350 | 92.325.745 | 1.094 | 7.100 | 14 |
| 400 | 371.049.764 | 1.953 | 8.100 | 16 |
| 450 | 1.053.821.181 | 3.404 | 9.100 | 18 |
| 500 | 3.955.355.036 | 5.819 | 10.100 | 20 |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
