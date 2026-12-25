# Stati e danni

Come si calcola un colpo, cosa fanno gli stati del mostro e come funziona il contrattacco.
I valori sono quelli del bot alla versione 0.11.

## Come si calcola un colpo

Ogni attacco passa da questi passaggi, in quest'ordine:

1. **Attacco del cacciatore**: l'attacco del livello (vedi il [profilo](../profilo/index.md)), aumentato dalle abilità d'attacco:
   [Attacco su](../abilita/attacco-su.md) oppure [Attacco forte](../abilita/attacco-forte.md), [Pazienza](../abilita/pazienza.md),
   [Lupo solitario](../abilita/lupo-solitario.md), [Opportunista](../abilita/opportunista.md), [Peso piuma](../abilita/peso-piuma.md),
   [Essenza del Rathalos](../abilita/essenza-del-rathalos.md).
   Attacco forte aggiunge 25 all'attacco per ogni 100 livelli completi e poi moltiplica per il suo valore (1,25 / 1,30 / 1,35, +0,01 per ogni livello di Attacco su): al livello 190 con Attacco forte 3, (286 + 25) × 1,35 ≈ 420.
2. **× l'arma**: il moltiplicatore d'attacco dell'[arma](../armi/index.md). Con [Compensazione](../abilita/compensazione.md) questo danno base si moltiplica per ×1,6 (dalla 0.12.5; prima ×1,5). Dopo una schivata, [Evasione potente](../abilita/evasione-potente.md) aggiunge +5/10%.
3. **× la combo dell'arma**: ogni classe ha la sua sequenza di colpi (vedi la pagina di ogni arma), più [Giocoliere](../abilita/giocoliere.md), [Anima Rossa](../abilita/anima-rossa.md) e [Amicizia](../abilita/amicizia.md).
4. **Difesa del mostro**: viene ridotta dagli stati (fatica, ryuki) e in parte ignorata dalla Lancia; [Attacco perforante](../abilita/attacco-perforante.md) fa ignorare ancora più difesa ai colpi che la ignorano già (Lancia e armi Tuono / Antico; dalla 0.12.1 non più su fatica e ryuki) e dall'[Essenza del Glavenus](../abilita/essenza-del-glavenus.md) (che dà anche danno ×1,05). Se il mostro ha la fatica o il ryuki vale anche [Indebolito](../abilita/indebolito.md) (dalla 0.12.1 non per la difesa ignorata da Lancia o armi Tuono / Antico). [Punto debole](../abilita/punto-debole.md) dà più affinità se il mostro ha una parte recisa o la testa rotta. Dopo tutto questo, le armi dei rami **Tuono** e **Antico** ignorano il **15%** e il **10%** della difesa rimasta (la *Perforazione*, dalla 0.11.7), di più con Attacco perforante.
5. **[Incessante](../abilita/incessante.md)**: ciclo di 5 colpi che riparte sempre: +3%, +5%, +10%, +12%, +15% di danno, poi di nuovo +3% (si azzera a ogni mostro).
6. **Critico**: la probabilità è l'affinità (arma + abilità + bonus). Se esce, il danno si moltiplica per il **moltiplicatore del critico**: ×1,2 di base (×1,5 con la Spada e scudo), più quello dell'arma, di [Bonus critico](../abilita/bonus-critico.md) e, dopo una schivata, di [Schivata critica](../abilita/schivata-critica.md) (+0,1). Ogni classe d'arma ha anche un **effetto sul critico** (vedi la pagina di ogni arma: KO, status, cariche, difesa ignorata...). Con [Compensazione](../abilita/compensazione.md) il moltiplicatore è sempre ×1: il critico esce, ma non fa danni in più. Con [Conversione critica](../abilita/conversione-critica.md) (dalla 0.12.7) i critici restano normali e ogni punto di affinità oltre il 100% dà +1% di danno base (105% → ×1,05). Con **affinità negativa** non ci sono critici: con probabilità pari all'affinità (senza segno, per esempio −20% → 20%) il colpo è un **colpo debole** e il danno fa ×0,8. Non succede con Compensazione; [Colpo fortunato](../abilita/colpo-fortunato.md) ne fa uscire meno, [Maledizione](../abilita/maledizione.md) di più.
7. **− difesa del mostro** (il colpo fa sempre almeno 1 danno).
8. **[Scherma](../abilita/scherma.md)**: +% sul danno rimasto. Poi ogni danno varia un poco a caso, da ×0,98 a ×1,02.
9. **Bonus della squadra e stati**: il bonus d'attacco del Corno da caccia, il KO e il sonno (vedi sotto).
10. **Veleno e sanguinamento**: si aggiungono al danno del colpo.
11. **Abilità sugli stati**: [Ricerca dello status](../abilita/ricerca-dello-status.md) (×1,15 se il mostro aveva già uno stato che anche la tua arma può applicare, dalla 0.12.6) e [Medicina](../abilita/medicina.md) (se il colpo applica uno stato). Con [Stamina su](../abilita/stamina-su.md) il danno fa ×0,9.
12. **Bonus finali**: [Adrenalina](../abilita/adrenalina.md), le essenze di squadra (Gore Magala, Fatalis, Mizutsune), l'[Essenza del Teostra](../abilita/essenza-del-teostra.md), [Tutto per tutto](../abilita/tutto-per-tutto.md) e [Colpo doppio](../abilita/colpo-doppio.md) (danno ×2).
13. **Esplosione**: se l'attacco fa scattare un'esplosione, si aggiunge il suo danno fisso (vedi sotto).

Per provare tutto senza rischi c'è il **Manichino** (`/dummy`), che usa lo stesso calcolo.

## Gli stati del mostro

Gli stati si applicano con le combo delle armi, con le armi che hanno lo **Status** (nella tabella delle armi), e con gli effetti sul critico delle armi.
Uno stato già attivo non si riapplica (veleno e sanguinamento invece si accumulano a stack).

| Stato | Effetto | Quanto dura |
|---|---|---|
| **Veleno** | a ogni attacco di chiunque, danno extra pari allo **0,1%** della vita massima del mostro per ogni stack; ogni colpo che avvelena aggiunge uno stack (massimo **5**, cioè 0,5%; dalla 0.12) | fino alla fine del mostro |
| **Sanguinamento** | ogni stack aggiunge a **tutti i colpi successivi** l'**1% del danno del colpo** che l'ha applicato; massimo **10** stack, poi il nuovo sostituisce il più vecchio (dalla 0.12) | fino alla fine del mostro |
| **Paralisi** | il mostro non contrattacca e chi lo colpisce ha **affinità +5** (dalla 0.12) | **2 attacchi** |
| **KO** | il mostro non contrattacca e i colpi fanno **×1,05**; il KO del Martello (colpi 1-2) allunga di 1 minuto il tempo prima della fuga | **2 attacchi** |
| **Fatica** | difesa del mostro **−10%** | **2 attacchi** (dalla 0.12; prima 3) |
| **Sonno** | il prossimo colpo fa danno **×2**, poi il mostro si sveglia; non contrattacca | 1 attacco |
| **Esplosione** | ogni **3 colpi d'esplosione** scatta un'esplosione: **3%** della vita massima del mostro come danno fisso (niente difesa né critico) | subito |
| **Ryuki** (Tonfa) | difesa del mostro **−5%** (dalla 0.12; prima −10%), già dal colpo che lo applica | fino alla fine del mostro |

- Gli attacchi che contano sono quelli di **tutti** i cacciatori, non solo di chi ha applicato lo stato.
- **Soglia di tolleranza** (paralisi, KO, fatica, sonno, esplosione): la prima volta lo stato entra subito; dopo, il mostro resiste: per riapplicarlo servono **3 colpi** che lo infliggono, poi **6**, poi **12**, e così via (il doppio ogni volta). Nel registro compare "Il mostro resiste: paralisi 1/3". I colpi mentre lo stato è attivo non contano.
- Per l'**esplosione** la soglia si aggiunge ai 3 colpi: la prima dopo 3 colpi d'esplosione, la seconda dopo altri 6, poi 9, 15, 27…
- [Status up](../abilita/status-up.md): veleno e sanguinamento ×1,25 / 1,5 / 1,8 (fino a ×2,4 con l'[Essenza del Seregios](../abilita/essenza-del-seregios.md)); la soglia di tolleranza scende di 1 colpo; paralisi e fatica durano 1 attacco in più (2 dal livello 4).
- **Armi con Status**: il primo colpo di ogni cacciatore avvelena sempre il mostro; poi la percentuale di Status di quell'arma è la probabilità, a ogni attacco, di paralizzare o addormentare. Con le Doppie lame si tira a ogni colpo dell'attacco. [Attacco Status](../abilita/attacco-status.md) (dalla 0.12) alza questa percentuale.
- Dalla 0.12 le abilità *Attacco paralisi / veleno / fatica / sonno* rendono più probabile il loro stato quando un'arma ne sceglie uno a caso (peso 1,5 invece di 1).

Nel messaggio della caccia, accanto al danno, c'è anche quanto ne hanno fatto veleno e sanguinamento (es. "5.000 danni (critico, di cui 1.200 veleno e 40 sanguinamento)"). Con [Tutto per tutto](../abilita/tutto-per-tutto.md) veleno e sanguinamento si applicano una volta sola.

### Le sigle sotto la vita del mostro

Sotto la barra della vita del mostro compaiono gli stati attivi, in breve:

| Sigla | Significato |
|---|---|
| Par N | paralizzato, per altri N attacchi |
| Slp | addormentato |
| Ko N | KO, per altri N attacchi |
| Stn N | affaticato, per altri N attacchi |
| Vln N | avvelenato, con N stack |
| Bld N | sanguina, con N stack |
| Ryu | ryuki |
| Svr | parte recisa |
| Brk | testa rotta |
| Esp N | esplosione in carica: N colpi d'esplosione già messi a segno |

## Parti del mostro

Ogni attacco ha il **10%** di rompere una parte del mostro. Ogni parte si rompe **una volta sola per mostro** e il premio va a tutti quelli che l'hanno colpito.

| Parte | Armi | Premio |
|---|---|---|
| **Parte recisa** | armi da taglio: Spadone, Spada e scudo, Doppie lame, Lancia, Spada lunga, Lama caricata, Spadascia, Lancia-fucile, Tonfa | **2 materiali in più** a testa, allo scalco oppure anche se il mostro scappa ("La parte recisa resta alla Gilda"); valgono le regole normali del bottino, sui bersagli delle missioni ×2 |
| **Testa rotta** | armi contundenti: Martello, Corno da caccia, Tonfa | esperienza e zenny dell'uccisione **+5%** per tutti |

Il Tonfa può fare entrambe le cose. Una parte già rotta non si può rompere di nuovo. Nel messaggio della caccia compare "parte recisa" o "testa rotta".

## Palla pittura

Si compra al [Mercato](../mercato/index.md) (massimo 3 al giorno) e si lancia con 🎒 **Oggetti** sul mostro della caccia, dopo averlo attaccato, e dalla 0.12 solo negli **ultimi 2 minuti** prima della fuga. Il mostro resta marchiato (ne basta una per tutta la squadra): se **scappa**, la prossima volta che compare torna **com'era quando è scappato** (vita, stati, bonus del Corno, parti rotte; dalla 0.12, prima solo −10% di vita), mentre i cacciatori ripartono con vita e stamina piene. Un mostro tornato così non si può marchiare di nuovo. La testa rotta dà comunque +5% di esperienza e zenny all'uccisione; la parte recisa invece non dà più materiali, perché li ha già dati alla prima fuga. Non funziona sui bersagli delle missioni.

## Il contrattacco

Dopo ogni tuo attacco il mostro contrattacca (se non è morto). **Non contrattacca** se all'inizio del tuo attacco era in **KO**, **paralizzato** o **addormentato**.

- danno = **attacco del mostro − la tua difesa** (minimo 0);
- l'[Essenza del Kushala Daora](../abilita/essenza-del-kushala-daora.md) abbassa l'attacco del mostro per tutta la squadra;
- [Guardia](../abilita/guardia.md) e l'[Essenza del Fatalis](../abilita/essenza-del-fatalis.md) riducono il danno;
- la Lancia lo riduce del 7%, l'Arco ha il 30% di schivarlo, il bonus difesa del Corno, l'estratto giallo del Falcione e lo scudo della Lama caricata alzano la difesa;
- [Evasione](../abilita/evasione.md): probabilità di non subire danni;
- [Tenacia](../abilita/tenacia.md): una volta per mostro, un colpo letale ti lascia a 1 di vita;
- [Recupero](../abilita/recupero.md): dopo ogni tuo attacco, prima del contrattacco (anche se il mostro non contrattacca), recuperi una parte della vita.

A 0 vita sei fuori fino al prossimo mostro, ma tieni le ricompense per i danni già fatti.
