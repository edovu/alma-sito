# Corno da caccia

Arma contundente. Due note e poi un recital: il recital è il colpo più forte e dà un buff a tutta la squadra (attacco, critico o difesa secondo le note).

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 115) con **Corno da caccia Osso VI** (attacco ×1,772), il primo colpo della combo (×1,4) vale 115 × 1,772 × 1,4 ≈ **285**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

**Due note e poi un recital**, che dà un bonus a tutta la squadra.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,4 | nota a caso: rossa, blu o bianca |
| 2 | ×1,4 | seconda nota a caso |
| 3 – recital | ×2,2 | bonus per tutta la squadra fino alla fine del mostro |

| Note | Bonus di squadra |
|---|---|
| due rosse | attacco +15% |
| due blu | affinità +15 |
| rossa e bianca | attacco +10% |
| blu e bianca | affinità +10 |
| rossa e blu | attacco +10% e affinità +10 |
| due bianche | difesa +10% |

- L'ordine delle note non conta.
- I bonus **non si sommano**: per ogni tipo (attacco, affinità, difesa) resta il più forte fino alla fine del mostro; tipi diversi convivono.
- **Critico**: manda il mostro KO (con la soglia di tolleranza, vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro d'orchestra](../abilita/maestro-d-orchestra.md) raddoppia i bonus (+20%, o +30% con due note uguali); con [Maestro del Ko](../abilita/maestro-del-ko.md) anche il recital manda il mostro KO.
- [Incoraggiare](../abilita/incoraggiare.md) aumenta il danno del Corno quando un bonus è attivo.

## Armi

Si parte da un grado I qualsiasi, per esempio **Corno da caccia Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t5"><title id="alb-t5">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Corno da caccia Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Corno da caccia Osso I |
| Corno da caccia Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×7<br>Minerale di ferro ×5 | 1.601 | Corno da caccia Osso II |
| Corno da caccia Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×17<br>Cristallo terra ×11 | 2.648 | Corno da caccia Osso III |
| Corno da caccia Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×21<br>Cristallo terra ×14 | 3.818 | Corno da caccia Osso IV |
| Corno da caccia Osso VI | +77% | — | — | — | — | — | Cephalos: Scaglia ×26<br>Cristallo terra ×16<br>Ticket sfida I ×1 | 5.091 | Corno da caccia Osso V |
| Corno da caccia Osso VII | +95% | — | — | — | — | — | Cephalos: Scaglia ×36<br>Cristallo terra ×22<br>Ticket sfida VI ×1 | 6.364 | Corno da caccia Osso VI |
| Corno da caccia Osso VIII | +114% | — | — | — | — | — | Cephalos: Scaglia ×51<br>Cristallo terra ×31<br>Ticket sfida VI ×1 | 7.637 | Corno da caccia Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Corno da caccia Ferro II | +34% | — | — | — | — | — | Dosbiscus ×16<br>Insetto ercole ×16<br>Minerale di machalite ×8 | 14.416 | Corno da caccia Ferro I |
| Corno da caccia Ferro III | +48% | — | — | — | — | — | Dosbiscus ×25<br>Mosca corno ×25<br>Minerale di dragonite ×13 | 24.291 | Corno da caccia Ferro II |
| Corno da caccia Ferro IV | +64% | — | — | — | — | — | Grancorno ×57<br>Scarabeo farfalla ×57<br>Minerale di dragonite ×29 | 35.361 | Corno da caccia Ferro III |
| Corno da caccia Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×70<br>Insetto drago ×70<br>Minerale di carbalite ×36 | 47.423 | Corno da caccia Ferro IV |
| Corno da caccia Ferro VI | +101% | — | — | — | — | — | Erba lunare ×85<br>Insetto drago ×85<br>Ticket sfida II ×1 | 60.344 | Corno da caccia Ferro V |
| Corno da caccia Ferro VII | +123% | — | — | — | — | — | Erba lunare ×119<br>Insetto drago ×119<br>Ticket sfida VI ×1 | 73.265 | Corno da caccia Ferro VI |
| Corno da caccia Ferro VIII | +146% | — | — | — | — | — | Erba lunare ×167<br>Insetto drago ×167<br>Ticket sfida VI ×1 | 86.186 | Corno da caccia Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Corno da caccia Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×12<br>Minerale di dragonite ×8 | 34.932 | Corno da caccia Brutale I |
| Corno da caccia Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×27<br>Minerale di meldspar ×17 | 57.891 | Corno da caccia Brutale II |
| Corno da caccia Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×79<br>Nargacuga: Zanna ×157<br>Minerale di fucium ×46 | 83.543 | Corno da caccia Brutale III |
| Corno da caccia Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×123<br>Diablos nera: Guscio ×245<br>Minerale di eltalite ×70 | 111.442 | Corno da caccia Brutale IV |
| Corno da caccia Brutale VI | +121% | -20% | — | — | — | — | Monoblos bianco: Gemma ×55<br>Monoblos bianco: Corno ×179<br>Ticket sfida III ×1 | 141.294 | Corno da caccia Brutale V |
| Corno da caccia Brutale VII | +145% | -20% | — | — | — | — | Monoblos bianco: Gemma ×77<br>Monoblos bianco: Corno ×251<br>Ticket sfida VI ×1 | 171.146 | Corno da caccia Brutale VI |
| Corno da caccia Brutale VIII | +171% | -20% | — | — | — | — | Monoblos bianco: Gemma ×108<br>Monoblos bianco: Corno ×351<br>Ticket sfida VI ×1 | 200.998 | Corno da caccia Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Tuono I | +110% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×14<br>Khezu: Pelle ×28<br>Kirin: Pelliccia ×28 | 30.722 | — |
| Corno da caccia Tuono II | +160% | — | — | — | — | 15% | Kirin: Pelliccia ×84<br>Kirin: Criniera ×168<br>Minerale di fucium ×46 | 83.543 | Corno da caccia Tuono I |
| Corno da caccia Tuono III | +222% | — | — | — | — | 15% | Astalos: Membrana ×186<br>Astalos: Scaglia ×371<br>Minerale di firestone ×102 | 147.479 | Corno da caccia Tuono II |
| Corno da caccia Tuono IV | +298% | — | — | — | — | 15% | Zinogre: Pelo ×322<br>Zinogre: Artiglio ×644<br>Minerale di ultimas ×172 | 219.737 | Corno da caccia Tuono III |
| Corno da caccia Tuono V | +393% | — | — | — | — | 15% | Khezu rosso: Gemma ×557<br>Khezu rosso: Pelle ×1.110<br>Minerale di ultimas ×263 | 298.827 | Corno da caccia Tuono IV |
| Corno da caccia Tuono VI | +511% | — | — | — | — | 15% | Rajang furioso: Gemma ×798<br>Rajang furioso: Pelle ×1.593<br>Ticket sfida IV ×1 | 383.798 | Corno da caccia Tuono V |
| Corno da caccia Tuono VII | +656% | — | — | — | — | 15% | Rajang furioso: Gemma ×1.117<br>Rajang furioso: Pelle ×2.230<br>Ticket sfida VI ×1 | 468.769 | Corno da caccia Tuono VI |
| Corno da caccia Tuono VIII | +836% | — | — | — | — | 15% | Rajang furioso: Gemma ×1.564<br>Rajang furioso: Pelle ×3.122<br>Ticket sfida VI ×1 | 553.740 | Corno da caccia Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Il Ferro -5% di attacco; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Status I | +15% | — | — | — | 10% | — | Iodrome: Pelle ×8<br>Minerale di dragonite ×5 | 26.657 | — |
| Corno da caccia Status II | +27% | — | — | — | 16% | — | Gypceros: Cresta ×24<br>Gypceros: Pelle ×48<br>Minerale di fucium ×11 | 78.221 | Corno da caccia Status I |
| Corno da caccia Status III | +41% | — | — | — | 21% | — | Nerscylla: Seta ×53<br>Nerscylla: Carapace ×106<br>Minerale di firestone ×29 | 141.294 | Corno da caccia Status II |
| Corno da caccia Status IV | +56% | — | — | — | 27% | — | Malfestio: Piuma ×92<br>Malfestio: Becco ×184<br>Minerale di ultimas ×49 | 212.868 | Corno da caccia Status III |
| Corno da caccia Status V | +73% | — | — | — | 33% | — | Chameleos: Gemma ×144<br>Chameleos: Coda ×288<br>Minerale di ultimas ×75 | 291.383 | Corno da caccia Status IV |
| Corno da caccia Status VI | +91% | — | — | — | 39% | — | Najarala: Gemma ×228<br>Najarala: Scaglia ×455<br>Ticket sfida IV ×1 | 375.850 | Corno da caccia Status V |
| Corno da caccia Status VII | +112% | — | — | — | 44% | — | Najarala: Gemma ×319<br>Najarala: Scaglia ×637<br>Ticket sfida VI ×1 | 460.317 | Corno da caccia Status VI |
| Corno da caccia Status VIII | +134% | — | — | — | 50% | — | Najarala: Gemma ×447<br>Najarala: Scaglia ×892<br>Ticket sfida VI ×1 | 544.784 | Corno da caccia Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Marea I | +110% | — | +20% | — | — | — | Ceanataur: Artiglio ×21<br>Daimyo Hermitaur: Chela ×42<br>Ludroth Reale: Criniera ×42 | 41.501 | — |
| Corno da caccia Marea II | +160% | — | +20% | — | — | — | Ludroth Reale: Criniera ×105<br>Ludroth Reale: Scaglia ×210<br>Minerale di eltalite ×46 | 100.034 | Corno da caccia Marea I |
| Corno da caccia Marea III | +222% | — | +20% | — | — | — | Gobul: Esca ×217<br>Gobul: Pelle ×434<br>Minerale di allfire ×112 | 169.654 | Corno da caccia Marea II |
| Corno da caccia Marea IV | +298% | — | +20% | — | — | — | Mizutsune: Scaglia ×364<br>Mizutsune: Pinna ×725<br>Minerale di ultimas ×193 | 247.764 | Corno da caccia Marea III |
| Corno da caccia Marea V | +393% | — | +20% | — | — | — | Plesioth verde: Gemma ×557<br>Plesioth verde: Squama ×1.110<br>Cristallo dell'aurora ×287 | 332.920 | Corno da caccia Marea IV |
| Corno da caccia Marea VI | +511% | — | +20% | — | — | — | Amatsu: Gemma ×858<br>Amatsu: Pleura ×1.715<br>Ticket sfida IV ×1 | 424.175 | Corno da caccia Marea V |
| Corno da caccia Marea VII | +656% | — | +20% | — | — | — | Amatsu: Gemma ×1.201<br>Amatsu: Pleura ×2.401<br>Ticket sfida VI ×1 | 515.430 | Corno da caccia Marea VI |
| Corno da caccia Marea VIII | +836% | — | +20% | — | — | — | Amatsu: Gemma ×1.682<br>Amatsu: Pleura ×3.361<br>Ticket sfida VI ×1 | 606.685 | Corno da caccia Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×10,70 all'VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Fiamma I | +140% | — | — | — | — | — | Rathalos azzurro: Gemma ×21<br>Uragaan: Mento ×42<br>Gravios nero: Midollo ×42 | 53.066 | — |
| Corno da caccia Fiamma II | +197% | — | — | — | — | — | Brachydios: Melma ×105<br>Brachydios: Scaglia ×210<br>Minerale di eltalite ×56 | 114.344 | Corno da caccia Fiamma I |
| Corno da caccia Fiamma III | +268% | — | — | — | — | — | Rathian dorata: Ala ×249<br>Rathian dorata: Scaglia ×494<br>Minerale di allfire ×112 | 185.973 | Corno da caccia Fiamma II |
| Corno da caccia Fiamma IV | +355% | — | — | — | — | — | Rathalos argentato: Corazza ×403<br>Rathalos argentato: Scaglia ×805<br>Minerale di ultimas ×193 | 265.715 | Corno da caccia Fiamma III |
| Corno da caccia Fiamma V | +464% | — | — | — | — | — | Akantor: Gemma ×606<br>Akantor: Mascella ×1.211<br>Cristallo dell'aurora ×312 | 352.266 | Corno da caccia Fiamma IV |
| Corno da caccia Fiamma VI | +598% | — | — | — | — | — | Lunastra: Gemma ×858<br>Lunastra: Criniera ×1.715<br>Ticket sfida V ×1 | 444.751 | Corno da caccia Fiamma V |
| Corno da caccia Fiamma VII | +764% | — | — | — | — | — | Lunastra: Gemma ×1.201<br>Lunastra: Criniera ×2.401<br>Ticket sfida VI ×1 | 537.236 | Corno da caccia Fiamma VI |
| Corno da caccia Fiamma VIII | +970% | — | — | — | — | — | Lunastra: Gemma ×1.682<br>Lunastra: Criniera ×3.361<br>Ticket sfida VI ×1 | 629.721 | Corno da caccia Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Gelo I | +110% | +25% | — | — | — | — | Gammoth: Gemma ×28<br>Blangonga rame: Pelle ×56<br>Kushala Daora ruggine: Piastra ×56 | 78.221 | — |
| Corno da caccia Gelo II | +160% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×126<br>Kushala Daora ruggine: Scaglia ×252<br>Minerale di firestone ×67 | 141.294 | Corno da caccia Gelo I |
| Corno da caccia Gelo III | +222% | +25% | — | — | — | — | Akantor: Mascella ×249<br>Akantor: Scaglia ×494<br>Minerale di ultimas ×130 | 212.868 | Corno da caccia Gelo II |
| Corno da caccia Gelo IV | +298% | +25% | — | — | — | — | Lunastra: Criniera ×445<br>Lunastra: Scaglia ×886<br>Minerale di ultimas ×207 | 291.383 | Corno da caccia Gelo III |
| Corno da caccia Gelo V | +393% | +25% | — | — | — | — | Ukanlos: Gemma ×606<br>Ukanlos: Zanna ×1.211<br>Cristallo dell'aurora ×312 | 375.850 | Corno da caccia Gelo IV |
| Corno da caccia Gelo VI | +511% | +25% | — | — | — | — | Shagaru Magala: Gemma ×921<br>Shagaru Magala: Mantello ×1.838<br>Ticket sfida V ×1 | 465.576 | Corno da caccia Gelo V |
| Corno da caccia Gelo VII | +656% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.289<br>Shagaru Magala: Mantello ×2.573<br>Ticket sfida VI ×1 | 555.302 | Corno da caccia Gelo VI |
| Corno da caccia Gelo VIII | +836% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.805<br>Shagaru Magala: Mantello ×3.602<br>Ticket sfida VI ×1 | 645.028 | Corno da caccia Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Drago I | +110% | — | — | 1 | — | — | Chameleos: Gemma ×42<br>Gore Magala: Corno ×84<br>Valstrax: Scaglia ×84 | 135.179 | — |
| Corno da caccia Drago II | +160% | — | — | 1 | — | — | Valstrax: Scaglia ×168<br>Valstrax: Membrana ×336<br>Minerale di allfire ×84 | 200.986 | Corno da caccia Drago I |
| Corno da caccia Drago III | +222% | — | — | 1 | — | — | Deviljho: Zanna ×308<br>Deviljho: Scaglia ×616<br>Minerale di ultimas ×154 | 272.986 | Corno da caccia Drago II |
| Corno da caccia Drago IV | +298% | — | — | 2 | — | — | Alatreon: Placca ×483<br>Alatreon: Scaglia ×966<br>Cristallo dell'aurora ×249 | 350.319 | Corno da caccia Drago III |
| Corno da caccia Drago V | +393% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×707<br>Lao-Shan Lung: Roccia ×1.414<br>Cristallo dell'aurora ×357 | 432.375 | Corno da caccia Drago IV |
| Corno da caccia Drago VI | +511% | — | — | 2 | — | — | Shen Gaoren: Gemma ×980<br>Shen Gaoren: Corazza ×1.960<br>Ticket sfida V ×1 | 518.697 | Corno da caccia Drago V |
| Corno da caccia Drago VII | +656% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.372<br>Shen Gaoren: Corazza ×2.744<br>Ticket sfida VI ×1 | 605.019 | Corno da caccia Drago VI |
| Corno da caccia Drago VIII | +836% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.921<br>Shen Gaoren: Corazza ×3.842<br>Ticket sfida VI ×1 | 691.341 | Corno da caccia Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Corno da caccia Antico I | +130% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×384<br>Fatalis: Occhio ×768<br>Cristallo dell'aurora ×168 | 546.898 | — |
| Corno da caccia Antico II | +186% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×612<br>Fatalis: Occhio ×1.224<br>Cristallo eterno ×288 | 573.268 | Corno da caccia Antico I |
| Corno da caccia Antico III | +256% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×954<br>Fatalis cremisi: Corno ×1.902<br>Cristallo eterno ×462 | 599.958 | Corno da caccia Antico II |
| Corno da caccia Antico IV | +343% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.242<br>Fatalis cremisi: Corno ×2.484<br>Cristallo eterno ×618 | 626.959 | Corno da caccia Antico III |
| Corno da caccia Antico V | +451% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.644<br>Fatalis bianco: Mantello ×3.288<br>Cristallo eterno ×816 | 654.265 | Corno da caccia Antico IV |
| Corno da caccia Antico VI | +585% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.998<br>Fatalis bianco: Mantello ×3.990<br>Ticket sfida V ×1 | 681.869 | Corno da caccia Antico V |
| Corno da caccia Antico VII | +752% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.797<br>Fatalis bianco: Mantello ×5.586<br>Ticket sfida VI ×1 | 709.473 | Corno da caccia Antico VI |
| Corno da caccia Antico VIII | +960% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×3.916<br>Fatalis bianco: Mantello ×7.820<br>Ticket sfida VI ×1 | 737.077 | Corno da caccia Antico VII |

</div>


## Gemme Maestro e Dio

Dal livello 400. Valgono **solo con un'arma Corno da caccia**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.

| Gemma | Abilità | Gemme richieste | Zenny |
|---|---|---|---|
| [Gemma Maestro del Corno da caccia I](../oggetti/gemma-maestro-del-corno-da-caccia-i.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Attacco forte III](../oggetti/gemma-attacco-forte-iii.md) ×10<br>[Gemma Adrenalina III](../oggetti/gemma-adrenalina-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Corno da caccia II](../oggetti/gemma-maestro-del-corno-da-caccia-ii.md) | [Lampo](../abilita/lampo.md) +2, [Lupo solitario](../abilita/lupo-solitario.md) +3 | [Gemma Lupo solitario III](../oggetti/gemma-lupo-solitario-iii.md) ×10<br>[Gemma Lampo II](../oggetti/gemma-lampo-ii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Corno da caccia III](../oggetti/gemma-maestro-del-corno-da-caccia-iii.md) | [Furia](../abilita/furia.md) +3, [Pazienza](../abilita/pazienza.md) +1 | [Gemma Pazienza I](../oggetti/gemma-pazienza-i.md) ×10<br>[Gemma Furia III](../oggetti/gemma-furia-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Corno da caccia IV](../oggetti/gemma-maestro-del-corno-da-caccia-iv.md) | [Anormalità](../abilita/anormalita.md) +3, [Recupero](../abilita/recupero.md) +3 | [Gemma Anormalità III](../oggetti/gemma-anormalita-iii.md) ×10<br>[Gemma Recupero III](../oggetti/gemma-recupero-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Corno da caccia V](../oggetti/gemma-maestro-del-corno-da-caccia-v.md) | [Fomentare](../abilita/fomentare.md) +2, [Scherma](../abilita/scherma.md) +3 | [Gemma Scherma III](../oggetti/gemma-scherma-iii.md) ×10<br>[Gemma Fomentare II](../oggetti/gemma-fomentare-ii.md) ×10 | 33.333.333 |
| [Gemma Dio del Corno da caccia](../oggetti/gemma-dio-del-corno-da-caccia.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Anormalità](../abilita/anormalita.md) +3, [Scherma](../abilita/scherma.md) +3, [Fomentare](../abilita/fomentare.md) +2, [Recupero](../abilita/recupero.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Maestro del Corno da caccia I](../oggetti/gemma-maestro-del-corno-da-caccia-i.md) ×1<br>[Gemma Maestro del Corno da caccia II](../oggetti/gemma-maestro-del-corno-da-caccia-ii.md) ×1<br>[Gemma Maestro del Corno da caccia III](../oggetti/gemma-maestro-del-corno-da-caccia-iii.md) ×1<br>[Gemma Maestro del Corno da caccia IV](../oggetti/gemma-maestro-del-corno-da-caccia-iv.md) ×1<br>[Gemma Maestro del Corno da caccia V](../oggetti/gemma-maestro-del-corno-da-caccia-v.md) ×1 | 166.666.665 |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
