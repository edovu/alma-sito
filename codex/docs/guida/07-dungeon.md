# Dungeon

Il dungeon è una spedizione di gruppo fino a **8 cacciatori**: **5 mostri** forti in fila, e alla fine **5 talismani** a testa. È il posto giusto per **livellare**: dà molta esperienza.

## Il Ticket dungeon

Per entrare serve un [Ticket dungeon](../oggetti/ticket-dungeon.md). Si trova:

- nei [Box di gilda](../spedizioni/index.md#box-di-gilda): **10%** a box, se chi lo apre è almeno al **livello 200**;
- nelle [spedizioni](../spedizioni/index.md) del Palico nei luoghi dal **livello 200**: **5%**.

## Come si parte

- Con **/dungeon apri** o il bottone **Dungeon** scegli il **ciclo**: al massimo quello in cui la Gilda ha già raggiunto il **mostro 100**.
- **Livello massimo**: il dungeon del ciclo *c* dà esperienza solo sotto il livello **50 + 50 × c**: ciclo 1 sotto il 100, ciclo 2 sotto il 150, e così via. Il ciclo 10 non ha limite.
- **Sopra quel livello** puoi partecipare lo stesso, ma con **0 esperienza** e con il danno **proporzionato al dungeon**: togli la stessa parte di vita che toglieresti in un dungeon del tuo livello. Materiali, frammenti e talismani restano quelli del ciclo.
- Nel canale dei **dungeon e della Guild War** (anche dal bottone **Dungeon** della sua bacheca) si apre una **lista d'attesa**. Chi propone il dungeon paga un ticket; **Partecipa** costa un ticket a ognuno, fino a **8** giocatori.
- Solo chi l'ha proposto avvia con **Esplora dungeon**. All'avvio la lista sparisce e non entra più nessuno.
- Se dopo **30 minuti** il dungeon non è partito, la lista si chiude e i ticket tornano a tutti.

## I mostri

- **5 mostri** a caso, uno dopo l'altro, con vita, difesa e attacco del **mostro 100** del ciclo scelto.
- Vita, difesa e attacco sono già a **+10%** al primo piano e salgono del 10% a ogni piano: **+50%** al 5°.
- Ogni mostro ha **15 minuti**: se scappa, il dungeon **fallisce** (niente talismani e i ticket non tornano).
- Se il bot si riavvia durante un dungeon (o con una lista aperta), il **Ticket dungeon torna** a ogni partecipante.
- Il dungeon fallisce anche se **tutti i partecipanti** sono fuori combattimento sul mostro in corso (chi non l'ha ancora attaccato non conta).
- Con **/dungeon resa** un partecipante propone di arrendersi: per **60 secondi** votano i partecipanti (chi propone vota sì, il voto si può cambiare). Se vincono i sì il dungeon si chiude come fallito, altrimenti continua.
- Combattono, e usano gli oggetti, **solo i partecipanti**; gli altri ricevono un avviso.
- **Segnala** su un mostro del dungeon tagga solo i partecipanti.
- Un minuto dopo la fine del dungeon (completato o fallito) il canale si svuota: resta solo la sua bacheca.
- Ogni mostro sconfitto dà a chi l'ha colpito l'**esperienza** dell'uccisione del mostro 100 del ciclo **×1,3** e i suoi **materiali** del ciclo **×0,4**, più **10 Frammenti di dungeon**.

## Modificatori

Ogni dungeon ha dei **modificatori**, scelti a caso e mostrati nella lista e sotto ogni mostro: **1** nei cicli 1-3, **2** nei 4-6, **3** nei 7-9, **4** nel 10.

| Modificatore | Effetto |
|---|---|
| Nebbia | 20% di mancare il colpo (danno 0); il mostro contrattacca comunque |
| Furia | attacco dei mostri ×1,3 |
| Veleno | ogni attacco toglie il 2% della vita massima (non scende sotto 1) |
| Fortuna | materiali con due tiri, come Benedizione |
| Deposito | +10% di sacchi |
| Nido | +10% di mostri piccoli |
| Sommerso | **10 minuti** per tutto il dungeon: scaduti, il dungeon fallisce |
| Riserva | niente consumabili |
| Torre | un **sesto mostro** più forte (vita ×1,75): esperienza ×2, i tre materiali sicuri e 20 frammenti |

## Tra un piano e l'altro

- **15%** di trovare un **sacco**: lo apre una volta ogni partecipante, finché il dungeon è in corso. Contiene **3 consumabili del Market** diversi (1-2 l'uno) tra quelli del tuo livello, tranne il Ticket esperienza, e gli **zenny** di un mostro 100 del ciclo ×0,7.
- **10%** di un **mostro piccolo** in più (uno dei mostri 1-20), forte come il primo piano (+10%): dà esperienza **×1,5** e materiali **×2**. Se scappa, il dungeon continua.
- **10%** di un **bivio**: chi ha aperto il dungeon ha 60 secondi per scegliere tra il piano normale e un piano più difficile (**+50%** invece di +10%, solo quel piano) che dà esperienza **×1,5** e 5 frammenti in più.

## Premio finale

Completato il dungeon, ogni partecipante riceve **5 [talismani](../talismani/index.md)**:

| Ciclo del dungeon | Rarità dei talismani |
|---|---|
| 1-2 | comuni |
| 3-4 | rari |
| 5-6 | epici |
| dal 7 | leggendari |

Completato il dungeon, ogni partecipante riceve anche **50 Frammenti di dungeon**.

## Mercato del dungeon

I Frammenti di dungeon si spendono al **Mercato del dungeon** (bottone nel menu Dungeon):

| Cosa | Frammenti |
|---|---|
| Talismano di rarità casuale | 50 |
| Talismano della rarità che scegli | 100 |
| Oggetto comune di un mostro (×1 o ×10) | 5 |
| Oggetto non comune di un mostro (×1 o ×10) | 15 |
| Oggetto raro di un mostro (×1 o ×10) | 25 |
| Ticket dungeon | 10 |

- I talismani arrivano fino alla rarità del tuo livello: **comuni** sotto il 150, **rari** sotto il 250, **epici** sotto il 350, poi **leggendari**.
- Gli oggetti sono quelli dei mostri già raggiunti dalla Gilda.
