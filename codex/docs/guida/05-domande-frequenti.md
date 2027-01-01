# Domande frequenti

Le risposte brevi alle domande più comuni. Ogni risposta rimanda alla pagina con tutti i dettagli.

## Primi passi

??? question "Da dove comincio?"
    Leggi [Come si gioca](01-come-si-gioca.md): in pochi minuti spiega la caccia, la stamina e le ricompense.
    Poi tieni a portata di mano i [Comandi](02-comandi.md) e il [Glossario](../glossario/index.md).

??? question "Dove vedo livello, vita, stamina e attacco?"
    Con `/profilo` o il bottone **Profilo** della bacheca di alma-village. Come crescono con il livello è spiegato nel [Profilo](../profilo/index.md).

??? question "Le risposte del bot spariscono: è normale?"
    Sì: sono visibili solo a te e si cancellano da sole (90 secondi nel canale della caccia, 10 minuti in alma-village), per non riempire il canale.

## Caccia

??? question "Ho finito la stamina: cosa posso fare?"
    Vita e stamina tornano piene a ogni nuovo mostro. Se non hai attaccato il mostro di turno, quando muore puoi usare **Ricerca** per avere comunque esperienza, zenny e qualche materiale.

??? question "Perché ho preso poca esperienza da un mostro forte?"
    Ogni uccisione e ogni Ricerca danno al massimo il **120%** dell'esperienza che serve per il tuo livello attuale, e fanno salire al massimo di **1 livello**: l'esperienza in più si perde e ti fermi appena prima del livello successivo. Dettagli in [Esperienza e livelli](../profilo/index.md#esperienza-e-livelli).

??? question "Sono andato a 0 vita: perdo qualcosa?"
    No: resti fuori fino al prossimo mostro, ma tieni le ricompense per i danni già fatti. Per subire meno danni alza la difesa (armature) o usa abilità come [Guardia](../abilita/guardia.md) ed [Evasione](../abilita/evasione.md). Vedi [il contrattacco](03-stati-e-danni.md#il-contrattacco).

??? question "Perché la caccia è tornata indietro di qualche mostro?"
    Il mostro è scappato: dopo 20 minuti fugge e la caccia torna indietro di alcune posizioni. Dettagli in [Tempo e fuga](01-come-si-gioca.md#tempo-e-fuga). La [Palla pittura](03-stati-e-danni.md#palla-pittura) fa ripartire il mostro con meno vita.

??? question "Come si calcola il danno di un colpo?"
    È spiegato passo per passo in [Stati e danni](03-stati-e-danni.md#come-si-calcola-un-colpo). Per provare senza rischi usa il **Manichino** (`/dummy`).

## Equipaggiamento

??? question "Quale arma scelgo?"
    Ogni classe ha una sua [combo](../armi/index.md): guarda la pagina di ogni arma e scegli lo stile che ti piace. Cambiare arma costa 1 stamina in più al primo attacco.

??? question "Come ottengo armi più forti?"
    Si creano e si potenziano dal Fabbro, ramo per ramo, con materiali, zenny e a volte [ticket sfida](../mostri/index.md#ticket). Ogni arma indica da quale deriva.

??? question "Come si attiva un'essenza?"
    Indossando più pezzi dello stesso set: livello 1 con 2 pezzi, livello 2 con 3 pezzi o più (Anima Rossa e Anima Blu hanno un livello solo). Le gemme essenza danno livelli in più, la II e la III anche senza pezzi del set. Vedi [Armature](../armature/index.md).

??? question "Posso provare un set prima di costruirlo?"
    Sì, nella [Forgia di Gemma](/forgia/): scegli arma, pezzi, gemme e talismano e vedi abilità e danni. Le build si possono condividere nella [Bacheca delle build](/forgia/#bacheca).

??? question "Posso vedere cosa mi manca per creare un pezzo?"
    Sì. Nel bot apri il **Profilo** e premi **🔗 Collega la Forgia**: ricevi in privato un **codice personale** (o direttamente il link). Nella [Forgia di Gemma](/forgia/#inventario) premi **Il mio cacciatore → Importa dal bot** e scrivi il codice: da lì la Forgia scarica i tuoi dati aggiornati ogni volta che la apri (o con **Aggiorna dal bot**, in alto accanto a **Bacheca**, da qualunque pagina). Il codice è solo tuo: se lo condividi per sbaglio, chiedine uno nuovo e il vecchio smette di funzionare. In alternativa, **📤 Esporta per la Forgia** ti dà un file da caricare. Nella Forgia vedi armi, pezzi, gemme e amuleti che puoi creare o migliorare, e per gli altri quanti materiali, zenny e livelli mancano. Con **Carica il mio equipaggiamento** il simulatore parte dal tuo set attuale. I dati restano solo nel tuo browser.

??? question "La Forgia non ricorda più il mio cacciatore o il mio set"
    I dati della Forgia (cacciatore collegato, ultimo set, build pubblicate nella Bacheca) restano **nel browser e per quell'indirizzo del sito**. Se il sito cambia indirizzo, apri la Forgia dal nuovo indirizzo e ricollegati: incolla di nuovo il codice, se l'hai conservato, oppure premi **Nuovo codice** nel Profilo del bot (o reimporta il file). Il set lo recuperi con il suo codice (**Esporta build** / **Importa build**). Le build già pubblicate nella Bacheca restano visibili, ma dal nuovo indirizzo non puoi più eliminarle: per toglierle chiedi a un admin.

??? question "Dove trovo un materiale?"
    Scrivi il nome nella ricerca in alto. I materiali dei mostri sono nella pagina del mostro e in [Materiali dei mostri](../oggetti/dai-mostri.md); piante, minerali e insetti in [Risorse](../oggetti/fattoria-e-miniera.md).

## Economia e Gilda

??? question "Posso vendere armi e armature?"
    No. Al [Mercato](../mercato/index.md) si vendono materiali, risorse, gioielli, gemme e talismani non equipaggiati.

??? question "Come faccio a cacciare un mostro preciso?"
    Posta una missione con un ticket mostri del suo grado (per esempio il Ticket mostri 41-60 per i mostri dal 41 al 60), da `/missione` o dal bottone **Posta una missione** della Bacheca, se la Gilda ha già raggiunto quel mostro. Vedi [Le missioni](01-come-si-gioca.md#le-missioni).

??? question "Come guadagno zenny?"
    Cacciando: ogni mostro ucciso dà zenny, di più nei cicli alti. Con un ticket mostri puoi postare una **Taglia** (3 ticket), che dà **×5** gli zenny di un'uccisione a chi colpisce il mostro, o una **Cacciatona** (10 ticket), che dà **×2** e tanti materiali (vedi [Cacciatona e Taglia](01-come-si-gioca.md#cacciatona-e-taglia)). Anche i [Box di gilda](../spedizioni/index.md#box-di-gilda) a volte ne contengono.

??? question "Ho creato un pezzo due volte per sbaglio: posso recuperare qualcosa?"
    Sì: al 🛒 **Market** premi ♻️ **Ricicla**, scegli l'arma o l'armatura e ti torna il **75%** dei materiali e degli zenny che è costata, compresi i gradi da cui l'hai migliorata. Il pezzo che indossi non si ricicla, le altre copie sì. Vedi [Mercato](../mercato/index.md#riciclare-armi-e-armature).

??? question "Ho dei vecchi ticket di un solo mostro: cosa ne faccio?"
    Non si trovano più, ma servono ancora per una missione sul loro mostro. Se preferisci la libertà di scelta, al 🛒 **Market** premi 🔄 **Converti ticket** → **Converti tutti**: ognuno diventa gratis il ticket del suo grado (Teostra, il mostro 55, diventa un Ticket mostri 41-60).

??? question "Come si difende il villaggio?"
    Durante un raid ognuno può premere **Difendi** una volta; le **esche** parano un raid perso. Vedi [Villaggio](../villaggio/index.md#raid).

??? question "Ho trovato un errore nel Codex"
    Segnalalo allo staff sul server Discord: i dati vengono dal database del bot e si correggono lì.
