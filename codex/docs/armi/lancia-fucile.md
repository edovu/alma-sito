# Lancia-fucile

Arma da taglio. Oltre ai colpi normali spara colpi che ignorano la difesa del mostro; ogni terzo colpo piazza un esplosivo.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 115) con **Lancia-fucile Osso VI** (attacco ×1,772), il primo colpo della combo (×1,5) vale 115 × 1,772 × 1,5 ≈ **306**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Ogni colpo vale **×1,5** e può **sparare**; giro di **3 colpi**.

- A ogni colpo, 50% di probabilità di uno **sparo**: +30% del colpo e ignora la difesa (niente sanguinamento).
- Il **3° colpo** di ogni giro piazza l'**esplosivo** sul mostro.
- **Critico**: spara sempre almeno una volta.
- [Artiglieria](../abilita/artiglieria.md) potenzia gli spari, [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità di sparare.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) non spara.

## Armi

Si parte da un grado I qualsiasi, per esempio **Lancia-fucile Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t11"><title id="alb-t11">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Lancia-fucile Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Lancia-fucile Osso I |
| Lancia-fucile Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×6<br>Minerale di ferro ×4 | 1.601 | Lancia-fucile Osso II |
| Lancia-fucile Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×14<br>Cristallo terra ×9 | 2.648 | Lancia-fucile Osso III |
| Lancia-fucile Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×16<br>Cristallo terra ×10 | 3.818 | Lancia-fucile Osso IV |
| Lancia-fucile Osso VI | +77% | — | — | — | — | — | Cephalos: Scaglia ×18<br>Cristallo terra ×11<br>Ticket sfida I ×1 | 5.091 | Lancia-fucile Osso V |
| Lancia-fucile Osso VII | +95% | — | — | — | — | — | Cephalos: Scaglia ×23<br>Cristallo terra ×14 | 6.364 | Lancia-fucile Osso VI |
| Lancia-fucile Osso VIII | +114% | — | — | — | — | — | Cephalos: Scaglia ×31<br>Cristallo terra ×19 | 7.637 | Lancia-fucile Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Lancia-fucile Ferro II | +34% | — | — | — | — | — | Dosbiscus ×14<br>Insetto ercole ×14<br>Minerale di machalite ×7 | 14.416 | Lancia-fucile Ferro I |
| Lancia-fucile Ferro III | +48% | — | — | — | — | — | Dosbiscus ×21<br>Mosca corno ×21<br>Minerale di dragonite ×11 | 24.291 | Lancia-fucile Ferro II |
| Lancia-fucile Ferro IV | +64% | — | — | — | — | — | Grancorno ×46<br>Scarabeo farfalla ×46<br>Minerale di dragonite ×23 | 35.361 | Lancia-fucile Ferro III |
| Lancia-fucile Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×52<br>Insetto drago ×52<br>Minerale di carbalite ×27 | 47.423 | Lancia-fucile Ferro IV |
| Lancia-fucile Ferro VI | +101% | — | — | — | — | — | Erba lunare ×59<br>Insetto drago ×59<br>Ticket sfida II ×1 | 60.344 | Lancia-fucile Ferro V |
| Lancia-fucile Ferro VII | +123% | — | — | — | — | — | Erba lunare ×77<br>Insetto drago ×77 | 73.265 | Lancia-fucile Ferro VI |
| Lancia-fucile Ferro VIII | +146% | — | — | — | — | — | Erba lunare ×100<br>Insetto drago ×100 | 86.186 | Lancia-fucile Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Lancia-fucile Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×11<br>Minerale di dragonite ×7 | 34.932 | Lancia-fucile Brutale I |
| Lancia-fucile Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×23<br>Minerale di meldspar ×14 | 57.891 | Lancia-fucile Brutale II |
| Lancia-fucile Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×63<br>Nargacuga: Zanna ×126<br>Minerale di fucium ×37 | 83.543 | Lancia-fucile Brutale III |
| Lancia-fucile Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×92<br>Diablos nera: Guscio ×184<br>Minerale di eltalite ×52 | 111.442 | Lancia-fucile Brutale IV |
| Lancia-fucile Brutale VI | +121% | -20% | — | — | — | — | Monoblos bianco: Gemma ×38<br>Monoblos bianco: Corno ×125<br>Ticket sfida III ×1 | 141.294 | Lancia-fucile Brutale V |
| Lancia-fucile Brutale VII | +145% | -20% | — | — | — | — | Monoblos bianco: Gemma ×50<br>Monoblos bianco: Corno ×163 | 171.146 | Lancia-fucile Brutale VI |
| Lancia-fucile Brutale VIII | +171% | -20% | — | — | — | — | Monoblos bianco: Gemma ×65<br>Monoblos bianco: Corno ×211 | 200.998 | Lancia-fucile Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Tuono I | +110% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×13<br>Khezu: Pelle ×27<br>Kirin: Pelliccia ×27 | 30.722 | — |
| Lancia-fucile Tuono II | +160% | — | — | — | — | 15% | Kirin: Pelliccia ×76<br>Kirin: Criniera ×151<br>Minerale di fucium ×41 | 83.543 | Lancia-fucile Tuono I |
| Lancia-fucile Tuono III | +222% | — | — | — | — | 15% | Astalos: Membrana ×158<br>Astalos: Scaglia ×315<br>Pietra focaia ×87 | 147.479 | Lancia-fucile Tuono II |
| Lancia-fucile Tuono IV | +298% | — | — | — | — | 15% | Zinogre: Pelo ×258<br>Zinogre: Artiglio ×515<br>Pietra Ultimas ×138 | 219.737 | Lancia-fucile Tuono III |
| Lancia-fucile Tuono V | +393% | — | — | — | — | 15% | Khezu rosso: Gemma ×418<br>Khezu rosso: Pelle ×832<br>Pietra Ultimas ×197 | 298.827 | Lancia-fucile Tuono IV |
| Lancia-fucile Tuono VI | +511% | — | — | — | — | 15% | Rajang furioso: Gemma ×559<br>Rajang furioso: Pelle ×1.115<br>Ticket sfida IV ×1 | 383.798 | Lancia-fucile Tuono V |
| Lancia-fucile Tuono VII | +656% | — | — | — | — | 15% | Rajang furioso: Gemma ×726<br>Rajang furioso: Pelle ×1.450<br>Ticket sfida VI ×1 | 468.769 | Lancia-fucile Tuono VI |
| Lancia-fucile Tuono VIII | +836% | — | — | — | — | 15% | Rajang furioso: Gemma ×938<br>Rajang furioso: Pelle ×1.873<br>Ticket sfida VI ×1 | 553.740 | Lancia-fucile Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Il Tuono ×0,9 di attacco; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Status I | +98% | — | — | — | 10% | — | Iodrome: Gemma ×13<br>Gypceros: Cresta ×27<br>Nerscylla: Seta ×27 | 26.657 | — |
| Lancia-fucile Status II | +146% | — | — | — | 16% | — | Gypceros: Cresta ×76<br>Gypceros: Pelle ×151<br>Minerale di fucium ×41 | 78.221 | Lancia-fucile Status I |
| Lancia-fucile Status III | +204% | — | — | — | 21% | — | Nerscylla: Seta ×158<br>Nerscylla: Carapace ×315<br>Pietra focaia ×87 | 141.294 | Lancia-fucile Status II |
| Lancia-fucile Status IV | +276% | — | — | — | 27% | — | Malfestio: Piuma ×258<br>Malfestio: Becco ×515<br>Pietra Ultimas ×138 | 212.868 | Lancia-fucile Status III |
| Lancia-fucile Status V | +366% | — | — | — | 33% | — | Chameleos: Gemma ×418<br>Chameleos: Coda ×832<br>Pietra Ultimas ×197 | 291.383 | Lancia-fucile Status IV |
| Lancia-fucile Status VI | +477% | — | — | — | 39% | — | Najarala: Gemma ×559<br>Najarala: Scaglia ×1.115<br>Ticket sfida IV ×1 | 375.850 | Lancia-fucile Status V |
| Lancia-fucile Status VII | +615% | — | — | — | 44% | — | Najarala: Gemma ×726<br>Najarala: Scaglia ×1.450<br>Ticket sfida VI ×1 | 460.317 | Lancia-fucile Status VI |
| Lancia-fucile Status VIII | +785% | — | — | — | 50% | — | Najarala: Gemma ×938<br>Najarala: Scaglia ×1.873<br>Ticket sfida VI ×1 | 544.784 | Lancia-fucile Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Marea I | +110% | — | +20% | — | — | — | Ceanataur: Artiglio ×20<br>Daimyo Hermitaur: Chela ×40<br>Ludroth Reale: Criniera ×40 | 41.501 | — |
| Lancia-fucile Marea II | +160% | — | +20% | — | — | — | Ludroth Reale: Criniera ×94<br>Ludroth Reale: Scaglia ×189<br>Minerale di eltalite ×41 | 100.034 | Lancia-fucile Marea I |
| Lancia-fucile Marea III | +222% | — | +20% | — | — | — | Gobul: Esca ×184<br>Gobul: Pelle ×369<br>Allfire Stone ×95 | 169.654 | Lancia-fucile Marea II |
| Lancia-fucile Marea IV | +298% | — | +20% | — | — | — | Mizutsune: Scaglia ×291<br>Mizutsune: Pinna ×580<br>Pietra Ultimas ×154 | 247.764 | Lancia-fucile Marea III |
| Lancia-fucile Marea V | +393% | — | +20% | — | — | — | Plesioth verde: Gemma ×418<br>Plesioth verde: Squama ×832<br>Cristallo dell'aurora ×215 | 332.920 | Lancia-fucile Marea IV |
| Lancia-fucile Marea VI | +511% | — | +20% | — | — | — | Amatsu: Gemma ×601<br>Amatsu: Pleura ×1.200<br>Ticket sfida IV ×1 | 424.175 | Lancia-fucile Marea V |
| Lancia-fucile Marea VII | +656% | — | +20% | — | — | — | Amatsu: Gemma ×781<br>Amatsu: Pleura ×1.561<br>Ticket sfida VI ×1 | 515.430 | Lancia-fucile Marea VI |
| Lancia-fucile Marea VIII | +836% | — | +20% | — | — | — | Amatsu: Gemma ×1.009<br>Amatsu: Pleura ×2.017<br>Ticket sfida VI ×1 | 606.685 | Lancia-fucile Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×10,70 all'VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Fiamma I | +140% | — | — | — | — | — | Rathalos azzurro: Gemma ×20<br>Uragaan: Mento ×40<br>Gravios nero: Midollo ×40 | 53.066 | — |
| Lancia-fucile Fiamma II | +197% | — | — | — | — | — | Brachydios: Melma ×94<br>Brachydios: Scaglia ×189<br>Minerale di eltalite ×50 | 114.344 | Lancia-fucile Fiamma I |
| Lancia-fucile Fiamma III | +268% | — | — | — | — | — | Rathian dorata: Ala ×212<br>Rathian dorata: Scaglia ×420<br>Allfire Stone ×95 | 185.973 | Lancia-fucile Fiamma II |
| Lancia-fucile Fiamma IV | +355% | — | — | — | — | — | Rathalos argentato: Corazza ×322<br>Rathalos argentato: Scaglia ×644<br>Pietra Ultimas ×154 | 265.715 | Lancia-fucile Fiamma III |
| Lancia-fucile Fiamma V | +464% | — | — | — | — | — | Akantor: Gemma ×454<br>Akantor: Mascella ×908<br>Cristallo dell'aurora ×234 | 352.266 | Lancia-fucile Fiamma IV |
| Lancia-fucile Fiamma VI | +598% | — | — | — | — | — | Lunastra: Gemma ×601<br>Lunastra: Criniera ×1.200<br>Ticket sfida V ×1 | 444.751 | Lancia-fucile Fiamma V |
| Lancia-fucile Fiamma VII | +764% | — | — | — | — | — | Lunastra: Gemma ×781<br>Lunastra: Criniera ×1.561<br>Ticket sfida VI ×1 | 537.236 | Lancia-fucile Fiamma VI |
| Lancia-fucile Fiamma VIII | +970% | — | — | — | — | — | Lunastra: Gemma ×1.009<br>Lunastra: Criniera ×2.017<br>Ticket sfida VI ×1 | 629.721 | Lancia-fucile Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Gelo I | +110% | +25% | — | — | — | — | Gammoth: Gemma ×27<br>Blangonga rame: Pelle ×53<br>Kushala Daora ruggine: Piastra ×53 | 78.221 | — |
| Lancia-fucile Gelo II | +160% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×113<br>Kushala Daora ruggine: Scaglia ×227<br>Pietra focaia ×60 | 141.294 | Lancia-fucile Gelo I |
| Lancia-fucile Gelo III | +222% | +25% | — | — | — | — | Akantor: Mascella ×212<br>Akantor: Scaglia ×420<br>Pietra Ultimas ×110 | 212.868 | Lancia-fucile Gelo II |
| Lancia-fucile Gelo IV | +298% | +25% | — | — | — | — | Lunastra: Criniera ×356<br>Lunastra: Scaglia ×709<br>Pietra Ultimas ×166 | 291.383 | Lancia-fucile Gelo III |
| Lancia-fucile Gelo V | +393% | +25% | — | — | — | — | Ukanlos: Gemma ×454<br>Ukanlos: Zanna ×908<br>Cristallo dell'aurora ×234 | 375.850 | Lancia-fucile Gelo IV |
| Lancia-fucile Gelo VI | +511% | +25% | — | — | — | — | Shagaru Magala: Gemma ×645<br>Shagaru Magala: Mantello ×1.287<br>Ticket sfida V ×1 | 465.576 | Lancia-fucile Gelo V |
| Lancia-fucile Gelo VII | +656% | +25% | — | — | — | — | Shagaru Magala: Gemma ×838<br>Shagaru Magala: Mantello ×1.672<br>Ticket sfida VI ×1 | 555.302 | Lancia-fucile Gelo VI |
| Lancia-fucile Gelo VIII | +836% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.083<br>Shagaru Magala: Mantello ×2.161<br>Ticket sfida VI ×1 | 645.028 | Lancia-fucile Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Drago I | +110% | — | — | 1 | — | — | Chameleos: Gemma ×40<br>Gore Magala: Corno ×80<br>Valstrax: Scaglia ×80 | 135.179 | — |
| Lancia-fucile Drago II | +160% | — | — | 1 | — | — | Valstrax: Scaglia ×151<br>Valstrax: Membrana ×302<br>Allfire Stone ×76 | 200.986 | Lancia-fucile Drago I |
| Lancia-fucile Drago III | +222% | — | — | 1 | — | — | Deviljho: Zanna ×262<br>Deviljho: Scaglia ×524<br>Pietra Ultimas ×131 | 272.986 | Lancia-fucile Drago II |
| Lancia-fucile Drago IV | +298% | — | — | 2 | — | — | Alatreon: Placca ×386<br>Alatreon: Scaglia ×773<br>Cristallo dell'aurora ×199 | 350.319 | Lancia-fucile Drago III |
| Lancia-fucile Drago V | +393% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×530<br>Lao-Shan Lung: Roccia ×1.060<br>Cristallo dell'aurora ×268 | 432.375 | Lancia-fucile Drago IV |
| Lancia-fucile Drago VI | +511% | — | — | 2 | — | — | Shen Gaoren: Gemma ×686<br>Shen Gaoren: Corazza ×1.372<br>Ticket sfida V ×1 | 518.697 | Lancia-fucile Drago V |
| Lancia-fucile Drago VII | +656% | — | — | 3 | — | — | Shen Gaoren: Gemma ×892<br>Shen Gaoren: Corazza ×1.784<br>Ticket sfida VI ×1 | 605.019 | Lancia-fucile Drago VI |
| Lancia-fucile Drago VIII | +836% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.153<br>Shen Gaoren: Corazza ×2.305<br>Ticket sfida VI ×1 | 691.341 | Lancia-fucile Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Lancia-fucile Antico I | +130% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×365<br>Fatalis: Occhio ×730<br>Cristallo dell'aurora ×160 | 546.898 | — |
| Lancia-fucile Antico II | +186% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×551<br>Fatalis: Occhio ×1.102<br>Cristallo eterno ×259 | 573.268 | Lancia-fucile Antico I |
| Lancia-fucile Antico III | +256% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×811<br>Fatalis cremisi: Corno ×1.617<br>Cristallo eterno ×393 | 599.958 | Lancia-fucile Antico II |
| Lancia-fucile Antico IV | +343% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×994<br>Fatalis cremisi: Corno ×1.987<br>Cristallo eterno ×494 | 626.959 | Lancia-fucile Antico III |
| Lancia-fucile Antico V | +451% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.233<br>Fatalis bianco: Mantello ×2.466<br>Cristallo eterno ×612 | 654.265 | Lancia-fucile Antico IV |
| Lancia-fucile Antico VI | +585% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.399<br>Fatalis bianco: Mantello ×2.793<br>Ticket sfida V ×1 | 681.869 | Lancia-fucile Antico V |
| Lancia-fucile Antico VII | +752% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.818<br>Fatalis bianco: Mantello ×3.631<br>Ticket sfida VI ×1 | 709.473 | Lancia-fucile Antico VI |
| Lancia-fucile Antico VIII | +960% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.350<br>Fatalis bianco: Mantello ×4.692<br>Ticket sfida VI ×1 | 737.077 | Lancia-fucile Antico VII |

</div>


## Gemme Maestro e Dio

Dal livello 400. Valgono **solo con un'arma Lancia-fucile**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.

| Gemma | Abilità | Gemme richieste | Zenny |
|---|---|---|---|
| [Gemma Maestro della Lancia-fucile I](../oggetti/gemma-maestro-della-lancia-fucile-i.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Attacco forte III](../oggetti/gemma-attacco-forte-iii.md) ×10<br>[Gemma Adrenalina III](../oggetti/gemma-adrenalina-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Lancia-fucile II](../oggetti/gemma-maestro-della-lancia-fucile-ii.md) | [Lampo](../abilita/lampo.md) +2, [Lupo solitario](../abilita/lupo-solitario.md) +3 | [Gemma Lupo solitario III](../oggetti/gemma-lupo-solitario-iii.md) ×10<br>[Gemma Lampo II](../oggetti/gemma-lampo-ii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Lancia-fucile III](../oggetti/gemma-maestro-della-lancia-fucile-iii.md) | [Furia](../abilita/furia.md) +3, [Pazienza](../abilita/pazienza.md) +1 | [Gemma Pazienza I](../oggetti/gemma-pazienza-i.md) ×10<br>[Gemma Furia III](../oggetti/gemma-furia-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Lancia-fucile IV](../oggetti/gemma-maestro-della-lancia-fucile-iv.md) | [Sovraccarico](../abilita/sovraccarico.md) +3, [Recupero](../abilita/recupero.md) +3 | [Gemma Sovraccarico III](../oggetti/gemma-sovraccarico-iii.md) ×10<br>[Gemma Recupero III](../oggetti/gemma-recupero-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Lancia-fucile V](../oggetti/gemma-maestro-della-lancia-fucile-v.md) | [Guardia](../abilita/guardia.md) +3, [Scherma](../abilita/scherma.md) +3 | [Gemma Scherma III](../oggetti/gemma-scherma-iii.md) ×10<br>[Gemma Guardia III](../oggetti/gemma-guardia-iii.md) ×10 | 33.333.333 |
| [Gemma Dio della Lancia-fucile](../oggetti/gemma-dio-della-lancia-fucile.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Scherma](../abilita/scherma.md) +3, [Sovraccarico](../abilita/sovraccarico.md) +3, [Recupero](../abilita/recupero.md) +3, [Guardia](../abilita/guardia.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Maestro della Lancia-fucile I](../oggetti/gemma-maestro-della-lancia-fucile-i.md) ×1<br>[Gemma Maestro della Lancia-fucile II](../oggetti/gemma-maestro-della-lancia-fucile-ii.md) ×1<br>[Gemma Maestro della Lancia-fucile III](../oggetti/gemma-maestro-della-lancia-fucile-iii.md) ×1<br>[Gemma Maestro della Lancia-fucile IV](../oggetti/gemma-maestro-della-lancia-fucile-iv.md) ×1<br>[Gemma Maestro della Lancia-fucile V](../oggetti/gemma-maestro-della-lancia-fucile-v.md) ×1 | 166.666.665 |

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.13 (parte 3) | **Artiglieria** Balestra pesante 1,05/1,1/1,2, Lancia-fucile 1,1/1,2/1,4 · **Balistica** Arco 1,1/1,15 |
| 0.13 (parte 2) | **Lancia-fucile** 1,2 / 1,4 / 1,8: se nei primi due colpi sono partiti meno di 2 spari, il terzo ne spara **3** |
| 0.12.5 | **Artiglieria**: Balestra pesante x**1,1 / 1,15 / 1,25** (era 1,2 / 1,4 / 1,7); spari della Lancia-fucile x**1,2 / 1,3 / 1,5** (era 1,2 / 1,4 / 1,7) |
| 0.12.1 | **Lancia-fucile**: x1,5 (era 1,3) · **Balestra leggera**: x1,1 (era 1,2) |
| 0.12 | Nuovi cicli d'attacco per **Corno**, **Lancia**, **Spada Lunga**, **Falcione**, **Lama caricata**, **Lancia-fucile**, **Balestra pesante**, **Arco** e **Tonfa** |
| 0.11.4 | **Lancia-fucile**: ×1,30 (prima 1,40) |
| 0.10.4 | **Armi da taglio** (Spadone, Spada e scudo, Doppie lame, Lancia, Spada lunga, Lama caricata, Spadascia, Lancia-fucile, Tonfa): ogni attacco ha il 10% di recidere una parte del mostro. Allo scalco tutti quelli che l'hanno colpito ricevono 2 materiali in più, estratti con le normali regole del bottino |
| 0.10.3 | Tutto per tutto (3 livelli): l'attacco consuma tutta la stamina rimasta in un solo colpo, che fa danno x stamina consumata (x0,9 / x1 / x1,1 per stamina). Valgono tutte le abilità ma conta solo il primo colpo dell'arma (niente catene delle Doppie lame, spari della Lancia-fucile o colpo doppio della Balestra pesante), niente Colpo doppio e Instancabile. Si somma all'Essenza del Teostra, che si attiva sempre |
| 0.10.3 | Le mosse speciali delle armi ora compaiono nel messaggio della caccia accanto al danno, visibili a tutti: note e recital del Corno, estratti del Falcione, proiettili della Balestra leggera (con lo stato applicato), cariche dello Spadone, colpi delle Doppie lame, spari ed esplosivo della Lancia-fucile, scariche della Lama caricata, trasformazione della Spadascia, esplosione del ryuki dei Tonfa, colpo potenziato della Balestra pesante, spirito della Spada lunga, oli di Spada e scudo e Tutto per tutto |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
