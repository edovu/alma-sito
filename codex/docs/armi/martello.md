# Martello

Arma contundente. Combo di colpi sempre più forti che mandano il mostro KO.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 233) con **Martello Osso VI** (attacco ×1,772), il primo colpo della combo (×1,2) vale 233 × 1,772 × 1,2 ≈ **495**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Giro di **3 colpi** che mandano il mostro **KO**.

| Colpo | Danno | KO |
|---|---|---|
| 1 | ×1,2 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 2 | ×1,5 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 3 | ×2,0 | sempre |

- Sul mostro **in KO** ogni colpo fa +10%.
- **Critico**: manda il mostro KO (senza danno in più).
- Il KO vale la **soglia di tolleranza**: dopo il primo, il mostro resiste ai colpi da KO finché non ne riceve 3, poi 6, 12… (vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro del Ko](../abilita/maestro-del-ko.md) +15% di probabilità di KO e +10% di danno, [Concentrazione](../abilita/concentrazione.md) +5%/+15% di danno, [Carica su](../abilita/carica-su.md) ×1,2 su ogni colpo.

## Armi

Si parte da un grado I qualsiasi, per esempio **Martello Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t4"><title id="alb-t4">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Martello Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Martello Osso I |
| Martello Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×6<br>Minerale di ferro ×4 | 1.601 | Martello Osso II |
| Martello Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×14<br>Cristallo terra ×9 | 2.648 | Martello Osso III |
| Martello Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×16<br>Cristallo terra ×10 | 3.818 | Martello Osso IV |
| Martello Osso VI | +77% | — | — | 1 | — | — | Cephalos: Scaglia ×18<br>Cristallo terra ×11<br>Ticket sfida I ×1 | 5.091 | Martello Osso V |
| Martello Osso VII | +95% | — | — | 1 | — | — | Cephalos: Scaglia ×23<br>Cristallo terra ×14 | 6.364 | Martello Osso VI |
| Martello Osso VIII | +114% | — | — | 1 | — | — | Cephalos: Scaglia ×31<br>Cristallo terra ×19 | 7.637 | Martello Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Martello Ferro II | +34% | — | — | — | — | — | Dosbiscus ×14<br>Insetto ercole ×14<br>Minerale di machalite ×7 | 14.416 | Martello Ferro I |
| Martello Ferro III | +48% | — | — | — | — | — | Dosbiscus ×21<br>Mosca corno ×21<br>Minerale di dragonite ×11 | 24.291 | Martello Ferro II |
| Martello Ferro IV | +64% | — | — | — | — | — | Grancorno ×46<br>Scarabeo farfalla ×46<br>Minerale di dragonite ×23 | 35.361 | Martello Ferro III |
| Martello Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×52<br>Insetto drago ×52<br>Minerale di carbalite ×27 | 47.423 | Martello Ferro IV |
| Martello Ferro VI | +101% | — | — | 1 | — | — | Erba lunare ×59<br>Insetto drago ×59<br>Ticket sfida II ×1 | 60.344 | Martello Ferro V |
| Martello Ferro VII | +123% | — | — | 1 | — | — | Erba lunare ×77<br>Insetto drago ×77 | 73.265 | Martello Ferro VI |
| Martello Ferro VIII | +146% | — | — | 1 | — | — | Erba lunare ×100<br>Insetto drago ×100 | 86.186 | Martello Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Martello Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×11<br>Minerale di dragonite ×7 | 34.932 | Martello Brutale I |
| Martello Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×23<br>Minerale di meldspar ×14 | 57.891 | Martello Brutale II |
| Martello Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×63<br>Nargacuga: Zanna ×126<br>Minerale di fucium ×37 | 83.543 | Martello Brutale III |
| Martello Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×92<br>Diablos nera: Guscio ×184<br>Minerale di eltalite ×52 | 111.442 | Martello Brutale IV |
| Martello Brutale VI | +121% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×38<br>Monoblos bianco: Corno ×125<br>Ticket sfida III ×1 | 141.294 | Martello Brutale V |
| Martello Brutale VII | +145% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×50<br>Monoblos bianco: Corno ×163 | 171.146 | Martello Brutale VI |
| Martello Brutale VIII | +171% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×65<br>Monoblos bianco: Corno ×211 | 200.998 | Martello Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Tuono I | +109% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×15<br>Khezu: Pelle ×30<br>Kirin: Pelliccia ×30 | 30.722 | — |
| Martello Tuono II | +137% | — | — | — | — | 15% | Kirin: Pelliccia ×92<br>Kirin: Criniera ×182<br>Minerale di fucium ×50 | 83.543 | Martello Tuono I |
| Martello Tuono III | +168% | — | — | — | — | 15% | Astalos: Membrana ×206<br>Astalos: Scaglia ×410<br>Pietra focaia ×114 | 147.479 | Martello Tuono II |
| Martello Tuono IV | +204% | — | — | — | — | 15% | Zinogre: Pelo ×362<br>Zinogre: Artiglio ×721<br>Pietra Ultimas ×194 | 219.737 | Martello Tuono III |
| Martello Tuono V | +246% | — | — | — | — | 15% | Khezu rosso: Gemma ×627<br>Khezu rosso: Pelle ×1.248<br>Pietra Ultimas ×296 | 298.827 | Martello Tuono IV |
| Martello Tuono VI | +293% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×895<br>Rajang furioso: Pelle ×1.784<br>Ticket sfida IV ×1 | 383.798 | Martello Tuono V |
| Martello Tuono VII | +347% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×1.235<br>Rajang furioso: Pelle ×2.465<br>Ticket sfida VI ×1 | 468.769 | Martello Tuono VI |
| Martello Tuono VIII | +408% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×1.689<br>Rajang furioso: Pelle ×3.372<br>Ticket sfida VI ×1 | 553.740 | Martello Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Lo stesso attacco del Tuono; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Status I | +109% | — | — | — | 10% | — | Iodrome: Gemma ×15<br>Gypceros: Cresta ×30<br>Nerscylla: Seta ×30 | 26.657 | — |
| Martello Status II | +137% | — | — | — | 16% | — | Gypceros: Cresta ×92<br>Gypceros: Pelle ×182<br>Minerale di fucium ×50 | 78.221 | Martello Status I |
| Martello Status III | +168% | — | — | — | 21% | — | Nerscylla: Seta ×206<br>Nerscylla: Carapace ×410<br>Pietra focaia ×114 | 141.294 | Martello Status II |
| Martello Status IV | +204% | — | — | — | 27% | — | Malfestio: Piuma ×362<br>Malfestio: Becco ×721<br>Pietra Ultimas ×194 | 212.868 | Martello Status III |
| Martello Status V | +246% | — | — | — | 33% | — | Chameleos: Gemma ×627<br>Chameleos: Coda ×1.248<br>Pietra Ultimas ×296 | 291.383 | Martello Status IV |
| Martello Status VI | +293% | — | — | 1 | 39% | — | Najarala: Gemma ×895<br>Najarala: Scaglia ×1.784<br>Ticket sfida IV ×1 | 375.850 | Martello Status V |
| Martello Status VII | +347% | — | — | 1 | 44% | — | Najarala: Gemma ×1.235<br>Najarala: Scaglia ×2.465<br>Ticket sfida VI ×1 | 460.317 | Martello Status VI |
| Martello Status VIII | +408% | — | — | 1 | 50% | — | Najarala: Gemma ×1.689<br>Najarala: Scaglia ×3.372<br>Ticket sfida VI ×1 | 544.784 | Martello Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Marea I | +109% | — | +20% | — | — | — | Ceanataur: Artiglio ×22<br>Daimyo Hermitaur: Chela ×44<br>Ludroth Reale: Criniera ×44 | 41.501 | — |
| Martello Marea II | +137% | — | +20% | — | — | — | Ludroth Reale: Criniera ×113<br>Ludroth Reale: Scaglia ×227<br>Minerale di eltalite ×50 | 100.034 | Martello Marea I |
| Martello Marea III | +168% | — | +20% | — | — | — | Gobul: Esca ×240<br>Gobul: Pelle ×480<br>Allfire Stone ×124 | 169.654 | Martello Marea II |
| Martello Marea IV | +204% | — | +20% | — | — | — | Mizutsune: Scaglia ×408<br>Mizutsune: Pinna ×812<br>Pietra Ultimas ×216 | 247.764 | Martello Marea III |
| Martello Marea V | +246% | — | +20% | — | — | — | Plesioth verde: Gemma ×627<br>Plesioth verde: Squama ×1.248<br>Cristallo dell'aurora ×323 | 332.920 | Martello Marea IV |
| Martello Marea VI | +293% | — | +20% | 1 | — | — | Amatsu: Gemma ×962<br>Amatsu: Pleura ×1.920<br>Ticket sfida IV ×1 | 424.175 | Martello Marea V |
| Martello Marea VII | +347% | — | +20% | 1 | — | — | Amatsu: Gemma ×1.328<br>Amatsu: Pleura ×2.654<br>Ticket sfida VI ×1 | 515.430 | Martello Marea VI |
| Martello Marea VIII | +408% | — | +20% | 1 | — | — | Amatsu: Gemma ×1.817<br>Amatsu: Pleura ×3.631<br>Ticket sfida VI ×1 | 606.685 | Martello Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×5,66 all'VIII), affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Fiamma I | +124% | -20% | — | — | — | — | Rathalos azzurro: Gemma ×22<br>Uragaan: Mento ×44<br>Gravios nero: Midollo ×44 | 53.066 | — |
| Martello Fiamma II | +156% | -20% | — | — | — | — | Brachydios: Melma ×113<br>Brachydios: Scaglia ×227<br>Minerale di eltalite ×60 | 114.344 | Martello Fiamma I |
| Martello Fiamma III | +192% | -20% | — | — | — | — | Rathian dorata: Ala ×276<br>Rathian dorata: Scaglia ×546<br>Allfire Stone ×124 | 185.973 | Martello Fiamma II |
| Martello Fiamma IV | +233% | -20% | — | — | — | — | Rathalos argentato: Corazza ×451<br>Rathalos argentato: Scaglia ×902<br>Pietra Ultimas ×216 | 265.715 | Martello Fiamma III |
| Martello Fiamma V | +280% | -20% | — | — | — | — | Akantor: Gemma ×681<br>Akantor: Mascella ×1.362<br>Cristallo dell'aurora ×351 | 352.266 | Martello Fiamma IV |
| Martello Fiamma VI | +334% | -20% | — | 1 | — | — | Lunastra: Gemma ×962<br>Lunastra: Criniera ×1.920<br>Ticket sfida V ×1 | 444.751 | Martello Fiamma V |
| Martello Fiamma VII | +396% | -20% | — | 1 | — | — | Lunastra: Gemma ×1.328<br>Lunastra: Criniera ×2.654<br>Ticket sfida VI ×1 | 537.236 | Martello Fiamma VI |
| Martello Fiamma VIII | +466% | -20% | — | 1 | — | — | Lunastra: Gemma ×1.817<br>Lunastra: Criniera ×3.631<br>Ticket sfida VI ×1 | 629.721 | Martello Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Gelo I | +109% | +25% | — | — | — | — | Gammoth: Gemma ×30<br>Blangonga rame: Pelle ×59<br>Kushala Daora ruggine: Piastra ×59 | 78.221 | — |
| Martello Gelo II | +137% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×136<br>Kushala Daora ruggine: Scaglia ×273<br>Pietra focaia ×72 | 141.294 | Martello Gelo I |
| Martello Gelo III | +168% | +25% | — | — | — | — | Barioth: Zanna ×276<br>Barioth: Pelliccia ×546<br>Pietra Ultimas ×143 | 212.868 | Martello Gelo II |
| Martello Gelo IV | +204% | +25% | — | — | — | — | Gammoth: Zanna ×499<br>Gammoth: Pelliccia ×993<br>Pietra Ultimas ×233 | 291.383 | Martello Gelo III |
| Martello Gelo V | +246% | +25% | — | — | — | — | Ukanlos: Gemma ×681<br>Ukanlos: Zanna ×1.362<br>Cristallo dell'aurora ×351 | 375.850 | Martello Gelo IV |
| Martello Gelo VI | +293% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.032<br>Shagaru Magala: Mantello ×2.060<br>Ticket sfida V ×1 | 465.576 | Martello Gelo V |
| Martello Gelo VII | +347% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.425<br>Shagaru Magala: Mantello ×2.843<br>Ticket sfida VI ×1 | 555.302 | Martello Gelo VI |
| Martello Gelo VIII | +408% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.950<br>Shagaru Magala: Mantello ×3.890<br>Ticket sfida VI ×1 | 645.028 | Martello Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Drago I | +109% | — | — | 1 | — | — | Chameleos: Gemma ×44<br>Gore Magala: Corno ×88<br>Valstrax: Scaglia ×88 | 135.179 | — |
| Martello Drago II | +137% | — | — | 1 | — | — | Valstrax: Scaglia ×182<br>Valstrax: Membrana ×363<br>Allfire Stone ×92 | 200.986 | Martello Drago I |
| Martello Drago III | +168% | — | — | 1 | — | — | Deviljho: Zanna ×341<br>Deviljho: Scaglia ×682<br>Pietra Ultimas ×171 | 272.986 | Martello Drago II |
| Martello Drago IV | +204% | — | — | 2 | — | — | Alatreon: Placca ×541<br>Alatreon: Scaglia ×1.083<br>Cristallo dell'aurora ×279 | 350.319 | Martello Drago III |
| Martello Drago V | +246% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×795<br>Lao-Shan Lung: Roccia ×1.590<br>Cristallo dell'aurora ×402 | 432.375 | Martello Drago IV |
| Martello Drago VI | +293% | — | — | 2 | — | — | Shen Gaoren: Gemma ×1.098<br>Shen Gaoren: Corazza ×2.196<br>Ticket sfida V ×1 | 518.697 | Martello Drago V |
| Martello Drago VII | +347% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.517<br>Shen Gaoren: Corazza ×3.033<br>Ticket sfida VI ×1 | 605.019 | Martello Drago VI |
| Martello Drago VIII | +408% | — | — | 3 | — | — | Shen Gaoren: Gemma ×2.076<br>Shen Gaoren: Corazza ×4.149<br>Ticket sfida VI ×1 | 691.341 | Martello Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Martello Antico I | +115% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×402<br>Fatalis: Occhio ×803<br>Cristallo dell'aurora ×176 | 546.898 | — |
| Martello Antico II | +146% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×662<br>Fatalis: Occhio ×1.323<br>Cristallo eterno ×311 | 573.268 | Martello Antico I |
| Martello Antico III | +182% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.055<br>Fatalis cremisi: Corno ×2.103<br>Cristallo eterno ×511 | 599.958 | Martello Antico II |
| Martello Antico IV | +224% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.392<br>Fatalis cremisi: Corno ×2.782<br>Cristallo eterno ×692 | 626.959 | Martello Antico III |
| Martello Antico V | +272% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.850<br>Fatalis bianco: Mantello ×3.699<br>Cristallo eterno ×918 | 654.265 | Martello Antico IV |
| Martello Antico VI | +326% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.239<br>Fatalis bianco: Mantello ×4.469<br>Ticket sfida V ×1 | 681.869 | Martello Antico V |
| Martello Antico VII | +389% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×3.091<br>Fatalis bianco: Mantello ×6.173<br>Ticket sfida VI ×1 | 709.473 | Martello Antico VI |
| Martello Antico VIII | +461% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×4.230<br>Fatalis bianco: Mantello ×8.446<br>Ticket sfida VI ×1 | 737.077 | Martello Antico VII |

</div>


## Gemme Maestro e Dio

Dal livello 400. Valgono **solo con un'arma Martello**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.

| Gemma | Abilità | Gemme richieste | Zenny |
|---|---|---|---|
| [Gemma Maestro del Martello I](../oggetti/gemma-maestro-del-martello-i.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Attacco forte III](../oggetti/gemma-attacco-forte-iii.md) ×10<br>[Gemma Adrenalina III](../oggetti/gemma-adrenalina-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Martello II](../oggetti/gemma-maestro-del-martello-ii.md) | [Lampo](../abilita/lampo.md) +2, [Lupo solitario](../abilita/lupo-solitario.md) +3 | [Gemma Lupo solitario III](../oggetti/gemma-lupo-solitario-iii.md) ×10<br>[Gemma Lampo II](../oggetti/gemma-lampo-ii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Martello III](../oggetti/gemma-maestro-del-martello-iii.md) | [Furia](../abilita/furia.md) +3, [Pazienza](../abilita/pazienza.md) +1 | [Gemma Pazienza I](../oggetti/gemma-pazienza-i.md) ×10<br>[Gemma Furia III](../oggetti/gemma-furia-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Martello IV](../oggetti/gemma-maestro-del-martello-iv.md) | [Allenato](../abilita/allenato.md) +2, [Recupero](../abilita/recupero.md) +3 | [Gemma Allenato II](../oggetti/gemma-allenato-ii.md) ×10<br>[Gemma Recupero III](../oggetti/gemma-recupero-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro del Martello V](../oggetti/gemma-maestro-del-martello-v.md) | [Dominio](../abilita/dominio.md) +2, [Scherma](../abilita/scherma.md) +3 | [Gemma Scherma III](../oggetti/gemma-scherma-iii.md) ×10<br>[Gemma Fomentare II](../oggetti/gemma-fomentare-ii.md) ×10 | 33.333.333 |
| [Gemma Dio del Martello](../oggetti/gemma-dio-del-martello.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Allenato](../abilita/allenato.md) +2, [Scherma](../abilita/scherma.md) +3, [Dominio](../abilita/dominio.md) +2, [Recupero](../abilita/recupero.md) +3, [Adrenalina](../abilita/adrenalina.md) +3, [Forza bruta](../abilita/forza-bruta.md) +3, [Spaccacrani](../abilita/spaccacrani.md) +3 | [Gemma Maestro del Martello I](../oggetti/gemma-maestro-del-martello-i.md) ×1<br>[Gemma Maestro del Martello II](../oggetti/gemma-maestro-del-martello-ii.md) ×1<br>[Gemma Maestro del Martello III](../oggetti/gemma-maestro-del-martello-iii.md) ×1<br>[Gemma Maestro del Martello IV](../oggetti/gemma-maestro-del-martello-iv.md) ×1<br>[Gemma Maestro del Martello V](../oggetti/gemma-maestro-del-martello-v.md) ×1 | 166.666.665 |

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.14 (parte 2) | **Martello**: Big bang, Rotazione, Schiacciamento |
| 0.13 (parte 2) | **Martello** 1,2 / 1,5 / 2, il critico non aggiunge danno, **+10%** su un mostro in KO |
| 0.12.1 | **Martello**: x1,5 / 1,5 / 2 (era 1,4 / 1,4 / 2) |
| 0.10.4 | **Martello**: il 3° colpo fa x2,4 (prima x2,0) |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
