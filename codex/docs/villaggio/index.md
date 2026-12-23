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

- **Fattoria** e **Miniera** consegnano ogni **11 mostri meno il loro livello** uccisi dalla Gilda (10 al livello 1, **ogni mostro** al livello 10), il **Calderone** ogni **15 meno il suo livello** (10 al livello 5). Se cadono sulla stessa uccisione arrivano in **un'unica consegna** (dalla 0.11.8; prima ogni 11, 22 e 33).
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

- Il bottone **Difendi** dà un colpo a testa per raid: il danno è **1 ogni 25 livelli** (minimo 1, 20 al livello 500) più **3 per livello** del [Fabbro](fabbro.md) (dalla 0.12.2; prima 1 ogni 50 livelli più 1 per livello).
- La vita del mostro è **5 volte** quella di base del [Capo](capo.md), **+10% ogni 2 livelli** del Capo; il raid dura **2 ore** (dalla 0.12; prima 1 ora più 20 minuti per livello delle Barriere, ogni 5-8 ore).
- La [Balista](balista.md) colpisce il mostro da sola appena compare e poi ogni 30 minuti (4 colpi). Il messaggio del raid si aggiorna da solo ogni 5 minuti con il tempo rimasto (dalla 0.12.5); a fine raid mostra la vita finale del mostro (0 se è stato abbattuto) e resta nel canale fino al raid successivo.
- Il bottone **Segnala** (dalla 0.12.1, una volta per raid) chiama i cacciatori a difendere il villaggio.
- Se il mostro non viene sconfitto in tempo: **15%** che se ne vada senza danni; altrimenti, se c'è un'[esca](esca.md) pronta, la distrugge; altrimenti un edificio a caso di livello 2 o più perde un livello.

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
