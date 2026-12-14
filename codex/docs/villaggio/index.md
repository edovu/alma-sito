# Villaggio

Il villaggio è della **gilda**: i cacciatori lo fanno crescere **donando materiali**. Ci sono **7 edifici**, ognuno dal livello 0 al **10** (il Calderone fino al **5**; l'Esca invece conta le esche pronte, fino a 10). Stato e donazioni da `/villaggio` o dal bottone **Villaggio** della Bacheca.

## Regole

- Ogni livello chiede **3 materiali**: due dei mostri legati all'edificio e uno di fattoria, miniera o insetti.
- Un solo giocatore non può donare più di **un terzo circa** di ogni materiale: per ogni livello servono **almeno 3 cacciatori** che donano.
- **Nessun edificio può superare il livello del Capo**: prima si alza il Capo, poi gli altri.
- Quando tutti i materiali sono stati donati, l'edificio è pronto dopo **2 ore**. Si costruisce **un edificio alla volta**.
- Un edificio costruito **non torna mai al livello 0**: un raid perso lo può far scendere al massimo fino al livello 1.
- L'**Esca** fa eccezione: costo fisso e basso, pronta subito, senza limite per giocatore (basta uno), anche mentre un altro edificio è in costruzione e qualunque sia il livello del Capo.
- I materiali richiesti seguono la crescita della gilda: i primi livelli chiedono materiali comuni dei primi cicli, gli ultimi materiali rari dei cicli avanzati.

## Consegne di Miniera, Fattoria e Calderone

- La **Fattoria** consegna ogni **15** mostri uccisi dalla Gilda, la **Miniera** ogni **25**, il [Calderone](#calderone) ogni **33**. Se cadono sulla stessa uccisione arrivano in **un'unica consegna**.
- Ogni cacciatore registrato riceve **3 oggetti diversi** a caso tra quelli raccolti **sbloccati dal suo livello**, anche se non è presente: da **L a L+1** pezzi ciascuno, dove L è il livello dell'edificio (livello 1: 1-2, livello 2: 2-3, livello 3: 3-4). Al livello 0 l'edificio non consegna niente.
- I materiali vanno **da soli nell'inventario**: non c'è niente da riscattare.
- Nella **Cassetta delle lettere** la consegna è una riga sola (es. «🌾 Fattoria (livello 2) del Villaggio — Consegna 3 minuti fa a 12 cacciatori») e resta finché non arriva la consegna successiva. Il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto.

## Scambiare materiali al Calderone

Dal menu `/villaggio` → **Calderone (scambia materiali)** il [Calderone](#calderone) trasforma **10 materiali di un mostro** in **5 materiali della stessa rarità** (comune, non comune o raro) **di un altro mostro**. Il materiale che dai può essere di qualunque mostro; quello che ricevi è dei mostri **1-20** al livello 1 del Calderone, **1-40** al 2, **1-60** al 3, **1-80** al 4 e **1-100** al 5.

Scegli rarità e gruppo del materiale da dare, il materiale, poi il gruppo di mostri e il materiale da avere, e premi **Trasforma (10 → 5)**. Ogni cacciatore può fare **uno scambio ogni 3 ore**: finché non passano, il bottone è disattivato e il menu dice quando potrai rifarlo.

## Mensa ed Elezione

Dal menu `/villaggio` la Gilda può far **salire** o **scendere** la caccia di un ciclo. Non sono edifici: non hanno livelli né materiali. Usano il **ticket sfida del ciclo in corso**: I nei cicli 1-2, II nei 3-5, III nei 6-9, IV nei 10-14, V dal 15 (vedi [ticket sfida](../oggetti/gioielli-box-ticket.md#ticket-sfida)).

- **Mensa**: ognuno dona quanti ticket vuole. Ogni **5 ticket** donati, dal mostro successivo la caccia passa al **mostro 1 del ciclo sopra** (dal mostro 50 del ciclo 2 al mostro 1 del ciclo 3), mai oltre il ciclo del record della Gilda né oltre il ciclo 20. Se la caccia finisce in un ciclo che vuole un altro tipo di ticket, i ticket donati tornano a chi li aveva dati.
- **Elezione**: dal ciclo 2, con **1 ticket** sfida del ciclo indici un voto (uno alla volta). Nel canale della caccia si vota per **15 minuti**: 🟢 per scendere di un ciclo, 🔴 per restare. Vince la maggioranza; con un pareggio o nessun voto si resta. Se passa, dal mostro successivo si riparte dal **mostro 1 del ciclo sotto**.
- Il mostro in corso tiene sempre il suo ciclo. La pagina **Stato** del Villaggio mostra i ticket donati alla Mensa, il cambio in attesa e l'elezione in corso.

## Raid

Con il Capo almeno al livello 1, ogni tanto un mostro **attacca il villaggio**: tra le **7 e le 23**, da 5 a 8 ore dopo la fine del raid precedente, e solo se qualcuno ha attaccato o fatto una ricerca negli ultimi 15 minuti. Se la pausa finisce di notte, il raid parte la mattina, subito dopo il primo mostro ucciso.

- Il bottone **Difendi** dà un colpo a testa per raid.
- Il danno di ogni colpo è il tuo livello diviso 50 (minimo 1) più il livello del **Fabbro**.
- La vita del mostro dipende dal livello del **Capo**: 3 al 1, 6 al 2, 10 al 3, 15 al 4, 20 al 5, 25 al 6, 30 al 7, 40 al 8, 55 al 9, 70 al 10.
- Il raid dura **1 ora** più 2 minuti per ogni livello delle **Barriere**.
- Se il mostro non viene sconfitto in tempo:
    1. **15%** di probabilità che se ne vada senza fare danni;
    2. altrimenti, se c'è un'**esca** pronta, para l'attacco e viene distrutta;
    3. altrimenti un edificio a caso tra quelli di livello 2 o più perde un livello (se sono tutti al livello 1, nessun danno).

## Edifici

| Edificio | Cosa fa |
|---|---|
| [Capo](#capo) | Nessun altro edificio può superare il suo livello. Dal livello 1 attiva i **raid** al villaggio; più è alto, più vita ha il mostro del raid. |
| [Fabbro](#fabbro) | Ogni livello aumenta di 1 il danno che ogni difensore fa al mostro del raid. |
| [Barriere](#barriere) | Ogni livello allunga il raid di 2 minuti (la base è 1 ora), così c'è più tempo per difendersi. |
| [Miniera](#miniera) | Ogni **25 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 minerali o oggetti gacha diversi** a caso tra quelli sbloccati dal suo livello: da **L a L+1** pezzi ciascuno, con L il livello della Miniera (livello 1: 1-2, livello 3: 3-4). Al livello 0 non consegna niente. |
| [Fattoria](#fattoria) | Ogni **15 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 oggetti diversi** tra piante, semi e insetti, a caso tra quelli sbloccati dal suo livello: da **L a L+1** pezzi ciascuno, con L il livello della Fattoria (livello 1: 1-2, livello 3: 3-4). Al livello 0 non consegna niente. |
| [Calderone](#calderone) | Livelli da 1 a **5**. Ogni **33 mostri** uccisi dalla Gilda consegna a ogni cacciatore **1 materiale di mostro** a caso per livello del Calderone (×1-2 ciascuno; comune 60%, non comune 30%, raro 10%), dei mostri 1-20 al livello 1, 1-40 al 2 e così via. Permette anche di **scambiare materiali**: vedi [Calderone](#scambiare-materiali-al-calderone). |
| [Esca](#esca) | Non ha livelli: si costruiscono **esche**, fino a **10 pronte**. Se un raid non viene respinto, il mostro si avventa su un'esca: l'attacco è parato del tutto e l'esca viene distrutta. |

## Capo

Nessun altro edificio può superare il suo livello. Dal livello 1 attiva i **raid** al villaggio; più è alto, più vita ha il mostro del raid.

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Giaprey: Scaglia](../mostri/001-giaprey.md) ×65<br>[Grande Insetto Tuono: Ala](../mostri/016-grande-insetto-tuono.md) ×54<br>[Pianta da linfa](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Hornetaur: Carapace](../mostri/012-hornetaur.md) ×163<br>[Ceanataur: Corazza](../mostri/013-ceanataur.md) ×137<br>[Dosbiscus](../oggetti/risorse.md) ×60 | 2 |
| 3 | [Velocidrome: Scaglia](../mostri/017-velocidrome.md) ×333<br>[Yian Kut-Ku: Scaglia](../mostri/022-yian-kut-ku.md) ×349<br>[Erba lunare](../oggetti/risorse.md) ×81 | 4 |
| 4 | [Rathian: Punta](../mostri/039-rathian.md) ×437<br>[Rathalos: Scaglia](../mostri/049-rathalos.md) ×452<br>[Fungo dorato](../oggetti/risorse.md) ×100 | 5 |
| 5 | [Tigrex: Zanna](../mostri/043-tigrex.md) ×657<br>[Nargacuga: Zanna](../mostri/053-nargacuga.md) ×686<br>[Fiore del drago](../oggetti/risorse.md) ×116 | 7 |
| 6 | [Rathalos: Gemma](../mostri/049-rathalos.md) ×651<br>[Teostra: Criniera](../mostri/055-teostra.md) ×725<br>[Radice antica](../oggetti/risorse.md) ×129 | 9 |
| 7 | [Diablos: Gemma](../mostri/061-diablos.md) ×785<br>[Rathalos azzurro: Corazza](../mostri/069-rathalos-azzurro.md) ×874<br>[Loto celeste](../oggetti/risorse.md) ×139 | 11 |
| 8 | [Deviljho: Gemma](../mostri/085-deviljho.md) ×901<br>[Rathalos argentato: Corazza](../mostri/087-rathalos-argentato.md) ×1.001<br>[Loto celeste](../oggetti/risorse.md) ×147 | 13 |
| 9 | [Alatreon: Gemma](../mostri/094-alatreon.md) ×991<br>[Akantor: Mascella](../mostri/089-akantor.md) ×1.100<br>[Loto celeste](../oggetti/risorse.md) ×152 | 15 |
| 10 | [Fatalis: Gemma](../mostri/098-fatalis.md) ×1.050<br>[Fatalis bianco: Mantello](../mostri/100-fatalis-bianco.md) ×1.165<br>[Fiore eterno](../oggetti/risorse.md) ×155 | 17 |

## Fabbro

Ogni livello aumenta di 1 il danno che ogni difensore fa al mostro del raid.

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Hermitaur: Corazza](../mostri/008-hermitaur.md) ×65<br>[Bullfango: Pelle](../mostri/002-bullfango.md) ×54<br>[Cristallo terra](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Yian Kut-Ku: Scaglia](../mostri/022-yian-kut-ku.md) ×163<br>[Barroth: Guscio](../mostri/023-barroth.md) ×137<br>[Minerale di machalite](../oggetti/risorse.md) ×60 | 2 |
| 3 | [Daimyo Hermitaur: Chela](../mostri/028-daimyo-hermitaur.md) ×333<br>[Tetsucabra: Pelle](../mostri/032-tetsucabra.md) ×349<br>[Minerale di meldspar](../oggetti/risorse.md) ×81 | 4 |
| 4 | [Basarios: Carapace](../mostri/045-basarios.md) ×437<br>[Lavasioth: Scaglia](../mostri/048-lavasioth.md) ×452<br>[Minerale di eltalite](../oggetti/risorse.md) ×100 | 5 |
| 5 | [Agnaktor: Corazza](../mostri/054-agnaktor.md) ×657<br>[Gravios: Guscio](../mostri/064-gravios.md) ×686<br>[Minerale di firestone](../oggetti/risorse.md) ×116 | 7 |
| 6 | [Glavenus: Gemma](../mostri/059-glavenus.md) ×651<br>[Brachydios: Melma](../mostri/082-brachydios.md) ×725<br>[Minerale di ultimas](../oggetti/risorse.md) ×129 | 9 |
| 7 | [Gravios: Gemma](../mostri/064-gravios.md) ×785<br>[Gravios nero: Midollo](../mostri/081-gravios-nero.md) ×874<br>[Minerale di ultimas](../oggetti/risorse.md) ×139 | 11 |
| 8 | [Brachydios: Gemma](../mostri/082-brachydios.md) ×901<br>[Akantor: Mascella](../mostri/089-akantor.md) ×1.001<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×147 | 13 |
| 9 | [Akantor: Gemma](../mostri/089-akantor.md) ×991<br>[Lao-Shan Lung: Roccia](../mostri/095-lao-shan-lung.md) ×1.100<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×152 | 15 |
| 10 | [Lao-Shan Lung: Gemma](../mostri/095-lao-shan-lung.md) ×1.050<br>[Fatalis cremisi: Corno](../mostri/099-fatalis-cremisi.md) ×1.165<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×155 | 17 |

## Barriere

Ogni livello allunga il raid di 2 minuti (la base è 1 ora), così c'è più tempo per difendersi.

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Genprey: Scaglia](../mostri/004-genprey.md) ×65<br>[Remobra: Pelle](../mostri/010-remobra.md) ×54<br>[Cristallo terra](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Ceanataur: Corazza](../mostri/013-ceanataur.md) ×163<br>[Barroth: Guscio](../mostri/023-barroth.md) ×137<br>[Minerale di machalite](../oggetti/risorse.md) ×60 | 2 |
| 3 | [Shogun Ceanataur: Lama](../mostri/031-shogun-ceanataur.md) ×333<br>[Daimyo Hermitaur: Guscio](../mostri/028-daimyo-hermitaur.md) ×349<br>[Minerale di meldspar](../oggetti/risorse.md) ×81 | 4 |
| 4 | [Daimyo Hermitaur prugna: Corazza](../mostri/052-daimyo-hermitaur-prugna.md) ×437<br>[Basarios: Guscio](../mostri/045-basarios.md) ×452<br>[Minerale di eltalite](../oggetti/risorse.md) ×100 | 5 |
| 5 | [Gammoth: Zanna](../mostri/056-gammoth.md) ×657<br>[Shogun Ceanataur terra: Guscio](../mostri/070-shogun-ceanataur-terra.md) ×686<br>[Minerale di firestone](../oggetti/risorse.md) ×116 | 7 |
| 6 | [Shogun Ceanataur terra: Gemma](../mostri/070-shogun-ceanataur-terra.md) ×651<br>[Uragaan: Mento](../mostri/080-uragaan.md) ×725<br>[Minerale di ultimas](../oggetti/risorse.md) ×129 | 9 |
| 7 | [Uragaan: Gemma](../mostri/080-uragaan.md) ×785<br>[Gravios: Carapace](../mostri/064-gravios.md) ×874<br>[Minerale di ultimas](../oggetti/risorse.md) ×139 | 11 |
| 8 | [Gravios nero: Gemma](../mostri/081-gravios-nero.md) ×901<br>[Ukanlos: Zanna](../mostri/091-ukanlos.md) ×1.001<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×147 | 13 |
| 9 | [Ukanlos: Gemma](../mostri/091-ukanlos.md) ×991<br>[Shen Gaoren: Corazza](../mostri/097-shen-gaoren.md) ×1.100<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×152 | 15 |
| 10 | [Shen Gaoren: Gemma](../mostri/097-shen-gaoren.md) ×1.050<br>[Lao-Shan Lung: Roccia](../mostri/095-lao-shan-lung.md) ×1.165<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×155 | 17 |

## Miniera

Ogni **25 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 minerali o oggetti gacha diversi** a caso tra quelli sbloccati dal suo livello: da **L a L+1** pezzi ciascuno, con L il livello della Miniera (livello 1: 1-2, livello 3: 3-4). Al livello 0 non consegna niente.

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Blango: Pelliccia](../mostri/005-blango.md) ×65<br>[Ceanataur: Corazza](../mostri/013-ceanataur.md) ×54<br>[Cristallo terra](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Hermitaur: Corazza](../mostri/008-hermitaur.md) ×163<br>[Barroth: Guscio](../mostri/023-barroth.md) ×137<br>[Minerale di machalite](../oggetti/risorse.md) ×60 | 2 |
| 3 | [Basarios: Carapace](../mostri/045-basarios.md) ×333<br>[Daimyo Hermitaur: Guscio](../mostri/028-daimyo-hermitaur.md) ×349<br>[Minerale di meldspar](../oggetti/risorse.md) ×81 | 4 |
| 4 | [Lavasioth: Corazza](../mostri/048-lavasioth.md) ×437<br>[Gravios: Guscio](../mostri/064-gravios.md) ×452<br>[Minerale di eltalite](../oggetti/risorse.md) ×100 | 5 |
| 5 | [Gravios: Carapace](../mostri/064-gravios.md) ×657<br>[Uragaan: Scaglia](../mostri/080-uragaan.md) ×686<br>[Minerale di firestone](../oggetti/risorse.md) ×116 | 7 |
| 6 | [Uragaan: Gemma](../mostri/080-uragaan.md) ×651<br>[Gravios nero: Midollo](../mostri/081-gravios-nero.md) ×725<br>[Minerale di ultimas](../oggetti/risorse.md) ×129 | 9 |
| 7 | [Gravios nero: Gemma](../mostri/081-gravios-nero.md) ×785<br>[Brachydios: Melma](../mostri/082-brachydios.md) ×874<br>[Minerale di ultimas](../oggetti/risorse.md) ×139 | 11 |
| 8 | [Brachydios: Gemma](../mostri/082-brachydios.md) ×901<br>[Akantor: Mascella](../mostri/089-akantor.md) ×1.001<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×147 | 13 |
| 9 | [Akantor: Gemma](../mostri/089-akantor.md) ×991<br>[Ukanlos: Zanna](../mostri/091-ukanlos.md) ×1.100<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×152 | 15 |
| 10 | [Ukanlos: Gemma](../mostri/091-ukanlos.md) ×1.050<br>[Lao-Shan Lung: Roccia](../mostri/095-lao-shan-lung.md) ×1.165<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×155 | 17 |

## Fattoria

Ogni **15 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 oggetti diversi** tra piante, semi e insetti, a caso tra quelli sbloccati dal suo livello: da **L a L+1** pezzi ciascuno, con L il livello della Fattoria (livello 1: 1-2, livello 3: 3-4). Al livello 0 non consegna niente.

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Bullfango: Pelle](../mostri/002-bullfango.md) ×65<br>[Vespoid: Ala](../mostri/007-vespoid.md) ×54<br>[Pianta da linfa](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Bulldrome: Zanna](../mostri/018-bulldrome.md) ×163<br>[Congalala: Artiglio](../mostri/026-congalala.md) ×137<br>[Dosbiscus](../oggetti/risorse.md) ×60 | 2 |
| 3 | [Congalala: Pelliccia](../mostri/026-congalala.md) ×333<br>[Qurupeco: Piuma](../mostri/034-qurupeco.md) ×349<br>[Erba lunare](../oggetti/risorse.md) ×81 | 4 |
| 4 | [Qurupeco: Sacca](../mostri/034-qurupeco.md) ×437<br>[Gypceros porpora: Pelle](../mostri/051-gypceros-porpora.md) ×452<br>[Fungo dorato](../oggetti/risorse.md) ×100 | 5 |
| 5 | [Gypceros porpora: Cresta](../mostri/051-gypceros-porpora.md) ×657<br>[Congalala smeraldo: Pelliccia](../mostri/071-congalala-smeraldo.md) ×686<br>[Fiore del drago](../oggetti/risorse.md) ×116 | 7 |
| 6 | [Congalala smeraldo: Gemma](../mostri/071-congalala-smeraldo.md) ×651<br>[Rathian dorata: Ala](../mostri/084-rathian-dorata.md) ×725<br>[Radice antica](../oggetti/risorse.md) ×129 | 9 |
| 7 | [Khezu rosso: Gemma](../mostri/066-khezu-rosso.md) ×785<br>[Rathian dorata: Ala](../mostri/084-rathian-dorata.md) ×874<br>[Loto celeste](../oggetti/risorse.md) ×139 | 11 |
| 8 | [Rathian dorata: Gemma](../mostri/084-rathian-dorata.md) ×901<br>[Amatsu: Pleura](../mostri/086-amatsu.md) ×1.001<br>[Loto celeste](../oggetti/risorse.md) ×147 | 13 |
| 9 | [Amatsu: Gemma](../mostri/086-amatsu.md) ×991<br>[Shagaru Magala: Mantello](../mostri/092-shagaru-magala.md) ×1.100<br>[Loto celeste](../oggetti/risorse.md) ×152 | 15 |
| 10 | [Shagaru Magala: Gemma](../mostri/092-shagaru-magala.md) ×1.050<br>[Fatalis cremisi: Corno](../mostri/099-fatalis-cremisi.md) ×1.165<br>[Fiore eterno](../oggetti/risorse.md) ×155 | 17 |

## Calderone

Livelli da 1 a **5**. Ogni **33 mostri** uccisi dalla Gilda consegna a ogni cacciatore **1 materiale di mostro** a caso per livello del Calderone (×1-2 ciascuno; comune 60%, non comune 30%, raro 10%), dei mostri 1-20 al livello 1, 1-40 al 2 e così via. Permette anche di **scambiare materiali**: vedi [Calderone](#scambiare-materiali-al-calderone).

| Livello | Materiali da donare (totale della gilda) | Ciclo indicativo |
|---|---|---|
| 1 | [Blango: Pelliccia](../mostri/005-blango.md) ×65<br>[Hornetaur: Ala](../mostri/012-hornetaur.md) ×54<br>[Cristallo terra](../oggetti/risorse.md) ×36 | 1 |
| 2 | [Gypceros: Pelle](../mostri/025-gypceros.md) ×333<br>[Tetsucabra: Zanna](../mostri/032-tetsucabra.md) ×349<br>[Minerale di meldspar](../oggetti/risorse.md) ×81 | 4 |
| 3 | [Basarios: Guscio](../mostri/045-basarios.md) ×657<br>[Daimyo Hermitaur prugna: Corazza](../mostri/052-daimyo-hermitaur-prugna.md) ×686<br>[Minerale di firestone](../oggetti/risorse.md) ×116 | 7 |
| 4 | [Chameleos: Pelle](../mostri/065-chameleos.md) ×785<br>[Plesioth verde: Squama](../mostri/072-plesioth-verde.md) ×874<br>[Minerale di ultimas](../oggetti/risorse.md) ×139 | 11 |
| 5 | [Deviljho: Scaglia](../mostri/085-deviljho.md) ×991<br>[Shagaru Magala: Mantello](../mostri/092-shagaru-magala.md) ×1.100<br>[Cristallo dell'aurora](../oggetti/risorse.md) ×152 | 15 |

## Esca

Non ha livelli: si costruiscono **esche**, fino a **10 pronte**. Se un raid non viene respinto, il mostro si avventa su un'esca: l'attacco è parato del tutto e l'esca viene distrutta.

Ogni esca costa sempre: [Seme potenza](../oggetti/risorse.md) ×10, [Spazzatura](../oggetti/gioielli-box-ticket.md) ×3, [Giaprey: Pelle](../mostri/001-giaprey.md) ×5.

*Il ciclo indicativo è il ciclo in cui, giocando con regolarità, la gilda ha di solito i materiali per quel livello.*

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
