# Lama caricata

Arma da taglio. Carica scudo e lama e poi scarica; un critico sulla scarica la trasforma in ascia.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro**, poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 115) con **Lama caricata Osso VI** (attacco ×1,287), il primo colpo della combo (×1,3) vale 115 × 1,287 × 1,3 ≈ **192**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Giro di **3 colpi**: carica lo scudo, carica la lama, scarica.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,3 | **scudo carico**: difesa +10% |
| 2 | ×1,3 | **lama carica**: da qui +5% a tutti i colpi |
| 3 – scarica | ×2,6 | |

- **Critico sulla scarica**: la lama diventa un'**ascia caricata** per 3 colpi, ognuno ×1,8 con 3-5 fiale (+2% ciascuna); il 3° colpo dell'ascia fa +15%. Poi lama e scudo si scaricano e si riparte dal colpo 1.
- [Carica su](../abilita/carica-su.md) +0,25 alla scarica; [Cartucciera](../abilita/cartucciera.md) +0,25/+0,5 alla scarica.

## Armi

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Osso I | +10% | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Lama caricata Osso II | +12% | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Lama caricata Osso I |
| Lama caricata Osso III | +17% | — | — | — | — | Velociprey: Scaglia ×7<br>Minerale di ferro ×5 | 1.601 | Lama caricata Osso II |
| Lama caricata Osso IV | +20% | — | — | — | — | Remobra: Pelle ×17<br>Cristallo terra ×11 | 2.648 | Lama caricata Osso III |
| Lama caricata Osso V | +23% | — | — | — | — | Hornetaur: Carapace ×21<br>Cristallo terra ×14 | 3.818 | Lama caricata Osso IV |
| Lama caricata Osso VI | +29% | — | — | — | — | Cephalos: Scaglia ×26<br>Cristallo terra ×16<br>Ticket sfida I ×1 | 5.091 | Lama caricata Osso V |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria, più forte dell'iniziale.* Si sblocca dal ramo Iniziale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Ferro I | +22% | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | Lama caricata Osso III |
| Lama caricata Ferro II | +26% | — | — | — | — | Dosbiscus ×16<br>Insetto ercole ×16<br>Minerale di machalite ×8 | 14.416 | Lama caricata Ferro I |
| Lama caricata Ferro III | +31% | — | — | — | — | Dosbiscus ×25<br>Mosca corno ×25<br>Minerale di dragonite ×13 | 24.291 | Lama caricata Ferro II |
| Lama caricata Ferro IV | +37% | — | — | — | — | Grancorno ×57<br>Scarabeo farfalla ×57<br>Minerale di dragonite ×29 | 35.361 | Lama caricata Ferro III |
| Lama caricata Ferro V | +42% | — | — | — | — | Tarassaco prismatico ×70<br>Insetto drago ×70<br>Minerale di carbalite ×36 | 47.423 | Lama caricata Ferro IV |
| Lama caricata Ferro VI | +48% | — | — | — | — | Erba lunare ×85<br>Insetto drago ×85<br>Ticket sfida II ×1 | 60.344 | Lama caricata Ferro V |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: tanto attacco, critico negativo.* Si sblocca dal ramo Iniziale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Brutale I | +44% | -20% | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | Lama caricata Osso VI |
| Lama caricata Brutale II | +55% | -20% | — | — | — | Tetsucabra: Pelle ×12<br>Minerale di dragonite ×8 | 34.932 | Lama caricata Brutale I |
| Lama caricata Brutale III | +66% | -20% | — | — | — | Tigrex: Scaglia ×27<br>Minerale di meldspar ×17 | 57.891 | Lama caricata Brutale II |
| Lama caricata Brutale IV | +79% | -20% | — | — | — | Nargacuga: Pelle ×79<br>Nargacuga: Zanna ×157<br>Minerale di fucium ×46 | 83.543 | Lama caricata Brutale III |
| Lama caricata Brutale V | +92% | -20% | — | — | — | Diablos nera: Corno ×123<br>Diablos nera: Guscio ×245<br>Minerale di eltalite ×70 | 111.442 | Lama caricata Brutale IV |
| Lama caricata Brutale VI | +128% | -20% | — | — | — | Monoblos bianco: Gemma ×55<br>Monoblos bianco: Corno ×179<br>Ticket sfida III ×1 | 141.294 | Lama caricata Brutale V |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: più affinità (+5) e critico (+0,1).* Si sblocca dal ramo Fattoria.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Fulmine I | +57% | +20% | +30% | — | — | Grande Insetto Tuono: Nucleo tonante ×14<br>Khezu: Pelle ×28<br>Kirin: Pelliccia ×28 | 30.722 | Lama caricata Ferro VI |
| Lama caricata Fulmine II | +84% | +20% | +30% | — | — | Kirin: Pelliccia ×84<br>Kirin: Criniera ×168<br>Minerale di fucium ×46 | 83.543 | Lama caricata Fulmine I |
| Lama caricata Fulmine III | +116% | +20% | +30% | — | — | Astalos: Membrana ×186<br>Astalos: Scaglia ×371<br>Minerale di firestone ×102 | 147.479 | Lama caricata Fulmine II |
| Lama caricata Fulmine IV | +154% | +20% | +30% | — | — | Zinogre: Pelo ×322<br>Zinogre: Artiglio ×644<br>Minerale di ultimas ×172 | 219.737 | Lama caricata Fulmine III |
| Lama caricata Fulmine V | +221% | +20% | +30% | — | — | Khezu rosso: Gemma ×557<br>Khezu rosso: Pelle ×1.110<br>Minerale di ultimas ×263 | 298.827 | Lama caricata Fulmine IV |
| Lama caricata Fulmine VI | +302% | +20% | +30% | — | — | Rajang furioso: Gemma ×798<br>Rajang furioso: Pelle ×1.593<br>Ticket sfida IV ×1 | 383.798 | Lama caricata Fulmine V |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Attacco più basso; avvelena sempre il mostro al primo colpo del giocatore, poi la % (10-20) vale per paralisi e sonno.* Si sblocca dal ramo Iniziale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Status I | +30% | — | — | — | 10% | Iodrome: Pelle ×8<br>Minerale di dragonite ×5 | 26.657 | Lama caricata Osso VI |
| Lama caricata Status II | +52% | — | — | — | 12% | Gypceros: Cresta ×24<br>Gypceros: Pelle ×48<br>Minerale di fucium ×11 | 78.221 | Lama caricata Status I |
| Lama caricata Status III | +79% | — | — | — | 14% | Nerscylla: Seta ×53<br>Nerscylla: Carapace ×106<br>Minerale di firestone ×29 | 141.294 | Lama caricata Status II |
| Lama caricata Status IV | +110% | — | — | — | 16% | Malfestio: Piuma ×92<br>Malfestio: Becco ×184<br>Minerale di ultimas ×49 | 212.868 | Lama caricata Status III |
| Lama caricata Status V | +166% | — | — | — | 18% | Chameleos: Gemma ×144<br>Chameleos: Coda ×288<br>Minerale di ultimas ×75 | 291.383 | Lama caricata Status IV |
| Lama caricata Status VI | +232% | — | — | — | 20% | Najarala: Gemma ×228<br>Najarala: Scaglia ×455<br>Ticket sfida IV ×1 | 375.850 | Lama caricata Status V |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico più alto (+0,2).* Si sblocca dal ramo Fattoria.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Marea I | +68% | +5% | +60% | — | — | Ceanataur: Artiglio ×21<br>Daimyo Hermitaur: Chela ×42<br>Ludroth Reale: Criniera ×42 | 41.501 | Lama caricata Ferro VI |
| Lama caricata Marea II | +98% | +5% | +60% | — | — | Ludroth Reale: Criniera ×105<br>Ludroth Reale: Scaglia ×210<br>Minerale di eltalite ×46 | 100.034 | Lama caricata Marea I |
| Lama caricata Marea III | +134% | +5% | +60% | — | — | Gobul: Esca ×217<br>Gobul: Pelle ×434<br>Minerale di allfire ×112 | 169.654 | Lama caricata Marea II |
| Lama caricata Marea IV | +177% | +5% | +60% | — | — | Mizutsune: Scaglia ×364<br>Mizutsune: Pinna ×725<br>Minerale di ultimas ×193 | 247.764 | Lama caricata Marea III |
| Lama caricata Marea V | +254% | +5% | +60% | — | — | Plesioth verde: Gemma ×557<br>Plesioth verde: Squama ×1.110<br>Cristallo dell'aurora ×287 | 332.920 | Lama caricata Marea IV |
| Lama caricata Marea VI | +345% | +5% | +60% | — | — | Amatsu: Gemma ×858<br>Amatsu: Pleura ×1.715<br>Ticket sfida IV ×1 | 424.175 | Lama caricata Marea V |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: attacco più alto (+20% sugli altri rami elementali).* Si sblocca dal ramo Brutale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Fiamma I | +187% | — | — | — | — | Rathalos azzurro: Gemma ×21<br>Uragaan: Mento ×42<br>Gravios nero: Midollo ×42 | 53.066 | Lama caricata Brutale VI |
| Lama caricata Fiamma II | +239% | — | — | — | — | Brachydios: Melma ×105<br>Brachydios: Scaglia ×210<br>Minerale di eltalite ×56 | 114.344 | Lama caricata Fiamma I |
| Lama caricata Fiamma III | +301% | — | — | — | — | Rathian dorata: Ala ×249<br>Rathian dorata: Scaglia ×494<br>Minerale di allfire ×112 | 185.973 | Lama caricata Fiamma II |
| Lama caricata Fiamma IV | +374% | — | — | — | — | Rathalos argentato: Corazza ×403<br>Rathalos argentato: Scaglia ×805<br>Minerale di ultimas ×193 | 265.715 | Lama caricata Fiamma III |
| Lama caricata Fiamma V | +505% | — | — | — | — | Akantor: Gemma ×606<br>Akantor: Mascella ×1.211<br>Cristallo dell'aurora ×312 | 352.266 | Lama caricata Fiamma IV |
| Lama caricata Fiamma VI | +662% | — | — | — | — | Lunastra: Gemma ×858<br>Lunastra: Criniera ×1.715<br>Ticket sfida V ×1 | 444.751 | Lama caricata Fiamma V |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità più alta (+10).* Si sblocca dal ramo Brutale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Gelo I | +139% | +40% | — | — | — | Gammoth: Gemma ×28<br>Blangonga rame: Pelle ×56<br>Kushala Daora ruggine: Piastra ×56 | 78.221 | Lama caricata Brutale VI |
| Lama caricata Gelo II | +181% | +40% | — | — | — | Kushala Daora ruggine: Piastra ×126<br>Kushala Daora ruggine: Scaglia ×252<br>Minerale di firestone ×67 | 141.294 | Lama caricata Gelo I |
| Lama caricata Gelo III | +229% | +40% | — | — | — | Akantor: Mascella ×249<br>Akantor: Scaglia ×494<br>Minerale di ultimas ×130 | 212.868 | Lama caricata Gelo II |
| Lama caricata Gelo IV | +286% | +40% | — | — | — | Lunastra: Criniera ×445<br>Lunastra: Scaglia ×886<br>Minerale di ultimas ×207 | 291.383 | Lama caricata Gelo III |
| Lama caricata Gelo V | +390% | +40% | — | — | — | Ukanlos: Gemma ×606<br>Ukanlos: Zanna ×1.211<br>Cristallo dell'aurora ×312 | 375.850 | Lama caricata Gelo IV |
| Lama caricata Gelo VI | +512% | +40% | — | — | — | Shagaru Magala: Gemma ×921<br>Shagaru Magala: Mantello ×1.838<br>Ticket sfida V ×1 | 465.576 | Lama caricata Gelo V |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: attacco e affinità più bassi, slot gemma 1-3.* Si sblocca dal ramo Iniziale.

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Drago I | +99% | -15% | — | 1 | — | Chameleos: Gemma ×42<br>Gore Magala: Corno ×84<br>Valstrax: Scaglia ×84 | 135.179 | Lama caricata Osso VI |
| Lama caricata Drago II | +131% | -15% | — | 1 | — | Valstrax: Scaglia ×168<br>Valstrax: Membrana ×336<br>Minerale di allfire ×84 | 200.986 | Lama caricata Drago I |
| Lama caricata Drago III | +168% | -15% | — | 2 | — | Deviljho: Zanna ×308<br>Deviljho: Scaglia ×616<br>Minerale di ultimas ×154 | 272.986 | Lama caricata Drago II |
| Lama caricata Drago IV | +211% | -15% | — | 2 | — | Alatreon: Placca ×483<br>Alatreon: Scaglia ×966<br>Cristallo dell'aurora ×249 | 350.319 | Lama caricata Drago III |
| Lama caricata Drago V | +290% | -15% | — | 3 | — | Lao-Shan Lung: Gemma ×707<br>Lao-Shan Lung: Roccia ×1.414<br>Cristallo dell'aurora ×357 | 432.375 | Lama caricata Drago IV |
| Lama caricata Drago VI | +383% | -15% | — | 3 | — | Shen Gaoren: Gemma ×980<br>Shen Gaoren: Corazza ×1.960<br>Ticket sfida V ×1 | 518.697 | Lama caricata Drago V |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Fatalis: la più forte, molto costosa; si crea da un qualunque VI elementale; il grado I fa almeno il 5% in più del VI elementale più forte.* Si sblocca dal ramo Drago VI (o Tuono, Acqua, Fuoco, Ghiaccio VI).

| Arma | Attacco | Affinità | Critico | Slot | Status | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|
| Lama caricata Fatalis I | +700% | +20% | +10% | — | — | Fatalis: Gemma ×384<br>Fatalis: Occhio ×768<br>Cristallo dell'aurora ×168 | 546.898 | Lama caricata Drago VI<br>o Lama caricata Fulmine VI<br>o Lama caricata Marea VI<br>o Lama caricata Fiamma VI<br>o Lama caricata Gelo VI |
| Lama caricata Fatalis II | +736% | +20% | +10% | — | — | Fatalis: Gemma ×612<br>Fatalis: Occhio ×1.224<br>Cristallo eterno ×288 | 573.268 | Lama caricata Fatalis I |
| Lama caricata Fatalis III | +773% | +20% | +10% | — | — | Fatalis cremisi: Gemma ×954<br>Fatalis cremisi: Corno ×1.902<br>Cristallo eterno ×462 | 599.958 | Lama caricata Fatalis II |
| Lama caricata Fatalis IV | +812% | +20% | +10% | — | — | Fatalis cremisi: Gemma ×1.242<br>Fatalis cremisi: Corno ×2.484<br>Cristallo eterno ×618 | 626.959 | Lama caricata Fatalis III |
| Lama caricata Fatalis V | +853% | +20% | +10% | — | — | Fatalis bianco: Gemma ×1.644<br>Fatalis bianco: Mantello ×3.288<br>Cristallo eterno ×816 | 654.265 | Lama caricata Fatalis IV |
| Lama caricata Fatalis VI | +895% | +20% | +10% | — | — | Fatalis bianco: Gemma ×1.998<br>Fatalis bianco: Mantello ×3.990<br>Ticket sfida V ×1 | 681.869 | Lama caricata Fatalis V |

</div>

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
