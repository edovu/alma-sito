# Novità

Le note delle ultime versioni del bot, dalla più recente.

## Versione 0.10.9

### Armature

- Abilità delle armature dei mostri 1-100 ridistribuite: nello stesso set ogni pezzo ha un'abilità diversa, e la stessa abilità non sta più sempre nello stesso pezzo
- I set con un'essenza hanno abilità che vanno d'accordo con l'essenza. **Teostra** ha **Tutto per tutto**, **Stamina su** e **Ripresa**, **Tigrex** ha **Guardia** e **Zinogre** ha **Incessante**
- Nei tier alti alcune abilità si evolvono in un'abilità composta: **Occhio critico** e **Bonus critico** diventano **Lampo**, **Attacco su** diventa **Furia**, **Vita su** e **Difesa su** diventano **Fortezza**, **Attacco perforante** e **Indebolito** diventano **Oscurità**
- Tier 1: abilità composte solo nei set dei mostri 95-100
- Tier 2: le abilità possono già salire di un punto, e dal mostro 81 un pezzo diventa già composto
- Tier 3: ogni pezzo ha almeno 1 slot gemma
- Tier 4: ogni pezzo ha almeno un'abilità da 2 punti
- Tier 5: dal mostro 41 ogni pezzo ha 2 abilità, e dal mostro 81 una delle due è composta o già al massimo
- I pezzi che hai già prendono da soli le nuove abilità; difesa, materiali ed essenze non cambiano

### Gemme

- Le gemme di **livello I** si fanno al livello 60 (difesa, supporto, utilità) o al 120 (danno, critico e abilità composte)
- Le gemme di **livello II** si fanno al livello 200 o al 250, con la stessa divisione
- Nuove gemme di **livello III** da 3 punti, dal livello 300 o 350: si fanno migliorando la gemma II al **Fabbro**. Non c'è la gemma III per le abilità che arrivano solo a 2 punti
- Le gemme I al 120 usano il **Gioiello akito** invece del lucedisol

### Gioielli

- Nelle spedizioni i gioielli escono più spesso: 30% invece di 20%
- Dalla **Giungla** in poi ogni spedizione dà 2 tipi di gioiello: **Giungla** e **Picchi innevati** suiko e akito, **Vulcano** e **Torre antica** akito e lucedisol, dal **Crepaccio del drago** in poi scorrisangue e lapislazuli
- Al **Market** puoi comprare fino a 15 gioielli al giorno per tipo (prima 10)

## Versione 0.10.8

### Villaggio

- **Miniera** e **Fattoria** consegnano più spesso: la Fattoria ogni 15 mostri uccisi (prima 33), la Miniera ogni 25 (prima 50). Se cadono sullo stesso mostro arrivano insieme in un'unica consegna
- Ogni consegna dà da 1 a 2 materiali al livello 1 dell'edificio, e ogni livello in più alza di 1 sia il minimo che il massimo (livello 3: da 3 a 4)
- Nella **Cassetta delle lettere** la consegna occupa una riga sola invece di un nome per giocatore. Il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto. I materiali arrivano comunque da soli nell'inventario, anche a chi non è presente

### Spedizioni

- Gli oggetti rari delle spedizioni escono più spesso: 20% invece di 8% (per esempio i gioielli)

### Esperienza

- Chi è molto sotto il livello del mostro non prende più tutta l'esperienza dell'uccisione: al massimo prende quella di un mostro adatto al suo livello +20%. Un livello 3 che aiuta a uccidere il mostro 50 prende 72 punti invece di 1593 (prima saliva di 4 livelli in un colpo). Vale anche per la **Ricerca**. Chi è vicino al livello del mostro non perde niente

### Abilità

- **Tutto per tutto** più debole: il colpo fa danno x (1 + 0,5 x stamina consumata) x il valore dell'abilità (x0,9 / x1 / x1,1), invece di danno x stamina consumata x il valore. Con 10 stamina e l'abilità al livello 2 il colpo passa da x10 a x6

### Ticket mostro

- I ticket ora sono per gradi di mostri: **Ticket mostri 1-20**, **21-40**, **41-60**, **61-80** e **81-100**. Con un ticket evochi il mostro che vuoi del suo grado, fino al record della Gilda: se il record è il mostro 10 del ciclo 2, il mostro 11 si evoca solo al ciclo 1
- Dai mostri sconfitti e dai **Box di gilda** arrivano solo i nuovi ticket del grado
- Al 🛒 **Market** il bottone 🔄 **Converti ticket** cambia tutti i ticket di un solo mostro che hai nel ticket del loro grado, uno per uno (Teostra, il mostro 55, diventa un Ticket mostri 41-60). Finché non li converti continuano a evocare il loro mostro
- **/evoca** ha l'opzione **mostro** per scegliere il numero del mostro da evocare

### Market

- Al Market si comprano i **gioielli** per gemme e amuleti, dal loro livello e al massimo 10 al giorno per tipo: **Gioiello suiko** 15.000 zenny, **akito** 35.000, **lucedisol** 80.000, **scorrisangue** 150.000, **lapislazuli** 210.000
- Nuovo bottone ♻️ **Ricicla**: ricicli un'arma o un'armatura che non ti serve (per esempio fatta due volte per sbaglio) e ti torna il 75% dei materiali e degli zenny che è costata, compresi i gradi da cui l'hai migliorata. Il pezzo che indossi non si ricicla, le altre copie sì

### Forgia

- Nel **Profilo** il bottone 🔗 **Collega la Forgia** ti dà un codice personale e un link: aperto il link, la Forgia del sito legge da sola il tuo inventario ogni volta che la apri, senza caricare il file
- Il codice lo vedi solo tu e il bot non lo conserva: se lo perdi o finisce in giro premi **Nuovo codice** e quello di prima smette di funzionare. Chi ha il codice vede il tuo inventario ma non può cambiarlo
- Il bottone 📤 **Esporta per la Forgia** con il file resta

## Versione 0.10.7

### Evocazione

- Quando un mostro evocato viene sconfitto o scappa, dopo 5 minuti spariscono dal canale il suo messaggio e quelli che lo riguardano (sconfitta o fuga, materiali ottenuti, chiamata a raccolta), così non coprono la caccia della Gilda

### Armi

- **Lancia**: il 1° e il 2° colpo del ciclo fanno x1,4 (prima x1,5); il 3° resta x2,0
- **Ramo Osso**: l'attacco sale a ogni grado. Prima andava da 1,00 a 1,06 e Ferro I (1,10) lo superava già, ora è 1,00 / 1,02 / 1,06 / 1,09 / 1,12 / 1,17 dal grado I al VI

### Ricerca

- La **Ricerca** dava troppa esperienza: usava ancora la formula della 0.9, che cresce con il livello (al livello 300 dava circa 7 volte l'esperienza dell'uccisione). Ora dà l'esperienza dell'uccisione del mostro, come chi lo caccia, più quella di 2 colpi di stamina

### Backup

- Ogni backup notturno può essere copiato anche su un disco USB e caricato, cifrato, su Google Drive, così i dati non stanno solo sulla scheda del Raspberry

### Esperienza

- L'esperienza di ogni colpo non dipende più dai danni fatti, ma solo dal tuo attacco e dall'attacco dell'arma: la classe dell'arma (combo, primo colpo, difesa ignorata), le abilità e i critici non contano più. A pari livello e arma ogni classe dà la stessa esperienza, così conviene scegliere l'arma che aiuta di più la squadra
- Prima chi infliggeva più danni prendeva più esperienza: per esempio la Lancia col primo colpo (+30% e difesa quasi tutta ignorata) o la Balestra pesante

### Livelli

- Quando sali di livello vedi cosa ti dà: attacco, vita e stamina nuovi, e cosa si sblocca (luoghi delle spedizioni, oggetti del Market, oggetti di Fattoria e Miniera, amuleti e gemme del Fabbro, bonus delle spedizioni ogni 50 livelli e dello scalco ogni 100)

### Villaggio

- Quando **Miniera** o **Fattoria** consegnano i materiali, cosa ha ricevuto ognuno resta scritto nella **Cassetta delle lettere**, in alto nel canale, finché non arriva la consegna successiva (della Miniera o della Fattoria). Prima c'era solo un messaggio nel canale, senza dire cosa si era ricevuto

### Profilo

- Nuovo bottone 📤 **Esporta per la Forgia**: ti manda (solo a te) un file con il tuo equipaggiamento e il tuo inventario. Importalo nella Forgia del sito per vedere cosa puoi creare o migliorare e cosa ti manca

## Versione 0.10.5

### Bacheca

- Nel pannello **Evoca** c'è anche il bottone 🎁 **Apri box**: scegli il Box di gilda, vedi cosa contiene (ticket dei mostri e probabilità di un talismano) e lo apri. Il comando /apri resta

### Materiali dei mostri

- Allo scalco ognuno dei 3 materiali del mostro si tira a parte, ciascuno con la sua probabilità e la sua quantità (prima ne usciva uno a scelta, e i materiali si "rubavano" la probabilità a vicenda)
- **Materiale 1**: 100% al ciclo 1, poi +20% a ogni ciclo
- **Materiale 2**: 15% al ciclo 2, 35% al 3, 55% al 4, 80% al 5, 100% al 6, poi +20% a ogni ciclo
- **Materiale 3**: 5% dal ciclo 5, poi +10% e +5% alternati fino al 100% (ciclo 18), poi +20% a ogni ciclo
- Oltre il 100% il materiale esce più volte: con 120% esce sicuro una volta e ha il 20% di uscire una seconda volta, ogni volta con la sua quantità
- La quantità di ogni uscita resta quella di prima: 1-3 pezzi (di più con il livello e con la fortuna), ognuno vale quanto il ciclo
- **Benedizione**: se un materiale non esce, ritenta il tiro una seconda volta
- Le probabilità si fermano al 300% (al massimo 3 uscite per materiale)

### Armi

- **Gradi V e VI** dei rami Fulmine, Veleno, Marea, Fiamma, Gelo e Drago: attacco +8% al V e +15% al VI, ora richiedono il materiale raro (terza colonna) del mostro
- **Gradi I-IV** degli stessi rami: non richiedono più il materiale raro, al massimo quello non comune
- **Brutale VI**: attacco +10%, richiede 25 materiali rari del mostro
- I rami Osso e Ferro non richiedono mai materiali rari

### Spedizioni

- **Bonus del livello**: ogni 50 livelli del giocatore ogni oggetto trovato è +2 (livello 150: +6). Conta il livello quando si ritira la spedizione, i box di gilda sono esclusi

### Evocazione

- Ogni giocatore può evocare un mostro ogni 2 ore (prima ogni 6). Vale subito anche per chi sta già aspettando

## Versione 0.10.4

### Bacheca

- Nuovo bottone 🎟️ **Evoca**: mostra i tuoi ticket mostro (con fino a che ciclo puoi evocare ognuno), scegli il ticket e premi **Evoca** per evocarlo al ciclo più alto, oppure **Scegli ciclo** per un ciclo più basso. Dice anche quanto manca alla prossima evocazione e se c'è già un mostro evocato in campo. Il comando /evoca resta

### Caccia

- Il messaggio del mostro ha come titolo solo il nome del mostro; sotto, più piccolo, ciclo e numero (es. *Ciclo 1 · Mostro 18*)

### Villaggio

- Costi di costruzione ridotti: -10% di materiali al livello 1, sempre di più fino a -50% al livello 10
- Un edificio completamente finanziato è pronto in 2 ore (prima 8)
- Un edificio costruito non torna mai al livello 0: un raid perso può farlo scendere al massimo fino al livello 1
- **L'Esca** non ha più livelli: si costruiscono esche, fino a 10 pronte
- Ogni esca costa poco e sempre uguale: 10 Seme potenza, 3 Spazzatura, 5 Giaprey: Pelle
- Si costruisce subito, senza attesa, senza limite del 34% (basta un giocatore), anche durante il potenziamento di un altro edificio e qualunque sia il livello del Capo
- Se un raid non viene sconfitto in tempo e c'è un'esca pronta, il mostro si avventa sull'esca: l'attacco è parato al 100% e l'esca viene distrutta. La successiva parerà il raid seguente

### Raid

- I raid possono partire dalle 7:00 alle 23:00 (prima fino alle 22:00)
- Se la pausa fra un raid e l'altro finisce di notte, il raid parte la mattina subito dopo il primo mostro ucciso
- Durata: 1 ora (prima 20 minuti), più 2 minuti per livello delle Barriere
- Un raid perso ha il 15% di probabilità di andarsene senza fare danni (prima il 10%)

### Armi

- **Arco**: il danno a soglia sale fino a x2,5 quando il mostro è quasi morto (prima x2,25); a vita piena resta x1,15
- **Balestra pesante**: +4% di danno per ogni minuto di caccia (prima +5%), fino a 10 minuti: al massimo x1,55 invece di x1,65
- **Lancia**: il 1° colpo ignora l'80% della difesa del mostro (prima il 100%), il 2° e il 3° il 30% (prima il 40%)
- **Martello**: il 3° colpo fa x2,4 (prima x2,0)
- **Falcione insetto**: ogni colpo ottiene un estratto (prima il 33%); il colore resta casuale (1 su 3 per ognuno)
- **Corno da caccia**: due note rosse danno attacco +15% alla squadra, due note blu critico +15%, prima copiavano il valore di rosso+bianco e blu+bianco. Le altre coppie restano a +10%. Con Maestro d'orchestra i valori raddoppiano.

### Parti del mostro

- **Armi da taglio** (Spadone, Spada e scudo, Doppie lame, Lancia, Spada lunga, Lama caricata, Spadascia, Lancia-fucile, Tonfa): ogni attacco ha il 10% di recidere una parte del mostro. Allo scalco tutti quelli che l'hanno colpito ricevono 2 materiali in più, estratti con le normali regole del bottino
- **Armi contundenti** (Martello, Corno da caccia, Tonfa): ogni attacco ha il 10% di rompere la testa del mostro: esperienza e zenny dell'uccisione +5% per tutti
- Ogni parte si rompe una volta sola per mostro; il Tonfa può fare entrambe le cose. Si vede nel messaggio della caccia ("parte recisa", "testa rotta")
- Se un mostro con una parte recisa scappa, la parte resta alla Gilda: chi l'ha colpito riceve comunque i 2 materiali in più

### Palla pittura

- Nuovo oggetto al Market (massimo 3 al giorno). Prezzo in base al ciclo della caccia: 5.000 x (4 x ciclo - 1) zenny (ciclo 1: 15.000, ciclo 2: 35.000, ciclo 5: 95.000)
- Si lancia con 🎒 Oggetti sul mostro della caccia dopo averlo attaccato: il mostro viene marchiato (ne basta una per tutta la squadra). Se scappa, la prossima volta che compare quel mostro parte con il 10% di vita in meno
- Se il mostro marchiato scappa con una parte recisa o la testa rotta, quando ricompare le ha ancora: niente materiali extra una seconda volta, ma con la testa rotta l'uccisione dà comunque +5% di esperienza e zenny
- Non funziona sui mostri evocati

### Spedizioni

- I Palico trovano più spesso gli oggetti non comuni: 40% invece del 35%

### Ticket

- **Ticket sfida**: la probabilità di trovarne uno quando un mostro della caccia viene ucciso ora sale con il grado del mostro: 1% ogni 4 mostri (mostri 1-4: 1%, mostro 49: 13%, dal mostro 97: 25%). Prima era sempre 1%
- **Ticket mostro**: resta il 5% di trovare il ticket del mostro ucciso, per chi l'ha colpito

### Correzioni

- **Ricerca**: quando si sale di livello il messaggio "è salito al livello" usciva con gli asterischi visibili. Ora è un messaggio a parte, come dopo un attacco
- **Profilo**: l'attacco mostrava numeri come 22.549999999999997, ora è arrotondato (23)

## Versione 0.10.3

### Bilanciamento

- Corno da caccia: il colpo del recital (il terzo, quello che dà il buff alla squadra) ora fa molto più danno: x2,2 invece di x1,4. Le due note restano uguali. In media il Corno ora fa danni in linea con le altre armi, in più il buff per tutta la squadra

### Nuove abilità

- Tutto per tutto (3 livelli): l'attacco consuma tutta la stamina rimasta in un solo colpo, che fa danno x stamina consumata (x0,9 / x1 / x1,1 per stamina). Valgono tutte le abilità ma conta solo il primo colpo dell'arma (niente catene delle Doppie lame, spari della Lancia-fucile o colpo doppio della Balestra pesante), niente Colpo doppio e Instancabile. Si somma all'Essenza del Teostra, che si attiva sempre
- Ripresa (3 livelli): a ogni attacco 3% / 5% / 10% di recuperare 1 stamina (mai oltre il massimo, e mai oltre 20)

### Armature e gemme

- Abilità delle armature ribilanciate: più punti per pezzo (l'abilità principale arriva a 3 punti), set completi più forti a ogni tier, abilità distribuite in modo più vario. Difesa, slot, materiali e prezzi non cambiano. I pezzi che possiedi già prendono subito le abilità nuove
- Ripresa e Tutto per tutto compaiono su alcune armature (Tutto per tutto anche sulla Cotta Teostra)
- Nuove gemme al Fabbro: Gemma Ripresa I e II (livello 60 e 300), Gemma Tutto per tutto I e II (livello 200 e 350). Si possono vendere al Market e possono uscire sugli amuleti casuali

### Balestra leggera

- Probabilità di applicare uno stato a ogni colpo: dal 30% al 50% (in media 3 stati ogni 6 attacchi invece di 1-2). Visto che fa più danno per ogni stato sul mostro, anche il suo danno sale un po'

### Messaggio della caccia

- Le mosse speciali delle armi ora compaiono nel messaggio della caccia accanto al danno, visibili a tutti: note e recital del Corno, estratti del Falcione, proiettili della Balestra leggera (con lo stato applicato), cariche dello Spadone, colpi delle Doppie lame, spari ed esplosivo della Lancia-fucile, scariche della Lama caricata, trasformazione della Spadascia, esplosione del ryuki dei Tonfa, colpo potenziato della Balestra pesante, spirito della Spada lunga, oli di Spada e scudo e Tutto per tutto
- Veleno e sanguinamento: il danno che fanno a ogni attacco era già compreso nel danno del colpo, ma non si vedeva. Ora è scritto accanto al danno, nel messaggio della caccia (es. "5.000 danni (critico, di cui 1.200 veleno e 40 sanguinamento)"), nella risposta privata all'attacco e nel Manichino. Il numero è quello vero, dopo i moltiplicatori dell'attacco
- Tutto per tutto: veleno e sanguinamento si applicano una volta sola, non vengono moltiplicati per la stamina consumata (solo il colpo lo è)

### Spedizioni

- Dopo aver riscattato il bottino del Palico c'è il tasto 🔁 **Rimanda a &lt;luogo&gt;**: lo rimanda subito nello stesso posto, senza ripassare dalla scelta del luogo. Compare sotto il bottino riscattato dalla cassetta delle lettere (per 10 minuti) e nel menu Spedizione finché il Palico è a casa

### Per lo staff

- /stop ferma solo i nuovi mostri: la caccia in corso continua con i suoi bottoni finché il mostro viene sconfitto o scappa (un mostro "stanco" riprende il tempo normale della caccia e può scappare). Poi si può usare /spegni. /start fa ripartire gli spawn; anche un riavvio li fa ripartire
- Dati di gioco nella cartella catalogo/ del repository (un file CSV per tabella): a ogni avvio il bot aggiorna armi, armature, gemme, mostri, Market, ecc. da quei file, con un backup prima. I dati dei giocatori non vengono mai toccati; se il catalogo nuovo toglie qualcosa che un giocatore possiede o usa ancora, il bot non cambia niente e lo scrive nel canale di log
