# Novità

Le note delle ultime versioni del bot, dalla più recente.

## Versione 0.11.4

### Armi

- **Falcione**: ×1,60 (prima 1,65); estratti +5% (prima +10%), con tutti e tre +10% (prima +15%)
- **Tonfa**: ×1,40 (prima 1,45); esplosione del ryuki +75% (prima +100%)
- **Lancia-fucile**: ×1,30 (prima 1,40)
- **Spada e Scudo**: colpi ×1,2 / 1,5 / 1,7 (prima 1,3 / 1,6 / 1,8)
- **Balestra leggera**: ×1,2 (prima 1,3)

### Gemme

- Nuove gemme: **Compensazione**, **Tenacia**, **Benedizione**, **Evasione assoluta** (I / II / III), essenze di **Avidità**, **Saggezza** e **Fortuna**
- **Gemme delle essenze II** (livello 350): **+1 livello** dell'essenza (la I vale un pezzo del set), solo se i pezzi la attivano già
- **Gemme Maestro e Dio** (livello 400): per ogni classe d'arma 5 Maestro da 2 abilità e una Dio con tutte le loro abilità; valgono solo con un'arma della loro classe
- Maestro I, II e III uguali per tutte le armi: **Attacco Forte + Adrenalina**, **Lampo + Lupo solitario**, **Furia + Pazienza**; la IV e la V cambiano con l'arma (Allenato, Oscurità, Anormalità, Guardia, Fomentare o Sovraccarico, con Recupero o Scherma)
- Le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le sue 5 Maestro; non si vendono al Market

### Menu

- **Equipaggiamento → Gemme**: nuovo tasto **🏠 Home** che riporta subito alla scelta del pezzo
- **Fabbro → Crea gemma**: gemme divise in **Abilità**, **Essenze** e **Maestro e Dio** (per classe d'arma)

## Versione 0.11.3

### Abilità

- **Attacco forte**: ×1,25 / 1,30 / 1,35 (prima 1,45 al livello 3), +0,01 per ogni livello di Attacco su; +25 all'attacco base ogni 100 livelli (prima +35)
- **Opportunista**: con il mostro al **20%** della vita (prima 40%), attacco ×1,03 / 1,05 / 1,10 / 1,15 / 1,20
- **Attacco perforante**: solo sulla difesa ridotta dalla propria arma
- **Occhio critico**: +30 al livello 5 (prima +40)
- **Punto debole**: con una parte recisa o la testa rotta +25 / 30 / 40 (prima 35 / 40 / 50)
- **Indebolito**: ×1,05 / 1,10 (prima 1,15)
- **Stamina su**: danno −10% a ogni livello

## Versione 0.11.2

### Status

- **Veleno** e **sanguinamento** vanno a **stack**: ogni colpo che li infligge aggiunge uno stack da **0,05%** della vita del mostro a ogni attacco, fino a **20 stack** (1%)

### Abilità

- **Instancabile**: 3 / 5 / 8 / 10 / 15% che l'attacco non costi stamina (prima fino al 30%)
- **Ripresa**: 5 / 10% di riavere 1 stamina a ogni attacco, max 20 stamina (prima 10 / 15%)
- **Compensazione**: danno base ×1,5 (prima ×1,7)
- **Attacco forte**: +35 all'attacco base ogni 100 livelli (prima +50)
- **Scherma**: +3 / 5 / 10% del danno finale (prima 5 / 8 / 15%)
- **Incessante**: ciclo di 5 colpi che riparte sempre, +3 / 5 / 10 / 12 / 15% di danno a ogni livello; il livello dà affinità fissa +5 / 10 / 15 (20 / 25 con lo Zinogre)

### Livelli

- L'esperienza per salire è una curva continua: ogni livello costa sempre un po' più del precedente (prima alcuni livelli costavano meno)
- I livelli sono tarati sulla **squadra**: il **250** arriva poco prima del **ciclo 5** e il **500** alla fine del **ciclo 10**, ripetendo i mostri persi. Fino al 100 non cambia nulla, dal 100 al 250 si sale più piano, oltre il 270 più facilmente
- Ognuno resta al suo livello e alla stessa percentuale verso il successivo

### Admin

- **/datigiocatore**: i dati di un giocatore (JSON e codice build) per debug, con la build copiabile su un account di prova
- **/daioggetto** (prima /give) e **/daiequip**: dare oggetti, armi e armature a un giocatore, cercandoli per nome

## Versione 0.11.1

### Mostri

- **Difesa** di tutti i mostri **-5%**

### Status

- **Veleno**: 1% della vita del mostro a ogni attacco (prima 2%)
- **Sanguinamento**: 1% a pieni stack (0,1% per stack, prima 2%)

### Bottino

- I materiali dei mostri danno sempre **almeno 1** pezzo: la quantità va da **1** al massimo, che cresce con il ciclo come prima

### Correzioni

- La terza abilità dei pezzi d'armatura appariva con **-** (es. Compensazione -1) ma è sempre stata un bonus: ora si vede **+1**
- Nel canale dei log gli errori mostrano solo l'avviso, senza il log completo

## Versione 0.11

### Caccia

- **10 cicli** da **100 mostri**: i mostri crescono più regolari, ma danno meno esperienza andando avanti
- Dopo una fuga si perdono **15-25 mostri**

### Status

- **Soglia di tolleranza**: lo stesso status si riapplica sempre più tardi
- Paralisi, KO, sonno, fatica, veleno, sanguinamento ed **esplosione** rivisti
- Sotto la vita del mostro vedi gli status attivi

### Armi

- Ogni classe ha combo nuove e un **effetto sul critico**
- Nuovi rami: **Fulmine**, **Marea**, **Fiamma**, **Gelo**, **Status**, **Drago** e il finale **Fatalis**
- Armi, armature e gemme alte chiedono **più materiali**

### Abilità

- Nuove **Schivata critica**, **Evasione potente**, **Evasione assoluta**
- Rivisti i valori di quasi tutte le abilità e le essenze
- **Affinità negativa**: può fare un **colpo debole**

### Armature

- I set dei mostri piccoli hanno **5 pezzi**
- Set più diversi tra loro
- Le abilità crescono di grado in grado: un'abilità base può diventare la sua **abilità composta** e non sparisce più
- Ogni abilità è su almeno **3 pezzi diversi**
- **Anima Rossa** su tutti i set Rathian e Daimyo Hermitaur, **Anima Blu** su tutti i set Rathalos e Shogun Ceanataur
- Gradi **IV** e **V** più resistenti

### Oggetti

- **Ticket esperienza** al Market
- Talismani dai box dal livello **120**
- Le spedizioni non tornano mai vuote

### Bacheca

- Nuovi bottoni **Box di gilda**, **Set** e **Codice build** (il codice **FG1** della Forgia)
- **/set** e **/build**
- Nuovo canale **alma-village**

## Versione 0.10.11

### Missioni

- **Evoca mostro** diventa **Posta una missione** (**/missione**), il mostro è il **Bersaglio missione**
- Una missione **ogni ora** (prima 2), materiali **x2** (prima x3)
- Chi posta la missione riceve i materiali anche senza attaccare
- Per **60 secondi** dopo la sconfitta **Raccogli!** dà i materiali a chi non ha combattuto

### Esperienza

- Uccisioni e **Ricerca** danno al massimo il **120%** dell'esperienza del tuo livello (prima 110%), sempre al massimo 1 livello alla volta

### Ticket e box

- I mostri danno il ticket del loro grado al **10%** (prima 5%)
- I mostri della caccia danno i **Box di gilda** che il tuo Palico può trovare: il più alto **1%**, il precedente 2%, gli altri 3%
- I **Box di gilda** contengono **2 ticket** (il leggendario 3) e anche oggetti comuni e non comuni delle spedizioni
- Al Market si comprano al massimo **2 ticket** di grado al giorno (prima 3)

### Villaggio

- Nuovo edificio: il **Calderone** (livelli 1-5). Ogni **33 mostri** dà a tutti materiali di mostro casuali, uno per livello
- Con il Calderone puoi trasformare **10** materiali di un mostro in **5** della stessa rarità di un altro mostro, una volta ogni **3 ore**: al livello 1 dei mostri 1-20, al 2 fino al 40 e così via
- **Miniera** e **Fattoria** danno **3 oggetti** diversi a consegna
- L'**Elezione** dura **15 minuti** (prima 1 ora)
- Le **spedizioni** portano più oggetti: comuni 2-5, non comuni 2-4, rari 1-2

### Caccia

- I mostri non scappano dalle 2 alle **7** (prima 8): poi un mostro stanco riprende il timer e può scappare
- Il **primo giorno di ogni mese** la caccia riparte dal **ciclo 1, mostro 1** (il record della Gilda resta)

### Armi e oggetti

- **Falcione insetto**: un estratto già attivo esce 1 volta su 11 (prima 1 su 3); l'**estratto verde** cura il **5%**
- Armi e armature dal grado **III** e gemme dal grado **II** chiedono più materiali: +10% al primo grado, +5% per ogni grado dopo

## Versione 0.10.10

### Esperienza

- Uccisioni e **Ricerca** danno tutta l'esperienza anche a chi è molto sotto il mostro, ma al massimo **1 livello** e il **110%** dell'esperienza del proprio livello alla volta

### Mostri

- Dal ciclo 3 in poi i mostri sono un po' più duri: **vita +10%** e **difesa +5%**
- Quando un mostro scappa la caccia torna più indietro: da **35 a 50** mostri se era oltre il 50, da **15 a 30** altrimenti
- Chi attacca un mostro in **KO**, **paralizzato** o **addormentato** non subisce il contrattacco
- La **paralisi** dura **3 attacchi** (4 con **Status up**), ma non dà più bonus al critico né alla **Spada lunga**
- Soglia **KO**: il colpo che chiude un KO non può rimandare KO il mostro, che poi resiste ai 2 colpi da KO successivi
- Il **sanguinamento** fa più danni: 0,16% della vita del mostro per stack invece di 0,11%

### Armi e abilità

- Le **Doppie Lame Status** tirano paralisi e sonno per ogni colpo dell'attacco
- **Attacco Forte**: attacco base + 100 per ogni 100 livelli completi x il valore (1,20/1,25/1,35)
- **Scherma**: +3/5/10% del danno finale (era 5/10/20%)
- **Compensazione**: moltiplica il danno base (non più il danno finale) per un valore casuale da x0,5 a x1,7 (era x0,5-2,0), ma il critico vale sempre x1

### Villaggio

- Nuova **Mensa**: dona i **ticket sfida** del ciclo in corso (I-V a seconda del ciclo). Ogni **5** ticket donati la caccia sale di un ciclo dal mostro successivo, ripartendo dal mostro 1. Mai oltre il record della Gilda
- Nuova **Elezione**: con 1 ticket sfida del ciclo indici un voto per far scendere la caccia di un ciclo. Si vota per 1 ora con 🟢 (scendere) e 🔴 (restare), il pareggio resta. Se passa, dal mostro successivo si riparte dal mostro 1 del ciclo sotto

### Market

- Si comprano i **Ticket mostri** dei gradi: 1-20 a 25.000, 21-40 a 30.000, 41-60 a 50.000, 61-80 a 75.000 e 81-100 a 100.000 zenny. Max 3 al giorno per tipo, solo se ne hai meno di 5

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
