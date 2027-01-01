# Come si gioca

Alma è un bot di caccia per Discord: la **Gilda** caccia insieme i mostri che compaiono nel canale della caccia, uno alla volta.
Ogni cacciatore sale di livello, crea armi e armature, manda il suo Palico in spedizione e aiuta a far crescere il villaggio.

## La Bacheca della Gilda

Ci sono tre bacheche fisse, con bottoni che aprono gli stessi menu dei [comandi](02-comandi.md):

- nel canale della caccia, la **Bacheca della Gilda**: 🧰 **Set**, **Spedizione**, **Posta una missione** e 🎁 **Box di gilda**, le cose che servono durante la caccia;
- nel canale **alma-village**: **Fabbro**, **Market**, **Spedizione**, 🎁 **Box di gilda**, 📋 **Codice build**, 🧰 **Set**, **Villaggio**, **Profilo**, **Miaosmith** (l'equipaggiamento del Palico, vedi [Spedizioni](../spedizioni/index.md#miaosmith)), **Gruppo** (i [Gruppi di Caccia](06-gruppi-di-caccia.md)) e **Manichino**.
- nel canale dei **dungeon e della Guild War**: 🧰 **Set**, **Spedizione** e **Dungeon** (scegli il ciclo e apri la lista d'attesa di un [dungeon](07-dungeon.md)); lì arriva anche la classifica finale della Guild War. Lì ci sono anche i **raid** e una copia della Cassetta delle lettere; il canale non viene mai ripulito.

- **Codice build**: incolla il codice **FG1** di una build fatta nella [Forgia di Gemma](/forgia/) (o usa `/build`). Per ogni pezzo Alma te lo fa indossare se lo hai; se no lo **migliora** dall'oggetto precedente che possiedi o lo **crea** al Fabbro se è un oggetto base (gemme comprese). Se per una gemma mancano quelle di grado più basso, crea prima anche quelle. I talismani casuali devono essere già tuoi. Se anche una sola cosa non si può avere, **non cambia niente**. Un pezzo vuoto nel codice lascia quello che indossi; il livello del codice non conta.
- **Set**: salva l'equipaggiamento che indossi in uno di **10 set** e richiamalo quando vuoi (anche con `/set`). Caricando un set, un pezzo che non hai più resta quello che indossi.

Sotto la bacheca c'è la **Cassetta delle lettere**: elenca chi ha il Palico tornato dalla spedizione. Il bottone **Riscatta** consegna il bottino; dopo, il tasto 🔁 **Rimanda a &lt;luogo&gt;** rimanda subito il Palico nello stesso posto. Nella Cassetta compare anche l'ultima consegna di **Miniera** e **Fattoria** (una riga sola): i materiali sono già nel tuo inventario, e il bottone 📦 **La mia consegna** ti mostra cosa hai ricevuto. Dettagli nel [Villaggio](../villaggio/index.md#consegne-di-miniera-fattoria-e-calderone).

Tutti i menu funzionano allo stesso modo: scegli da una tendina, si apre la scheda dell'oggetto con i bottoni d'azione e l'esito compare nella scheda.
In basso ci sono sempre **Indietro**, **Avanti**, **Annulla** e **Chiudi**.
Le risposte del bot sono visibili **solo a te** e si cancellano da sole: dopo **90 secondi** nel canale della caccia, dopo **10 minuti** in alma-village.

## La caccia

- I mostri compaiono **uno alla volta**, in ordine dal [mostro](../mostri/index.md) 1 al 100. Dopo il 100 parte il **ciclo** successivo, con mostri più forti, fino al ciclo 10 (che poi si ripete). Il messaggio della caccia ha come titolo il nome del mostro e sotto, in corsivo, *Ciclo X · Mostro N*.
- Sotto al mostro ci sono cinque bottoni:
    - **Attacca**: un clic è un attacco.
    - **Oggetti**: usa i [consumabili](../mercato/index.md#consumabili) comprati al Market, anche prima del primo colpo.
- Sotto gli stati del mostro compaiono anche i **Buff** di squadra del Corno da caccia (per esempio *Buff: Atk +20% · Aff +20%*).
    - **Segnala**: tagga il ruolo della caccia, una volta per mostro.
    - **Registro**: i dettagli dei tuoi attacchi su quel mostro (gli ultimi 30, dal più recente), visibili solo a te. Dopo un attacco non arriva un messaggio privato: i dettagli sono qui.
    - **Ricerca**: si attiva quando il mostro muore, **solo per chi non l'ha attaccato**. Dà l'esperienza dell'uccisione più quella di 2 colpi di stamina, zenny e qualche materiale, una volta per mostro.

### Stamina e vita

- Ogni attacco costa **1 stamina**, più 1 al primo attacco dopo aver cambiato arma. La stamina massima è **3 al livello 1**, **+1 ai livelli 31, 61 e 91** (quindi 6 dal livello 91), più l'abilità [Stamina su](../abilita/stamina-su.md). La vita dei mostri è stata ricalcolata per la nuova stamina.
- La vita è **100 + 20 per livello** (più [Vita su](../abilita/vita-su.md)).
- Dopo ogni tuo attacco il mostro **contrattacca**: il danno è il suo attacco meno la tua difesa (la somma dei pezzi d'armatura). Se all'inizio del tuo attacco il mostro è in KO, paralizzato o addormentato, non contrattacca. A 0 vita sei fuori fino al prossimo mostro.
- Vita e stamina tornano piene a ogni nuovo mostro. Durante la caccia puoi **recuperare al massimo 3 stamina** in tutto (Ripresa, nota gialla del Corno, Rifornimento). Gli attacchi gratis di [Instancabile](../abilita/instancabile.md) sono al massimo **3 per mostro** e non contano in questo limite.

### Tempo e fuga

- Il mostro resta **20 minuti**, poi scappa: il messaggio mostra il conto alla rovescia. KO e stati possono allungare il tempo.
- Se scappa, la caccia **torna indietro di qualche mostro**: da **25 a 35** posizioni, qualunque sia il mostro. Sotto il mostro 1 si torna al ciclo precedente.
- **Mostro stanco:** dopo qualche fuga di fila il mostro non scappa più e resta finché non viene ucciso. Le fughe consentite sono 2 dalle 7 alle 23, 1 dalle 23 alle 3, nessuna dalle 3 alle 7. Alle 7 del mattino il suo timer riparte: da lì può scappare anche se nessuno lo attacca.
- **Inizio del mese:** il primo giorno di ogni mese, il primo mostro che compare riporta la caccia al **ciclo 1, mostro 1**. Il record della Gilda resta.

### Uccisione

Quando il mostro muore, chi l'ha colpito riceve:

- l'**esperienza dell'uccisione**, uguale per tutti, ma al massimo il 120% dell'esperienza del tuo livello e al massimo **1 livello** per uccisione (vedi [Esperienza e livelli](../profilo/index.md#esperienza-e-livelli));
- **zenny**;
- i **materiali** del mostro: comune, non comune e raro si tirano ognuno a parte, e nei cicli alti possono uscire più volte (vedi le [probabilità per ciclo](../mostri/index.md#rarita-dei-materiali-per-ciclo)).

Esperienza, zenny e materiali arrivano a ognuno in un **messaggio privato**, con l'esperienza **davvero ottenuta** (dopo i limiti di livello). Se non arriva, premi 🎁 **Le mie ricompense** sotto il messaggio della vittoria.

A volte esce anche il **ticket mostri** del suo grado (5%: per esempio il Ticket mostri 41-60 dai mostri 41-60) o un **ticket sfida** (**25%** da ogni mostro della caccia). Se qualcuno ha rotto una [parte del mostro](03-stati-e-danni.md#parti-del-mostro), ci sono materiali o esperienza e zenny in più. Dopo circa 45 secondi compare il mostro successivo.

Ogni ciclo ha un **nome**: 1 Missioni del villaggio, 2 Gilda basso grado, 3 Missioni del Capovillaggio, 4 Gilda alto grado, 5 Gilda grado maestro, 6 Hardcore, 7 Apex, 8 Extreme, 9 Zenith, 10 Musou. Lo trovi scritto sotto il nome del mostro.

Un colpo che farebbe meno dell'1% della vita del mostro fa comunque almeno lo **0,7%**.

### Le armi

Ci sono [15 classi d'arma](../armi/index.md), ognuna con la sua combo di attacchi sullo stesso mostro. Per esempio:

| Arma | Come funziona |
|---|---|
| Spadone | cariche |
| Doppie lame (nel bot: Duals) | catene di colpi e sanguinamento |
| Martello | manda il mostro KO |
| Corno da caccia | 2 note e poi un recital, che dà un buff a tutta la squadra (attacco, critico o difesa secondo le note); il colpo del recital è il più forte |
| Lancia | perfora la difesa e riduce i colpi del mostro |
| Arco | più forte quando il mostro ha poca vita, a volte schiva il contrattacco |
| Balestra pesante | più forte più dura la caccia |

Per provare un'arma senza rischi c'è il **Manichino** (`/dummy`).

### Consumabili

I [consumabili](../mercato/index.md#consumabili) si usano dal bottone **Oggetti**, solo **dopo aver attaccato** quel mostro e se sei ancora in piedi. Valgono solo per quel mostro.
I buff dello stesso tipo non si sommano (conta il più forte); riusarne uno ne rinnova la durata.

## Le missioni

Con un **ticket mostri** posti una **missione**: compare il **Bersaglio missione**, un mostro a tua scelta del suo grado, **accanto alla caccia normale**, e chiunque può attaccarlo con le solite regole. I ticket sono cinque: **Ticket mostri 1-20**, **21-40**, **41-60**, **61-80** e **81-100**.

Dal bottone 🎟️ **Posta una missione** della Bacheca: scegli il ticket, poi il mostro (compaiono solo quelli già raggiunti dalla Gilda, con scritto *fino al ciclo N*), poi **Posta** per il ciclo più alto o **Scegli ciclo**. Con il comando: `/missione` con le opzioni **ticket**, **mostro** (il numero del mostro), **ciclo** e **tipo**.

- Scappa dopo **15 minuti** e dà **solo materiali, ×1,5** (niente esperienza né zenny). Il materiale comune esce come nella caccia; non comuni e rari hanno probabilità proprie (oltre il 100% il materiale è sicuro e il resto è la probabilità di 2 pezzi in più; le quantità non cambiano):

    | Ciclo | Comune | Non comune | Raro |
    |---|---|---|---|
    | 1 | 100% | – | – |
    | 2 | 120% | 30% | – |
    | 3 | 140% | 60% | – |
    | 4 | 160% | 90% | – |
    | 5 | 180% | 120% | 5% |
    | 6 | 200% | 150% | 15% |
    | 7 | 200% | 180% | 30% |
    | 8 | 200% | 200% | 45% |
    | 9 | 200% | 200% | 60% |
    | 10 | 200% | 200% | 75% |

- **Chi posta la missione** riceve i materiali anche se non riesce ad attaccare.
- Dopo la sconfitta, per **60 secondi** il bottone 🧺 **Raccogli!** dà una volta gli stessi materiali anche a chi non ha combattuto, come la Ricerca.
- Non sposta mai la caccia della Gilda.
- Quando viene sconfitto o scappa, dopo **5 minuti** i suoi messaggi spariscono dal canale (il mostro, la sconfitta o fuga, i materiali, la chiamata a raccolta), così non coprono la caccia della Gilda.
- Il ciclo si sceglie da 1 fino al record della Gilda per quel mostro: su un mostro mai raggiunto non si posta una missione. Per esempio, con il record al mostro 10 del ciclo 2, il mostro 10 si sceglie fino al ciclo 2 e il mostro 11 solo al ciclo 1.
- Una missione alla volta; ogni giocatore può postarne **una ogni 10 minuti**.

### Cacciatona e Taglia

Ci sono altri due tipi di missione, con le stesse regole (durata, ciclo) e **la stessa attesa**: una missione ogni 10 minuti, di qualsiasi tipo. In tutti e due il mostro ha **+35% di vita**; difesa e attacco restano i suoi. Si scelgono dal pannello **Posta una missione**, dopo il mostro, o con l'opzione **tipo** di `/missione`.

| Tipo | Costo | Cosa dà |
|---|---|---|
| 🎟️ **Missione** | 1 ticket | materiali ×1,5 |
| 🏹 **Cacciatona** | **10 ticket** uguali | materiali **×2,5** e **+25 punti** alla probabilità di ogni materiale che a quel ciclo può già uscire (un – della tabella resta –); **zenny ×2** di un'uccisione a chi ha colpito il mostro |
| 💰 **Taglia** | **3 ticket** uguali | **zenny ×5** di un'uccisione, solo a chi ha colpito il mostro; nessun materiale, niente esperienza e niente **Raccogli!** |

Sugli zenny valgono la testa rotta, [Avidità](../abilita/avidita.md) e la Taverna, come nella caccia. Chi posta una Taglia senza colpire il mostro non prende nulla; chi posta una Cacciatona senza colpirlo riceve solo i materiali.

I ticket mostri si ottengono uccidendo i mostri della caccia (10%), aprendo i [Box di gilda](../spedizioni/index.md#box-di-gilda), che danno 2 ticket del loro grado (il leggendario 3), o al [Market](../mercato/index.md#ticket-mostri). I **vecchi ticket di un solo mostro** servono ancora per una missione su quel mostro, ma non si trovano più: al 🛒 Market il bottone 🔄 **Converti ticket** li cambia gratis, uno per uno, nel ticket del loro grado (Teostra, il mostro 55, diventa un Ticket mostri 41-60). Nello stesso pannello **Posta una missione** c'è il bottone 🎁 **Apri box** (col numero di box che hai), dove scegli il box, vedi cosa contiene e la probabilità di un talismano, e lo apri.

## Il sacco abbandonato

Ogni tanto (mai da mezzanotte alle 9) compare un **sacco** con il disegno di un mostro. Il bottone **Sbircia!** si può usare una volta a testa, finché restano oggetti:
dà zenny e oggetti (materiali, piante, minerali) e il **15%** di un [Box di gilda](../spedizioni/index.md#box-di-gilda) e il **15%** di un **ticket sfida** adatti al tuo livello. Il sacco sparisce quando è vuoto o dopo qualche minuto.

## Le spedizioni

Il tuo **Palico** può andare in [spedizione](../spedizioni/index.md) per raccogliere materiali mentre cacci: vedi la pagina delle spedizioni per come funziona.

## Il villaggio

Il [villaggio](../villaggio/index.md) è di tutta la Gilda: si fa crescere donando materiali e va difeso dai raid.
