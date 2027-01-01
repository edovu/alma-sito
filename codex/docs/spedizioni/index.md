# Spedizioni

Il tuo **Palico** va in spedizione a raccogliere materiali mentre tu cacci. Ogni luogo si sblocca a un livello del cacciatore: apri un luogo per vedere cosa si trova e con quale probabilità.

## Luoghi

| Luogo | Si sblocca al livello | Box di gilda (probabilità a viaggio) |
|---|---|---|
| [Foresta e Colline](foresta-e-colline.md) | 1 | [Box di gilda bronzo](../oggetti/box-di-gilda-bronzo.md) (25%) |
| [Palude](palude.md) | 10 | [Box di gilda bronzo](../oggetti/box-di-gilda-bronzo.md) (25%) |
| [Deserto](deserto.md) | 35 | [Box di gilda argento](../oggetti/box-di-gilda-argento.md) (25%) |
| [Giungla](giungla.md) | 60 | [Box di gilda argento](../oggetti/box-di-gilda-argento.md) (25%) |
| [Picchi innevati](picchi-innevati.md) | 90 | [Box di gilda oro](../oggetti/box-di-gilda-oro.md) (25%) |
| [Vulcano](vulcano.md) | 120 | [Box di gilda oro](../oggetti/box-di-gilda-oro.md) (25%) |
| [Torre antica](torre-antica.md) | 150 | [Box di gilda platino](../oggetti/box-di-gilda-platino.md) (25%) |
| [Crepaccio del drago](crepaccio-del-drago.md) | 180 | [Box di gilda diamante](../oggetti/box-di-gilda-diamante.md) (25%) |
| [Foresta antica](foresta-antica.md) | 200 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Caverna di cristallo](caverna-di-cristallo.md) | 240 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Santuario celeste](santuario-celeste.md) | 280 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Faglia di brace](faglia-di-brace.md) | 310 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Lago di ossidiana](lago-di-ossidiana.md) | 350 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Abisso cristallino](abisso-cristallino.md) | 390 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Cima dell'aurora](cima-dell-aurora.md) | 440 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |
| [Giardino eterno](giardino-eterno.md) | 490 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (25%) |

## Come funziona

- Il Palico si manda con `/spedizione` o dal bottone **Spedizione** della Bacheca, e sta via **20 minuti**.
- **Spedizione notturna**: il Palico sta via **8 ore** e il bottino si tira **5 volte** (6 col [Visore notturno](#miaosmith); 6 ore invece di 8 con i [Ninja Tabi](#miaosmith)). Comoda per la notte o quando non giochi.
- **Un viaggio alla volta**: prima di ripartire va riscattato il bottino. Puoi richiamarlo durante il viaggio, ma il viaggio va perso.
- Al ritorno il tuo nome compare nella **Cassetta delle lettere** sotto la Bacheca (ce n'è una copia anche in **alma-village**): **Riscatta** (lì o nel menu Spedizione) consegna il bottino.
- Ogni oggetto del luogo si tira **a parte** con la sua probabilità: da un viaggio tornano più oggetti, in quantità variabili.
- Il Palico **non torna mai senza materiali**: se non ha trovato niente, porta l'oggetto più comune del luogo.
- Quando trova un **Box di gilda**, ne porta **1** (94%), **2** (5%) o **3** (1%).
- **Bonus del livello:** ogni 50 livelli del cacciatore ogni oggetto trovato è **+2** (livello 150: +6), contando il livello al ritiro. I Box di gilda non hanno bonus.
- Puoi dare un nome al Palico con `/rinomina`.
- Il Palico può avere un equipaggiamento suo, dal **Miaosmith**: vedi [sotto](#miaosmith).

## Box di gilda

Si aprono con `/apri box` o con il bottone 🎁 **Box di gilda** della Bacheca. Ogni box dà **2 ticket mostri** del suo gruppo (il leggendario **3**), **2 oggetti comuni e 1 non comune** a caso tra quelli delle spedizioni dove si trova (solo dei luoghi che hai già sbloccato con il tuo livello), e a volte un [talismano casuale](../talismani/index.md#dai-box-di-gilda). Dal **livello 200** ogni box ha anche il **10%** di un [Ticket dungeon](../oggetti/ticket-dungeon.md) (vedi [Dungeon](../guida/07-dungeon.md)). I box non si vendono.

Ogni box ha anche il **25%** di contenere **zenny**: da **1 a 3 volte** quelli di un'uccisione del mostro più forte del suo grado, al ciclo adatto al livello di chi lo apre. Più sali di livello, più zenny trovi.

Anche chi colpisce un mostro della caccia che viene ucciso (non dalle missioni) può trovare un box, in base al **proprio livello**: si tira per ogni box che il tuo Palico può già trovare, uno per uno. Il più alto sbloccato esce all'**1%**, quello prima al **2%**, gli altri al **3%**.

| Dal livello | Box possibili dalla caccia |
|---|---|
| 1 | bronzo 1% |
| 35 | argento 1%, bronzo 2% |
| 90 | oro 1%, argento 2%, bronzo 3% |
| 150 | platino 1%, oro 2%, argento e bronzo 3% |
| 180 | diamante 1%, platino 2%, oro, argento e bronzo 3% |
| 200 | leggendario 1%, diamante 2%, gli altri 3% |

La probabilità di box dei luoghi è il **25%** a viaggio, e anche un [sacco abbandonato](../guida/01-come-si-gioca.md) può dare un box (15%).

## Miaosmith

Nel menu **Spedizione** (o dal bottone **Miaosmith** della bacheca di alma-village), il Palico indossa un **elmo** e una **cotta**. C'è anche un terzo posto, i **piedi**, per i Ninja Tabi. Ci sono **7 set** e ogni pezzo dà **1 punto** dell'abilità del suo set:

- **Arboricolo**, **Scavatore**, **Gioielliere**, **Razziatore**: per ogni punto, i ritrovamenti del loro tipo pesano **+150%**. La probabilità totale del luogo resta la stessa: gli altri ritrovamenti diventano un po' meno probabili.
- **Velocista**: ogni punto toglie **5 minuti** alla spedizione (mai sotto i 5 minuti).
- **Visore notturno**: un set di **un solo pezzo**, l'elmo. Le spedizioni notturne tirano il bottino **6 volte** invece di 5; è **+1 al massimo**, anche aggiungendo la sua gemma del gatto.
- **Ninja Tabi**: un set di **un solo pezzo**, ai **piedi**, che si indossa insieme a elmo e cotta (anche col Visore notturno). La spedizione notturna dura **6 ore** invece di 8; vale **una volta sola**, anche aggiungendo la sua gemma del gatto.

Ogni pezzo ha **2 slot** per le **gemme del gatto**: ogni gemma vale 1 punto della sua abilità, ma dalle gemme il Palico prende **al massimo 1 punto** per abilità. Una gemma del gatto si ottiene **sciogliendo** un pezzo (8 materiali rari di 3 mostri tra l'1 e il 30, per il Visore notturno dei mostri 31-33, per i Ninja Tabi dei mostri 34-36, e 20.000 zenny); le gemme incastonate tornano nell'inventario. Un solo esemplare per pezzo.

| Pezzo | Effetto (per punto) | Materiali | Zenny | Sciolto dà |
|---|---|---|---|---|
| Elmo Arboricolo | piante e insetti +150% | [Erba lunare](../oggetti/erba-lunare.md) ×60<br>[Fungo dorato](../oggetti/fungo-dorato.md) ×60<br>[Insetto drago](../oggetti/insetto-drago.md) ×30 | 60.000 | [Gemma del gatto Arboricolo](../oggetti/gemma-del-gatto-arboricolo.md) |
| Cotta Arboricolo | piante e insetti +150% | [Tarassaco prismatico](../oggetti/tarassaco-prismatico.md) ×80<br>[Foglia di cristallo](../oggetti/foglia-di-cristallo.md) ×80<br>[Insetto drago](../oggetti/insetto-drago.md) ×40 | 90.000 | [Gemma del gatto Arboricolo](../oggetti/gemma-del-gatto-arboricolo.md) |
| Elmo Scavatore | minerali +150% | [Minerale di meldspar](../oggetti/minerale-di-meldspar.md) ×60<br>[Minerale di fucium](../oggetti/minerale-di-fucium.md) ×60<br>[Minerale di carbalite](../oggetti/minerale-di-carbalite.md) ×30 | 60.000 | [Gemma del gatto Scavatore](../oggetti/gemma-del-gatto-scavatore.md) |
| Cotta Scavatore | minerali +150% | [Minerale di eltalite](../oggetti/minerale-di-eltalite.md) ×80<br>[Cristallo puro](../oggetti/cristallo-puro.md) ×80<br>[Minerale di carbalite](../oggetti/minerale-di-carbalite.md) ×40 | 90.000 | [Gemma del gatto Scavatore](../oggetti/gemma-del-gatto-scavatore.md) |
| Elmo Gioielliere | gioielli +150% | [Gioiello scorrisangue](../oggetti/gioiello-scorrisangue.md) ×30<br>[Gioiello lapislazuli](../oggetti/gioiello-lapislazuli.md) ×30 | 60.000 | [Gemma del gatto Gioielliere](../oggetti/gemma-del-gatto-gioielliere.md) |
| Cotta Gioielliere | gioielli +150% | [Gioiello scorrisangue](../oggetti/gioiello-scorrisangue.md) ×40<br>[Gioiello lapislazuli](../oggetti/gioiello-lapislazuli.md) ×40 | 90.000 | [Gemma del gatto Gioielliere](../oggetti/gemma-del-gatto-gioielliere.md) |
| Elmo Razziatore | Box di gilda +150% | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) ×4 | 60.000 | [Gemma del gatto Razziatore](../oggetti/gemma-del-gatto-razziatore.md) |
| Cotta Razziatore | Box di gilda +150% | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) ×6 | 90.000 | [Gemma del gatto Razziatore](../oggetti/gemma-del-gatto-razziatore.md) |
| Elmo Velocista | spedizioni −5 minuti | [Erba lunare](../oggetti/erba-lunare.md) ×40<br>[Minerale di meldspar](../oggetti/minerale-di-meldspar.md) ×40<br>[Insetto drago](../oggetti/insetto-drago.md) ×20<br>[Gioiello scorrisangue](../oggetti/gioiello-scorrisangue.md) ×15<br>[Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) ×2 | 60.000 | [Gemma del gatto Velocista](../oggetti/gemma-del-gatto-velocista.md) |
| Cotta Velocista | spedizioni −5 minuti | [Fungo dorato](../oggetti/fungo-dorato.md) ×50<br>[Minerale di fucium](../oggetti/minerale-di-fucium.md) ×50<br>[Insetto drago](../oggetti/insetto-drago.md) ×25<br>[Gioiello lapislazuli](../oggetti/gioiello-lapislazuli.md) ×20<br>[Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) ×3 | 90.000 | [Gemma del gatto Velocista](../oggetti/gemma-del-gatto-velocista.md) |
| Visore notturno | spedizioni notturne: bottino ×6 invece di ×5 | [Erba lunare](../oggetti/erba-lunare.md) ×60<br>[Cristallo puro](../oggetti/cristallo-puro.md) ×60<br>[Minerale di eltalite](../oggetti/minerale-di-eltalite.md) ×30 | 60.000 | [Gemma del gatto Visore notturno](../oggetti/gemma-del-gatto-visore-notturno.md) |
| Ninja Tabi | spedizione notturna di 6 ore invece di 8 | [Tarassaco prismatico](../oggetti/tarassaco-prismatico.md) ×60<br>[Minerale di meldspar](../oggetti/minerale-di-meldspar.md) ×60<br>[Insetto drago](../oggetti/insetto-drago.md) ×30 | 60.000 | [Gemma del gatto Ninja Tabi](../oggetti/gemma-del-gatto-ninja-tabi.md) |

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.14.1 | "Tornerà tra…" ora mostra la durata **vera** della spedizione, con **Velocista**, **Ninja Tabi** e **Taverna** (prima diceva sempre 20 minuti) |
| 0.12.4 | Nuovo set del Palico: **Ninja Tabi** (ai piedi, si indossano insieme a elmo e cotta): la spedizione notturna dura **6 ore** invece di 8 |
| 0.12.4 | Si creano con Tarassaco prismatico, Minerale di meldspar e Insetto drago; sciogliendoli si ottiene la **Gemma del gatto Ninja Tabi** |
| 0.12.2 | Nuovo set del Palico: **Visore notturno** (solo elmo): le spedizioni notturne danno il bottino **x6** invece di x5 |
| 0.12.2 | Si crea con Erba lunare, Cristallo puro e Minerale di eltalite; sciogliendolo si ottiene la **Gemma del gatto Visore notturno** |
| 0.12.1 | Simboli diversi: 🟢 indossato · 🔵 creato |
| 0.12 (parte 2) | Nel menu **Spedizione**: elmo e cotta per il Palico |
| 0.12 (parte 2) | **Arboricolo** piante e insetti, **Scavatore** minerali, **Gioielliere** gioielli, **Razziatore** box: **+150%** per pezzo |
| 0.12 (parte 2) | **Velocista**: spedizione **-5 minuti** per pezzo |
| 0.12 (parte 2) | Materiali dei luoghi **200-300**; 2 slot per le **gemme del gatto**, che si ottengono sciogliendo un pezzo (materiali rari dei mostri 1-30), al massimo **1 punto** per abilità |
| 0.10.8 | Gli oggetti rari delle spedizioni escono più spesso: 20% invece di 8% (per esempio i gioielli) |
| 0.10.5 | **Bonus del livello**: ogni 50 livelli del giocatore ogni oggetto trovato è +2 (livello 150: +6). Conta il livello quando si ritira la spedizione, i box di gilda sono esclusi |
| 0.10.4 | I Palico trovano più spesso gli oggetti non comuni: 40% invece del 35% |
| 0.10.3 | Dopo aver riscattato il bottino del Palico c'è il tasto 🔁 **Rimanda a &lt;luogo&gt;**: lo rimanda subito nello stesso posto, senza ripassare dalla scelta del luogo. Compare sotto il bottino riscattato dalla cassetta delle lettere (per 10 minuti) e nel menu Spedizione finché il Palico è a casa |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
