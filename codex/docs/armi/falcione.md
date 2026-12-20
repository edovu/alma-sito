# Falcione

Arma da taglio. Danno costante e alto a ogni colpo, con gli estratti che potenziano attacco, difesa e critico.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 115) con **Falcione Osso VI** (attacco ×1,772), il primo colpo della combo (×1,6) vale 115 × 1,772 × 1,6 ≈ **326**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Il Falcione raccoglie **estratti**: ogni colpo vale **×1,6**.

- A ogni attacco ottieni un estratto, che dura 5 attacchi. Un estratto che **non hai** è **5 volte** più probabile di uno già attivo: con un estratto attivo, riprendere lo stesso capita 1 volta su 11; senza estratti, ogni colore è 1 su 3.

| Estratto | Effetto |
|---|---|
| rosso | attacco +5% |
| giallo | difesa +5% contro i contrattacchi |
| bianco | affinità +5 |

- **Tutti e tre insieme**: diventano +10% ciascuno e durano 10 attacchi, e finché durano non arrivano estratti nuovi; in più, a ogni attacco, 33% di probabilità di un **estratto verde** che cura il **5%** della vita massima.
- **Critico**: avvelena il mostro (uno stack di veleno in più).

## Armi

Si parte da un grado I qualsiasi, per esempio **Falcione Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t8"><title id="alb-t8">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Falcione Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Falcione Osso I |
| Falcione Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×7<br>Minerale di ferro ×5 | 1.601 | Falcione Osso II |
| Falcione Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×17<br>Cristallo terra ×11 | 2.648 | Falcione Osso III |
| Falcione Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×21<br>Cristallo terra ×14 | 3.818 | Falcione Osso IV |
| Falcione Osso VI | +77% | — | — | — | — | — | Cephalos: Scaglia ×26<br>Cristallo terra ×16<br>Ticket sfida I ×1 | 5.091 | Falcione Osso V |
| Falcione Osso VII | +95% | — | — | — | — | — | Cephalos: Scaglia ×36<br>Cristallo terra ×22<br>Ticket sfida VI ×1 | 6.364 | Falcione Osso VI |
| Falcione Osso VIII | +114% | — | — | — | — | — | Cephalos: Scaglia ×51<br>Cristallo terra ×31<br>Ticket sfida VI ×1 | 7.637 | Falcione Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Falcione Ferro II | +34% | — | — | — | — | — | Dosbiscus ×16<br>Insetto ercole ×16<br>Minerale di machalite ×8 | 14.416 | Falcione Ferro I |
| Falcione Ferro III | +48% | — | — | — | — | — | Dosbiscus ×25<br>Mosca corno ×25<br>Minerale di dragonite ×13 | 24.291 | Falcione Ferro II |
| Falcione Ferro IV | +64% | — | — | — | — | — | Grancorno ×57<br>Scarabeo farfalla ×57<br>Minerale di dragonite ×29 | 35.361 | Falcione Ferro III |
| Falcione Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×70<br>Insetto drago ×70<br>Minerale di carbalite ×36 | 47.423 | Falcione Ferro IV |
| Falcione Ferro VI | +101% | — | — | — | — | — | Erba lunare ×85<br>Insetto drago ×85<br>Ticket sfida II ×1 | 60.344 | Falcione Ferro V |
| Falcione Ferro VII | +123% | — | — | — | — | — | Erba lunare ×119<br>Insetto drago ×119<br>Ticket sfida VI ×1 | 73.265 | Falcione Ferro VI |
| Falcione Ferro VIII | +146% | — | — | — | — | — | Erba lunare ×167<br>Insetto drago ×167<br>Ticket sfida VI ×1 | 86.186 | Falcione Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Falcione Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×12<br>Minerale di dragonite ×8 | 34.932 | Falcione Brutale I |
| Falcione Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×27<br>Minerale di meldspar ×17 | 57.891 | Falcione Brutale II |
| Falcione Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×79<br>Nargacuga: Zanna ×157<br>Minerale di fucium ×46 | 83.543 | Falcione Brutale III |
| Falcione Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×123<br>Diablos nera: Guscio ×245<br>Minerale di eltalite ×70 | 111.442 | Falcione Brutale IV |
| Falcione Brutale VI | +121% | -20% | — | — | — | — | Monoblos bianco: Gemma ×55<br>Monoblos bianco: Corno ×179<br>Ticket sfida III ×1 | 141.294 | Falcione Brutale V |
| Falcione Brutale VII | +145% | -20% | — | — | — | — | Monoblos bianco: Gemma ×77<br>Monoblos bianco: Corno ×251<br>Ticket sfida VI ×1 | 171.146 | Falcione Brutale VI |
| Falcione Brutale VIII | +171% | -20% | — | — | — | — | Monoblos bianco: Gemma ×108<br>Monoblos bianco: Corno ×351<br>Ticket sfida VI ×1 | 200.998 | Falcione Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Tuono I | +110% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×14<br>Khezu: Pelle ×28<br>Kirin: Pelliccia ×28 | 30.722 | — |
| Falcione Tuono II | +160% | — | — | — | — | 15% | Kirin: Pelliccia ×84<br>Kirin: Criniera ×168<br>Minerale di fucium ×46 | 83.543 | Falcione Tuono I |
| Falcione Tuono III | +222% | — | — | — | — | 15% | Astalos: Membrana ×186<br>Astalos: Scaglia ×371<br>Minerale di firestone ×102 | 147.479 | Falcione Tuono II |
| Falcione Tuono IV | +298% | — | — | — | — | 15% | Zinogre: Pelo ×322<br>Zinogre: Artiglio ×644<br>Minerale di ultimas ×172 | 219.737 | Falcione Tuono III |
| Falcione Tuono V | +393% | — | — | — | — | 15% | Khezu rosso: Gemma ×557<br>Khezu rosso: Pelle ×1.110<br>Minerale di ultimas ×263 | 298.827 | Falcione Tuono IV |
| Falcione Tuono VI | +511% | — | — | — | — | 15% | Rajang furioso: Gemma ×798<br>Rajang furioso: Pelle ×1.593<br>Ticket sfida IV ×1 | 383.798 | Falcione Tuono V |
| Falcione Tuono VII | +656% | — | — | — | — | 15% | Rajang furioso: Gemma ×1.117<br>Rajang furioso: Pelle ×2.230<br>Ticket sfida VI ×1 | 468.769 | Falcione Tuono VI |
| Falcione Tuono VIII | +836% | — | — | — | — | 15% | Rajang furioso: Gemma ×1.564<br>Rajang furioso: Pelle ×3.122<br>Ticket sfida VI ×1 | 553.740 | Falcione Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Il Ferro -5% di attacco; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Status I | +15% | — | — | — | 10% | — | Iodrome: Pelle ×8<br>Minerale di dragonite ×5 | 26.657 | — |
| Falcione Status II | +27% | — | — | — | 16% | — | Gypceros: Cresta ×24<br>Gypceros: Pelle ×48<br>Minerale di fucium ×11 | 78.221 | Falcione Status I |
| Falcione Status III | +41% | — | — | — | 21% | — | Nerscylla: Seta ×53<br>Nerscylla: Carapace ×106<br>Minerale di firestone ×29 | 141.294 | Falcione Status II |
| Falcione Status IV | +56% | — | — | — | 27% | — | Malfestio: Piuma ×92<br>Malfestio: Becco ×184<br>Minerale di ultimas ×49 | 212.868 | Falcione Status III |
| Falcione Status V | +73% | — | — | — | 33% | — | Chameleos: Gemma ×144<br>Chameleos: Coda ×288<br>Minerale di ultimas ×75 | 291.383 | Falcione Status IV |
| Falcione Status VI | +91% | — | — | — | 39% | — | Najarala: Gemma ×228<br>Najarala: Scaglia ×455<br>Ticket sfida IV ×1 | 375.850 | Falcione Status V |
| Falcione Status VII | +112% | — | — | — | 44% | — | Najarala: Gemma ×319<br>Najarala: Scaglia ×637<br>Ticket sfida VI ×1 | 460.317 | Falcione Status VI |
| Falcione Status VIII | +134% | — | — | — | 50% | — | Najarala: Gemma ×447<br>Najarala: Scaglia ×892<br>Ticket sfida VI ×1 | 544.784 | Falcione Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Marea I | +110% | — | +20% | — | — | — | Ceanataur: Artiglio ×21<br>Daimyo Hermitaur: Chela ×42<br>Ludroth Reale: Criniera ×42 | 41.501 | — |
| Falcione Marea II | +160% | — | +20% | — | — | — | Ludroth Reale: Criniera ×105<br>Ludroth Reale: Scaglia ×210<br>Minerale di eltalite ×46 | 100.034 | Falcione Marea I |
| Falcione Marea III | +222% | — | +20% | — | — | — | Gobul: Esca ×217<br>Gobul: Pelle ×434<br>Minerale di allfire ×112 | 169.654 | Falcione Marea II |
| Falcione Marea IV | +298% | — | +20% | — | — | — | Mizutsune: Scaglia ×364<br>Mizutsune: Pinna ×725<br>Minerale di ultimas ×193 | 247.764 | Falcione Marea III |
| Falcione Marea V | +393% | — | +20% | — | — | — | Plesioth verde: Gemma ×557<br>Plesioth verde: Squama ×1.110<br>Cristallo dell'aurora ×287 | 332.920 | Falcione Marea IV |
| Falcione Marea VI | +511% | — | +20% | — | — | — | Amatsu: Gemma ×858<br>Amatsu: Pleura ×1.715<br>Ticket sfida IV ×1 | 424.175 | Falcione Marea V |
| Falcione Marea VII | +656% | — | +20% | — | — | — | Amatsu: Gemma ×1.201<br>Amatsu: Pleura ×2.401<br>Ticket sfida VI ×1 | 515.430 | Falcione Marea VI |
| Falcione Marea VIII | +836% | — | +20% | — | — | — | Amatsu: Gemma ×1.682<br>Amatsu: Pleura ×3.361<br>Ticket sfida VI ×1 | 606.685 | Falcione Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×10,70 all'VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Fiamma I | +140% | — | — | — | — | — | Rathalos azzurro: Gemma ×21<br>Uragaan: Mento ×42<br>Gravios nero: Midollo ×42 | 53.066 | — |
| Falcione Fiamma II | +197% | — | — | — | — | — | Brachydios: Melma ×105<br>Brachydios: Scaglia ×210<br>Minerale di eltalite ×56 | 114.344 | Falcione Fiamma I |
| Falcione Fiamma III | +268% | — | — | — | — | — | Rathian dorata: Ala ×249<br>Rathian dorata: Scaglia ×494<br>Minerale di allfire ×112 | 185.973 | Falcione Fiamma II |
| Falcione Fiamma IV | +355% | — | — | — | — | — | Rathalos argentato: Corazza ×403<br>Rathalos argentato: Scaglia ×805<br>Minerale di ultimas ×193 | 265.715 | Falcione Fiamma III |
| Falcione Fiamma V | +464% | — | — | — | — | — | Akantor: Gemma ×606<br>Akantor: Mascella ×1.211<br>Cristallo dell'aurora ×312 | 352.266 | Falcione Fiamma IV |
| Falcione Fiamma VI | +598% | — | — | — | — | — | Lunastra: Gemma ×858<br>Lunastra: Criniera ×1.715<br>Ticket sfida V ×1 | 444.751 | Falcione Fiamma V |
| Falcione Fiamma VII | +764% | — | — | — | — | — | Lunastra: Gemma ×1.201<br>Lunastra: Criniera ×2.401<br>Ticket sfida VI ×1 | 537.236 | Falcione Fiamma VI |
| Falcione Fiamma VIII | +970% | — | — | — | — | — | Lunastra: Gemma ×1.682<br>Lunastra: Criniera ×3.361<br>Ticket sfida VI ×1 | 629.721 | Falcione Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Gelo I | +110% | +25% | — | — | — | — | Gammoth: Gemma ×28<br>Blangonga rame: Pelle ×56<br>Kushala Daora ruggine: Piastra ×56 | 78.221 | — |
| Falcione Gelo II | +160% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×126<br>Kushala Daora ruggine: Scaglia ×252<br>Minerale di firestone ×67 | 141.294 | Falcione Gelo I |
| Falcione Gelo III | +222% | +25% | — | — | — | — | Akantor: Mascella ×249<br>Akantor: Scaglia ×494<br>Minerale di ultimas ×130 | 212.868 | Falcione Gelo II |
| Falcione Gelo IV | +298% | +25% | — | — | — | — | Lunastra: Criniera ×445<br>Lunastra: Scaglia ×886<br>Minerale di ultimas ×207 | 291.383 | Falcione Gelo III |
| Falcione Gelo V | +393% | +25% | — | — | — | — | Ukanlos: Gemma ×606<br>Ukanlos: Zanna ×1.211<br>Cristallo dell'aurora ×312 | 375.850 | Falcione Gelo IV |
| Falcione Gelo VI | +511% | +25% | — | — | — | — | Shagaru Magala: Gemma ×921<br>Shagaru Magala: Mantello ×1.838<br>Ticket sfida V ×1 | 465.576 | Falcione Gelo V |
| Falcione Gelo VII | +656% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.289<br>Shagaru Magala: Mantello ×2.573<br>Ticket sfida VI ×1 | 555.302 | Falcione Gelo VI |
| Falcione Gelo VIII | +836% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.805<br>Shagaru Magala: Mantello ×3.602<br>Ticket sfida VI ×1 | 645.028 | Falcione Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Drago I | +110% | — | — | 1 | — | — | Chameleos: Gemma ×42<br>Gore Magala: Corno ×84<br>Valstrax: Scaglia ×84 | 135.179 | — |
| Falcione Drago II | +160% | — | — | 1 | — | — | Valstrax: Scaglia ×168<br>Valstrax: Membrana ×336<br>Minerale di allfire ×84 | 200.986 | Falcione Drago I |
| Falcione Drago III | +222% | — | — | 1 | — | — | Deviljho: Zanna ×308<br>Deviljho: Scaglia ×616<br>Minerale di ultimas ×154 | 272.986 | Falcione Drago II |
| Falcione Drago IV | +298% | — | — | 2 | — | — | Alatreon: Placca ×483<br>Alatreon: Scaglia ×966<br>Cristallo dell'aurora ×249 | 350.319 | Falcione Drago III |
| Falcione Drago V | +393% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×707<br>Lao-Shan Lung: Roccia ×1.414<br>Cristallo dell'aurora ×357 | 432.375 | Falcione Drago IV |
| Falcione Drago VI | +511% | — | — | 2 | — | — | Shen Gaoren: Gemma ×980<br>Shen Gaoren: Corazza ×1.960<br>Ticket sfida V ×1 | 518.697 | Falcione Drago V |
| Falcione Drago VII | +656% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.372<br>Shen Gaoren: Corazza ×2.744<br>Ticket sfida VI ×1 | 605.019 | Falcione Drago VI |
| Falcione Drago VIII | +836% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.921<br>Shen Gaoren: Corazza ×3.842<br>Ticket sfida VI ×1 | 691.341 | Falcione Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Antico I | +130% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×384<br>Fatalis: Occhio ×768<br>Cristallo dell'aurora ×168 | 546.898 | — |
| Falcione Antico II | +186% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×612<br>Fatalis: Occhio ×1.224<br>Cristallo eterno ×288 | 573.268 | Falcione Antico I |
| Falcione Antico III | +256% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×954<br>Fatalis cremisi: Corno ×1.902<br>Cristallo eterno ×462 | 599.958 | Falcione Antico II |
| Falcione Antico IV | +343% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.242<br>Fatalis cremisi: Corno ×2.484<br>Cristallo eterno ×618 | 626.959 | Falcione Antico III |
| Falcione Antico V | +451% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.644<br>Fatalis bianco: Mantello ×3.288<br>Cristallo eterno ×816 | 654.265 | Falcione Antico IV |
| Falcione Antico VI | +585% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.998<br>Fatalis bianco: Mantello ×3.990<br>Ticket sfida V ×1 | 681.869 | Falcione Antico V |
| Falcione Antico VII | +752% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.797<br>Fatalis bianco: Mantello ×5.586<br>Ticket sfida VI ×1 | 709.473 | Falcione Antico VI |
| Falcione Antico VIII | +960% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×3.916<br>Fatalis bianco: Mantello ×7.820<br>Ticket sfida VI ×1 | 737.077 | Falcione Antico VII |

</div>


## Gemme Maestro e Dio

Dal livello 400. Valgono **solo con un'arma Falcione**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.

| Gemma | Abilità | Gemme richieste | Zenny |
|---|---|---|---|
| [Gemma Maestro del Falcione I](../oggetti/gemma-maestro-del-falcione-i.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Attacco forte III](../oggetti/gemma-attacco-forte-iii.md) ×10<br>[Gemma Adrenalina III](../oggetti/gemma-adrenalina-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Falcione II](../oggetti/gemma-maestro-del-falcione-ii.md) | [Lampo](../abilita/lampo.md) +2, [Lupo solitario](../abilita/lupo-solitario.md) +3 | [Gemma Lupo solitario III](../oggetti/gemma-lupo-solitario-iii.md) ×10<br>[Gemma Lampo II](../oggetti/gemma-lampo-ii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Falcione III](../oggetti/gemma-maestro-del-falcione-iii.md) | [Furia](../abilita/furia.md) +3, [Pazienza](../abilita/pazienza.md) +1 | [Gemma Pazienza I](../oggetti/gemma-pazienza-i.md) ×10<br>[Gemma Furia III](../oggetti/gemma-furia-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Falcione IV](../oggetti/gemma-maestro-del-falcione-iv.md) | [Anormalità](../abilita/anormalita.md) +3, [Recupero](../abilita/recupero.md) +3 | [Gemma Anormalità III](../oggetti/gemma-anormalita-iii.md) ×10<br>[Gemma Recupero III](../oggetti/gemma-recupero-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Falcione V](../oggetti/gemma-maestro-del-falcione-v.md) | [Oscurità](../abilita/oscurita.md) +2, [Scherma](../abilita/scherma.md) +3 | [Gemma Oscurità II](../oggetti/gemma-oscurita-ii.md) ×10<br>[Gemma Scherma III](../oggetti/gemma-scherma-iii.md) ×10 | 33.333.333 |
| [Gemma Dio del Falcione](../oggetti/gemma-dio-del-falcione.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Anormalità](../abilita/anormalita.md) +3, [Oscurità](../abilita/oscurita.md) +2, [Scherma](../abilita/scherma.md) +3, [Recupero](../abilita/recupero.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Maestro del Falcione I](../oggetti/gemma-maestro-del-falcione-i.md) ×1<br>[Gemma Maestro del Falcione II](../oggetti/gemma-maestro-del-falcione-ii.md) ×1<br>[Gemma Maestro del Falcione III](../oggetti/gemma-maestro-del-falcione-iii.md) ×1<br>[Gemma Maestro del Falcione IV](../oggetti/gemma-maestro-del-falcione-iv.md) ×1<br>[Gemma Maestro del Falcione V](../oggetti/gemma-maestro-del-falcione-v.md) ×1 | 166.666.665 |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
