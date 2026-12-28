# Comandi

Tutti i comandi sono **comandi slash** (scrivi `/` in Discord e scegli dalla lista) e si usano **nel server**, nel canale della caccia, non in messaggio privato.
Le risposte sono visibili **solo a te** e si cancellano da sole (90 secondi nel canale della caccia, 10 minuti in alma-village). Molti menu si aprono anche dai bottoni della **Bacheca della Gilda**.

Gli argomenti tra `[parentesi quadre]` sono facoltativi.

## Profilo ed equipaggiamento

| Comando | A cosa serve |
|---|---|
| `/profilo [utente]` | Il tuo profilo (o quello di un altro cacciatore) su due pagine: la prima con livello, esperienza, zenny, combattimento e statistiche; il bottone **Equipaggiamento** apre la seconda, con quello che indossi, le gemme e le abilità attive e spente. Dal bottone **Gestisci equipaggiamento** cambi cosa indossi. | Al massimo **14 abilità** e **5 essenze** sono attive insieme (le gemme arma Abilità +1 ed Essenza +1 ne aggiungono una): se ne hai di più restano attive, in quest'ordine, i malus, le offensive, le difensive e quelle di utilità (in ogni gruppo prima le combinate), e le altre compaiono sotto **💤 Spente**. Se cambi armatura, gemme o talismano durante una caccia, abilità e difesa nuove valgono dal colpo dopo; vita e stamina massime restano quelle di inizio caccia.
| `/equip [Armatura o Arma]` | Equipaggia o togli arma, pezzi d'armatura, talismano e gemme, con le differenze rispetto a quello che indossi. Se togli un pezzo, le sue gemme tornano nell'inventario. |
| `/amuleto` | Apre l'equipaggiamento direttamente sul talismano. |
| `/incastona tipo` | Incastona una gemma nel talismano (`Charm`) o in un pezzo d'armatura (`Armatura`). Nell'arma si incastona dal menu `/equip` → Gemme. |
| `/rimuovi_gemma tipo` | Toglie le gemme dal talismano, dall'armatura o da tutto (`Tutte`); tornano nell'inventario. |
| `/set salva numero [nome]`<br>`/set carica numero`<br>`/set elenco` | Salva l'equipaggiamento che indossi in un set (da 1 a 10), lo indossa di nuovo, o apre l'elenco con **Salva qui**, **Carica** e **Rinomina**. Anche dal bottone 🧰 **Set** della Bacheca. Caricando, un pezzo che non hai più resta quello che indossi. |
| `/build codice` | Incolla un codice **FG1** della [Forgia di Gemma](/forgia/): Alma ti fa indossare la build, migliorando o creando quello che manca; se anche una sola cosa non si può avere non cambia niente. Anche dal bottone 📋 **Codice build** della bacheca di alma-village. |

## Fabbro e inventario

| Comando | A cosa serve |
|---|---|
| `/fabbro [tipo]` | Crea [armi](../armi/index.md), [armature](../armature/index.md), [gemme](../gemme/index.md) e [talismani](../talismani/index.md) con materiali e zenny. La scheda mostra statistiche, requisiti (✅/❌) e quante copie possiedi; **Crea** è attivo solo se hai tutto. Le gemme I e II si creano o migliorano **fino a 5 alla volta** (tendina *Quante?*). Appena creato l'oggetto compare **Equipaggia** o **Incastona**. |
| `/migliora [tipo]` | Potenzia un oggetto che possiedi alla versione successiva (le armi possono avere più rami). Costa materiali e zenny; le gemme incastonate restano. |
| `/inventario [cerca]` | I tuoi materiali, con ricerca per nome del materiale o del mostro. |
| `/cassa` | Le armi e le armature che possiedi. |
| `/gemme` | Le gemme nell'inventario (quelle non incastonate). |
| `/apri box` | Apre un [Box di gilda](../spedizioni/index.md#box-di-gilda) (anche dal bottone 🎁 **Box di gilda** della Bacheca): ticket mostri e oggetti delle spedizioni. Se hai già 50 talismani, i box che danno talismani non si aprono. |

## Caccia

| Comando | A cosa serve |
|---|---|
| `/missione ticket [mostro] [ciclo]` | Anche dal bottone 🎟️ **Posta una missione** della Bacheca. Usa un ticket mostri per postare una missione su un mostro del suo grado (**mostro** = il numero del mostro), accanto alla caccia normale (vedi [Le missioni](01-come-si-gioca.md#le-missioni)). |
| `/avvisa azione [mostro]` | Ricevi un ping quando compare il mostro che scegli. Azioni: `Aggiungi`, `Rimuovi`, `Lista`. |
| `/dummy` | Il **Manichino**: allenamento con lo stesso calcolo dei danni della caccia, ma senza esperienza, zenny, materiali né statistiche. Puoi impostare difesa, vita, minuti alla fuga e stati (Paralisi, Sonno, Fiala Fatica, KO, Buff del Corno). Mostra ultimo colpo, numero di colpi, danno totale e medio. |
| `/dungeon apri ciclo` | Propone un [dungeon](07-dungeon.md): scegli il ciclo e si apre la lista d'attesa (un [Ticket dungeon](../oggetti/ticket-dungeon.md) a testa, fino a 8). Si usa solo nel canale dei dungeon, dove c'è anche il bottone **Dungeon** della bacheca. |
| `/dungeon resa` | Durante un dungeon, un partecipante propone la **resa**: per 60 secondi votano i partecipanti (chi propone vota sì, il voto si può cambiare). Se i sì sono più dei no il dungeon si chiude come fallito (niente talismani). Una votazione alla volta. |
| `/record` | Il mostro più avanti (ciclo e numero) mai raggiunto dalla Gilda. |

## Spedizioni

| Comando | A cosa serve |
|---|---|
| `/spedizione azione [luogo]` | Manda il Palico in [spedizione](../spedizioni/index.md) (`Invia`), guarda a che punto è (`Stato`) o richiamalo (`Richiama`). Quando il Palico è a casa, nel menu ci sono anche 🔁 **Rimanda a &lt;luogo&gt;** e **Rimanda in notturna**. |
| `/rinomina nome` | Dà un nome al Palico: da 1 a 32 caratteri, senza simboli speciali (come @, *, _, ~, < e >) e senza parole vietate. Si può fare anche dal bottone **Rinomina** nel menu Spedizione. |

## Villaggio

| Comando | A cosa serve |
|---|---|
| `/villaggio` | Lo stato degli edifici e del raid in corso, la donazione dei materiali agli edifici, lo scambio di materiali al **Calderone**, la **Mensa** e l'**Elezione** per cambiare ciclo (vedi [Villaggio](../villaggio/index.md)). |
| `/gruppi` | Tutti i [Gruppi di Caccia](06-gruppi-di-caccia.md) con quanti membri hanno (su 4), i Punti Gilda e chi c'è dentro; durante il [Festival](06-gruppi-di-caccia.md#festival-rosso-blu) anche la squadra 🔴/🔵 e quanti gruppi ha ciascuna. |

## Obiettivi e classifiche

| Comando | A cosa serve |
|---|---|
| `/obiettivi` | Gli [achievement](../achievement/index.md) raggiunti e i progressi. |
| `/titolo` | Scegli il titolo attivo tra quelli degli achievement completati. |
| `/tessera_gilda [utente]` | La tessera della gilda con i trofei. |
| `/leaderboard [tipo]` | Le classifiche: Livello (predefinita), Interazioni Attacco, Interazioni Ricerca, Critici, Zenny, Bottini Raccolti, Spedizioni Completate, Contributi Villaggio, oppure **Il Mio Riepilogo** con le tue posizioni. |

## Market

Il Market si apre **solo dal bottone Market** della bacheca di alma-village. Si comprano i consumabili (senza limite al giorno), i **gioielli** per gemme e amuleti (prezzo fisso, senza limite al giorno) e i **ticket mostri** (al massimo 5 al giorno per tipo, solo se ne hai meno di 5). Il bottone ♻️ **Ricicla** ti restituisce il 75% di materiali e zenny di un'arma o un'armatura che non usi; 🔄 **Converti ticket** cambia i vecchi ticket di un solo mostro nei ticket per gradi. Vedi la pagina del [Mercato](../mercato/index.md).

- **Compra:** i consumabili, con un prezzo che dipende dal tuo livello (la Palla pittura dal ciclo della caccia), un livello minimo e un limite giornaliero per giocatore (il giorno cambia a mezzanotte).
- **Vendi:** materiali, gemme non incastonate e talismani non indossati e non bloccati.
