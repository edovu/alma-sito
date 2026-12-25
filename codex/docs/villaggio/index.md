# Villaggio

Il villaggio è della **gilda**: i cacciatori lo fanno crescere **donando materiali**. Ci sono **7 edifici**, ognuno dal livello 0 al **10** (il Calderone fino al **5**; l'Esca conta le esche pronte, fino a 10). Stato e donazioni da `/villaggio` o dal bottone **Villaggio** della bacheca di alma-village. Apri un edificio per i valori e i materiali di ogni livello.

## Edifici

| Edificio | Cosa fa |
|---|---|
| [Capo](capo.md) | attiva i raid e decide la vita del loro mostro; nessun edificio lo supera |
| [Fabbro](fabbro.md) | più danno ai mostri dei raid |
| [Balista](balista.md) | colpisce da sola il mostro del raid: 4 colpi, uno ogni 30 minuti |
| [Miniera](miniera.md) | consegna minerali e gioielli a tutti ogni 11 mostri uccisi meno il suo livello |
| [Fattoria](fattoria.md) | consegna piante, semi, insetti e gioielli a tutti ogni 11 mostri uccisi meno il suo livello |
| [Calderone](calderone.md) | consegna materiali di mostri ogni 15 mostri uccisi meno il suo livello e permette di scambiarli |
| [Esca](esca.md) | para un raid perso; fino a 10 esche pronte |

## Come si costruisce

- Ogni livello chiede **3 materiali**: due dei mostri legati all'edificio e uno di fattoria, miniera o insetti.
- Un solo giocatore può donare al massimo **un terzo circa** di ogni materiale: per ogni livello servono **almeno 3 cacciatori**.
- **Nessun edificio supera il livello del Capo**. Si costruisce **un edificio alla volta**: pronto **2 ore** dopo l'ultima donazione.
- Un edificio costruito **non torna mai al livello 0**: un raid perso lo fa scendere al massimo fino al livello 1.
- L'**Esca** fa eccezione: costo fisso e basso, pronta subito, basta un giocatore, anche durante un'altra costruzione e qualunque sia il livello del Capo.

## Consegne di Miniera, Fattoria e Calderone

- **Fattoria** e **Miniera** consegnano ogni **11 mostri meno il loro livello** uccisi dalla Gilda (10 al livello 1, **ogni mostro** al livello 10), il **Calderone** ogni **15 meno il suo livello** (10 al livello 5). Se cadono sulla stessa uccisione arrivano in **un'unica consegna**.
- Fattoria e Miniera danno da **L+3 a L+4** pezzi di ogni oggetto (L = livello dell'edificio) e in più **1-2 gioielli** a caso tra quelli sbloccati: [suiko](../oggetti/gioiello-suiko.md) dal livello **2**, [akito](../oggetti/gioiello-akito.md) dal **4**, [lucedisol](../oggetti/gioiello-lucedisol.md) dal **6**, [scorrisangue](../oggetti/gioiello-scorrisangue.md) dall'**8**, [lapislazuli](../oggetti/gioiello-lapislazuli.md) dal **10**.
- Ogni cacciatore registrato riceve oggetti a caso tra quelli **sbloccati dal suo livello**, anche se non è presente; vanno **da soli nell'inventario**.
- Nella **Cassetta delle lettere** la consegna è una riga sola; il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto.

## Mensa ed Elezione

Dal menu `/villaggio` la Gilda può far **salire** o **scendere** la caccia di un ciclo, con il **ticket sfida del ciclo in corso** (I nel ciclo 1, II nei cicli 2-3, III nei 4-5, IV nei 6-7, VI dall'8).

- **Mensa**: ogni **5 ticket** donati, dal mostro successivo la caccia passa al **mostro 1 del ciclo sopra**, mai oltre il ciclo del record della Gilda né oltre il 10. Se la caccia finisce in un ciclo che vuole un altro tipo di ticket, i ticket donati tornano a chi li aveva dati.
- **Elezione**: dal ciclo 2, con **1 ticket** sfida del ciclo indici un voto di **15 minuti** nel canale della caccia: 🟢 per scendere di un ciclo, 🔴 per restare. Vince la maggioranza; con un pareggio o nessun voto si resta. Se passa, si riparte dal **mostro 1 del ciclo sotto**.
- Il mostro in corso tiene sempre il suo ciclo.

## Raid

Con il Capo almeno al livello 1, ogni tanto un mostro **attacca il villaggio** nel canale **alma-village**: tra le **7 e le 23** (l'ultimo parte alle 21), da **3 a 6 ore** dopo la fine del raid precedente, e solo se qualcuno ha attaccato o fatto una ricerca negli ultimi 15 minuti. Se la pausa finisce di notte, il raid parte la mattina, dopo il primo mostro ucciso.

- Il bottone **Difendi** dà un colpo a testa per raid: il danno è **1 ogni 25 livelli** (minimo 1, 20 al livello 500) più **3 per livello** del [Fabbro](fabbro.md).
- La vita del mostro è **5 volte** quella di base del [Capo](capo.md), **+10% ogni 2 livelli** del Capo; il raid dura **2 ore**.
- La [Balista](balista.md) colpisce il mostro da sola appena compare e poi ogni 30 minuti (4 colpi). Il messaggio del raid si aggiorna da solo ogni 5 minuti con il tempo rimasto; a fine raid mostra la vita finale del mostro (0 se è stato abbattuto) e resta nel canale fino al raid successivo.
- Il bottone **Segnala** (una volta per raid) chiama i cacciatori a difendere il villaggio.
- Se il mostro non viene sconfitto in tempo: **15%** che se ne vada senza danni; altrimenti, se c'è un'[esca](esca.md) pronta, la distrugge; altrimenti un edificio a caso di livello 2 o più perde un livello.

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.12.5 | Il messaggio del raid si aggiorna da solo ogni **5 minuti** (tempo rimasto) e a fine raid mostra la **vita finale** (prima restava all'ultimo aggiornamento) |
| 0.12.2 | Danno della Balista: **3 x 2^livello** (6 / 12 / 24 / 48 / 96) |
| 0.12.2 | Danno dei cacciatori: **1 ogni 25 livelli** (20 al livello 500; prima ogni 50) + **3 per livello del Fabbro** (30 al 10; prima 1) |
| 0.12.1 | **Raid**: bottone **Segnala** per chiamare i cacciatori (una volta per raid) |
| 0.12.1 | Il **Manichino** si sposta nella bacheca di **alma-village** |
| 0.12 (parte 2) | Edifici: materiali **-20%** a ogni livello |
| 0.12 (parte 2) | **Raid** in **alma-village**: **2 ore** (7-23), uno ogni **3-6 ore**, vita **x5** +10% ogni 2 livelli del Capo; il messaggio resta |
| 0.12 (parte 2) | Copia della cassetta delle lettere (Fattoria, Miniera, Palico) in **alma-village** |
| 0.11.8 | Ogni oggetto di Fattoria e Miniera arriva in quantità **livello +3 / +4** (prima +1 / +2) |
| 0.11.8 | Fattoria e Miniera consegnano anche **1-2 gioielli**: suiko dal livello **2**, akito **4**, lucedisol **6**, scorrisangue **8**, lapislazuli **10** |
| 0.11.8 | Costi per salire di livello ridotti: **−10%** al livello 1 fino a **−25%** al livello 10 |
| 0.11.6 | Le **Barriere** ora allungano il raid di **20 minuti** per livello (prima 2) |
| 0.11.6 | Nel canale del **villaggio** i messaggi si cancellano dopo **10 minuti**, tranne i primi due in alto |
| 0.10.11 | Con il Calderone puoi trasformare **10** materiali di un mostro in **5** della stessa rarità di un altro mostro, una volta ogni **3 ore**: al livello 1 dei mostri 1-20, al 2 fino al 40 e così via |
| 0.10.11 | L'**Elezione** dura **15 minuti** (prima 1 ora) |
| 0.10.11 | Le **spedizioni** portano più oggetti: comuni 2-5, non comuni 2-4, rari 1-2 |
| 0.10.10 | Nuova **Mensa**: dona i **ticket sfida** del ciclo in corso (I-V a seconda del ciclo). Ogni **5** ticket donati la caccia sale di un ciclo dal mostro successivo, ripartendo dal mostro 1. Mai oltre il record della Gilda |
| 0.10.10 | Nuova **Elezione**: con 1 ticket sfida del ciclo indici un voto per far scendere la caccia di un ciclo. Si vota per 1 ora con 🟢 (scendere) e 🔴 (restare), il pareggio resta. Se passa, dal mostro successivo si riparte dal mostro 1 del ciclo sotto |
| 0.10.8 | Ogni consegna dà da 1 a 2 materiali al livello 1 dell'edificio, e ogni livello in più alza di 1 sia il minimo che il massimo (livello 3: da 3 a 4) |
| 0.10.8 | Nella **Cassetta delle lettere** la consegna occupa una riga sola invece di un nome per giocatore. Il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto. I materiali arrivano comunque da soli nell'inventario, anche a chi non è presente |
| 0.10.4 | Costi di costruzione ridotti: -10% di materiali al livello 1, sempre di più fino a -50% al livello 10 |
| 0.10.4 | Un edificio completamente finanziato è pronto in 2 ore (prima 8) |
| 0.10.4 | Un edificio costruito non torna mai al livello 0: un raid perso può farlo scendere al massimo fino al livello 1 |
| 0.10.4 | **L'Esca** non ha più livelli: si costruiscono esche, fino a 10 pronte |
| 0.10.4 | Ogni esca costa poco e sempre uguale: 10 Seme potenza, 3 Spazzatura, 5 Giaprey: Pelle |
| 0.10.4 | Si costruisce subito, senza attesa, senza limite del 34% (basta un giocatore), anche durante il potenziamento di un altro edificio e qualunque sia il livello del Capo |
| 0.10.4 | Se un raid non viene sconfitto in tempo e c'è un'esca pronta, il mostro si avventa sull'esca: l'attacco è parato al 100% e l'esca viene distrutta. La successiva parerà il raid seguente |
| 0.10.4 | I raid possono partire dalle 7:00 alle 23:00 (prima fino alle 22:00) |
| 0.10.4 | Se la pausa fra un raid e l'altro finisce di notte, il raid parte la mattina subito dopo il primo mostro ucciso |
| 0.10.4 | Durata: 1 ora (prima 20 minuti), più 2 minuti per livello delle Barriere |
| 0.10.4 | Un raid perso ha il 15% di probabilità di andarsene senza fare danni (prima il 10%) |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
