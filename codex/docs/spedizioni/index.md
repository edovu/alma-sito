# Spedizioni

Il tuo **Palico** va in spedizione a raccogliere materiali mentre tu cacci. Ogni luogo si sblocca a un livello del cacciatore: apri un luogo per vedere cosa si trova e con quale probabilità.

## Luoghi

| Luogo | Si sblocca al livello | Box di gilda (probabilità a viaggio) |
|---|---|---|
| [Foresta e Colline](foresta-e-colline.md) | 1 | [Box di gilda bronzo](../oggetti/box-di-gilda-bronzo.md) (5%) |
| [Palude](palude.md) | 10 | [Box di gilda bronzo](../oggetti/box-di-gilda-bronzo.md) (5%) |
| [Deserto](deserto.md) | 35 | [Box di gilda argento](../oggetti/box-di-gilda-argento.md) (5%) |
| [Giungla](giungla.md) | 60 | [Box di gilda argento](../oggetti/box-di-gilda-argento.md) (5%) |
| [Picchi innevati](picchi-innevati.md) | 90 | [Box di gilda oro](../oggetti/box-di-gilda-oro.md) (4%) |
| [Vulcano](vulcano.md) | 120 | [Box di gilda oro](../oggetti/box-di-gilda-oro.md) (4%) |
| [Torre antica](torre-antica.md) | 150 | [Box di gilda platino](../oggetti/box-di-gilda-platino.md) (3%) |
| [Crepaccio del drago](crepaccio-del-drago.md) | 180 | [Box di gilda diamante](../oggetti/box-di-gilda-diamante.md) (2%) |
| [Foresta antica](foresta-antica.md) | 200 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Caverna di cristallo](caverna-di-cristallo.md) | 240 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Santuario celeste](santuario-celeste.md) | 280 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Faglia di brace](faglia-di-brace.md) | 310 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Lago di ossidiana](lago-di-ossidiana.md) | 350 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Abisso cristallino](abisso-cristallino.md) | 390 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Cima dell'aurora](cima-dell-aurora.md) | 440 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |
| [Giardino eterno](giardino-eterno.md) | 490 | [Box di gilda leggendario](../oggetti/box-di-gilda-leggendario.md) (2%) |

## Come funziona

- Il Palico si manda con `/spedizione` o dal bottone **Spedizione** della Bacheca, e sta via **20 minuti**.
- **Un viaggio alla volta**: prima di ripartire va riscattato il bottino. Puoi richiamarlo durante il viaggio, ma il viaggio va perso.
- Al ritorno il tuo nome compare nella **Cassetta delle lettere** sotto la Bacheca: **Riscatta** (lì o nel menu Spedizione) consegna il bottino.
- Ogni oggetto del luogo si tira **a parte** con la sua probabilità: da un viaggio tornano più oggetti, in quantità variabili.
- Il Palico **non torna mai senza materiali**: se non ha trovato niente, porta l'oggetto più comune del luogo.
- Quando trova un **Box di gilda**, ne porta **1** (94%), **2** (5%) o **3** (1%).
- **Bonus del livello:** ogni 50 livelli del cacciatore ogni oggetto trovato è **+2** (livello 150: +6), contando il livello al ritiro. I Box di gilda non hanno bonus.
- Puoi dare un nome al Palico con `/rinomina`.

## Box di gilda

Si aprono con `/apri box` o con il bottone 🎁 **Box di gilda** della Bacheca. Ogni box dà **2 ticket mostri** del suo gruppo (il leggendario **3**), **2 oggetti comuni e 1 non comune** a caso tra quelli delle spedizioni dove si trova, e a volte un [talismano casuale](../talismani/index.md#dai-box-di-gilda). I box non si vendono.

Anche chi colpisce un mostro della caccia che viene ucciso (non dalle missioni) può trovare un box, in base al **proprio livello**: si tira per ogni box che il tuo Palico può già trovare, uno per uno. Il più alto sbloccato esce all'**1%**, quello prima al **2%**, gli altri al **3%**.

| Dal livello | Box possibili dalla caccia |
|---|---|
| 1 | bronzo 1% |
| 35 | argento 1%, bronzo 2% |
| 90 | oro 1%, argento 2%, bronzo 3% |
| 150 | platino 1%, oro 2%, argento e bronzo 3% |
| 180 | diamante 1%, platino 2%, oro, argento e bronzo 3% |
| 200 | leggendario 1%, diamante 2%, gli altri 3% |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
