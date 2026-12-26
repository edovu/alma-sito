# Balestra leggera

Arma a distanza. Proiettili con stati a caso; più stati ha il mostro, più fa danni.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 115) con **Balestra leggera Osso VI** (attacco ×1,772), il primo colpo della combo (×1,1) vale 115 × 1,772 × 1,1 ≈ **224**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Ogni colpo vale **×1,1**, più **+0,1 per ogni stato** attivo sul mostro.

- A ogni attacco, 50% di probabilità di un **proiettile speciale** a caso tra paralisi, sonno, fatica, sanguinamento, veleno ed esplosione.
- **Critico**: applica **2 stati** a caso.
- [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità del proiettile.

## Armi

Si parte da un grado I qualsiasi, per esempio **Balestra leggera Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t12"><title id="alb-t12">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Balestra leggera Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Balestra leggera Osso I |
| Balestra leggera Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×6<br>Minerale di ferro ×4 | 1.601 | Balestra leggera Osso II |
| Balestra leggera Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×14<br>Cristallo terra ×9 | 2.648 | Balestra leggera Osso III |
| Balestra leggera Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×16<br>Cristallo terra ×10 | 3.818 | Balestra leggera Osso IV |
| Balestra leggera Osso VI | +77% | — | — | — | — | — | Cephalos: Scaglia ×18<br>Cristallo terra ×11<br>Ticket sfida I ×1 | 5.091 | Balestra leggera Osso V |
| Balestra leggera Osso VII | +95% | — | — | — | — | — | Cephalos: Scaglia ×23<br>Cristallo terra ×14 | 6.364 | Balestra leggera Osso VI |
| Balestra leggera Osso VIII | +114% | — | — | — | — | — | Cephalos: Scaglia ×31<br>Cristallo terra ×19 | 7.637 | Balestra leggera Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Balestra leggera Ferro II | +34% | — | — | — | — | — | Dosbiscus ×14<br>Insetto ercole ×14<br>Minerale di machalite ×7 | 14.416 | Balestra leggera Ferro I |
| Balestra leggera Ferro III | +48% | — | — | — | — | — | Dosbiscus ×21<br>Mosca corno ×21<br>Minerale di dragonite ×11 | 24.291 | Balestra leggera Ferro II |
| Balestra leggera Ferro IV | +64% | — | — | — | — | — | Grancorno ×46<br>Scarabeo farfalla ×46<br>Minerale di dragonite ×23 | 35.361 | Balestra leggera Ferro III |
| Balestra leggera Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×52<br>Insetto drago ×52<br>Minerale di carbalite ×27 | 47.423 | Balestra leggera Ferro IV |
| Balestra leggera Ferro VI | +101% | — | — | — | — | — | Erba lunare ×59<br>Insetto drago ×59<br>Ticket sfida II ×1 | 60.344 | Balestra leggera Ferro V |
| Balestra leggera Ferro VII | +123% | — | — | — | — | — | Erba lunare ×77<br>Insetto drago ×77 | 73.265 | Balestra leggera Ferro VI |
| Balestra leggera Ferro VIII | +146% | — | — | — | — | — | Erba lunare ×100<br>Insetto drago ×100 | 86.186 | Balestra leggera Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Balestra leggera Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×11<br>Minerale di dragonite ×7 | 34.932 | Balestra leggera Brutale I |
| Balestra leggera Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×23<br>Minerale di meldspar ×14 | 57.891 | Balestra leggera Brutale II |
| Balestra leggera Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×63<br>Nargacuga: Zanna ×126<br>Minerale di fucium ×37 | 83.543 | Balestra leggera Brutale III |
| Balestra leggera Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×92<br>Diablos nera: Guscio ×184<br>Minerale di eltalite ×52 | 111.442 | Balestra leggera Brutale IV |
| Balestra leggera Brutale VI | +121% | -20% | — | — | — | — | Monoblos bianco: Gemma ×38<br>Monoblos bianco: Corno ×125<br>Ticket sfida III ×1 | 141.294 | Balestra leggera Brutale V |
| Balestra leggera Brutale VII | +145% | -20% | — | — | — | — | Monoblos bianco: Gemma ×50<br>Monoblos bianco: Corno ×163 | 171.146 | Balestra leggera Brutale VI |
| Balestra leggera Brutale VIII | +171% | -20% | — | — | — | — | Monoblos bianco: Gemma ×65<br>Monoblos bianco: Corno ×211 | 200.998 | Balestra leggera Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Tuono I | +110% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×13<br>Khezu: Pelle ×27<br>Kirin: Pelliccia ×27 | 30.722 | — |
| Balestra leggera Tuono II | +160% | — | — | — | — | 15% | Kirin: Pelliccia ×76<br>Kirin: Criniera ×151<br>Minerale di fucium ×41 | 83.543 | Balestra leggera Tuono I |
| Balestra leggera Tuono III | +222% | — | — | — | — | 15% | Astalos: Membrana ×158<br>Astalos: Scaglia ×315<br>Pietra focaia ×87 | 147.479 | Balestra leggera Tuono II |
| Balestra leggera Tuono IV | +298% | — | — | — | — | 15% | Zinogre: Pelo ×258<br>Zinogre: Artiglio ×515<br>Pietra Ultimas ×138 | 219.737 | Balestra leggera Tuono III |
| Balestra leggera Tuono V | +393% | — | — | — | — | 15% | Khezu rosso: Gemma ×418<br>Khezu rosso: Pelle ×832<br>Pietra Ultimas ×197 | 298.827 | Balestra leggera Tuono IV |
| Balestra leggera Tuono VI | +511% | — | — | — | — | 15% | Rajang furioso: Gemma ×559<br>Rajang furioso: Pelle ×1.115<br>Ticket sfida IV ×1 | 383.798 | Balestra leggera Tuono V |
| Balestra leggera Tuono VII | +656% | — | — | — | — | 15% | Rajang furioso: Gemma ×726<br>Rajang furioso: Pelle ×1.450<br>Ticket sfida VI ×1 | 468.769 | Balestra leggera Tuono VI |
| Balestra leggera Tuono VIII | +836% | — | — | — | — | 15% | Rajang furioso: Gemma ×938<br>Rajang furioso: Pelle ×1.873<br>Ticket sfida VI ×1 | 553.740 | Balestra leggera Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Il Tuono ×0,9 di attacco; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Status I | +98% | — | — | — | 10% | — | Iodrome: Gemma ×13<br>Gypceros: Cresta ×27<br>Nerscylla: Seta ×27 | 26.657 | — |
| Balestra leggera Status II | +146% | — | — | — | 16% | — | Gypceros: Cresta ×76<br>Gypceros: Pelle ×151<br>Minerale di fucium ×41 | 78.221 | Balestra leggera Status I |
| Balestra leggera Status III | +204% | — | — | — | 21% | — | Nerscylla: Seta ×158<br>Nerscylla: Carapace ×315<br>Pietra focaia ×87 | 141.294 | Balestra leggera Status II |
| Balestra leggera Status IV | +276% | — | — | — | 27% | — | Malfestio: Piuma ×258<br>Malfestio: Becco ×515<br>Pietra Ultimas ×138 | 212.868 | Balestra leggera Status III |
| Balestra leggera Status V | +366% | — | — | — | 33% | — | Chameleos: Gemma ×418<br>Chameleos: Coda ×832<br>Pietra Ultimas ×197 | 291.383 | Balestra leggera Status IV |
| Balestra leggera Status VI | +477% | — | — | — | 39% | — | Najarala: Gemma ×559<br>Najarala: Scaglia ×1.115<br>Ticket sfida IV ×1 | 375.850 | Balestra leggera Status V |
| Balestra leggera Status VII | +615% | — | — | — | 44% | — | Najarala: Gemma ×726<br>Najarala: Scaglia ×1.450<br>Ticket sfida VI ×1 | 460.317 | Balestra leggera Status VI |
| Balestra leggera Status VIII | +785% | — | — | — | 50% | — | Najarala: Gemma ×938<br>Najarala: Scaglia ×1.873<br>Ticket sfida VI ×1 | 544.784 | Balestra leggera Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Marea I | +110% | — | +20% | — | — | — | Ceanataur: Artiglio ×20<br>Daimyo Hermitaur: Chela ×40<br>Ludroth Reale: Criniera ×40 | 41.501 | — |
| Balestra leggera Marea II | +160% | — | +20% | — | — | — | Ludroth Reale: Criniera ×94<br>Ludroth Reale: Scaglia ×189<br>Minerale di eltalite ×41 | 100.034 | Balestra leggera Marea I |
| Balestra leggera Marea III | +222% | — | +20% | — | — | — | Gobul: Esca ×184<br>Gobul: Pelle ×369<br>Allfire Stone ×95 | 169.654 | Balestra leggera Marea II |
| Balestra leggera Marea IV | +298% | — | +20% | — | — | — | Mizutsune: Scaglia ×291<br>Mizutsune: Pinna ×580<br>Pietra Ultimas ×154 | 247.764 | Balestra leggera Marea III |
| Balestra leggera Marea V | +393% | — | +20% | — | — | — | Plesioth verde: Gemma ×418<br>Plesioth verde: Squama ×832<br>Cristallo dell'aurora ×215 | 332.920 | Balestra leggera Marea IV |
| Balestra leggera Marea VI | +511% | — | +20% | — | — | — | Amatsu: Gemma ×601<br>Amatsu: Pleura ×1.200<br>Ticket sfida IV ×1 | 424.175 | Balestra leggera Marea V |
| Balestra leggera Marea VII | +656% | — | +20% | — | — | — | Amatsu: Gemma ×781<br>Amatsu: Pleura ×1.561<br>Ticket sfida VI ×1 | 515.430 | Balestra leggera Marea VI |
| Balestra leggera Marea VIII | +836% | — | +20% | — | — | — | Amatsu: Gemma ×1.009<br>Amatsu: Pleura ×2.017<br>Ticket sfida VI ×1 | 606.685 | Balestra leggera Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×10,70 all'VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Fiamma I | +140% | — | — | — | — | — | Rathalos azzurro: Gemma ×20<br>Uragaan: Mento ×40<br>Gravios nero: Midollo ×40 | 53.066 | — |
| Balestra leggera Fiamma II | +197% | — | — | — | — | — | Brachydios: Melma ×94<br>Brachydios: Scaglia ×189<br>Minerale di eltalite ×50 | 114.344 | Balestra leggera Fiamma I |
| Balestra leggera Fiamma III | +268% | — | — | — | — | — | Rathian dorata: Ala ×212<br>Rathian dorata: Scaglia ×420<br>Allfire Stone ×95 | 185.973 | Balestra leggera Fiamma II |
| Balestra leggera Fiamma IV | +355% | — | — | — | — | — | Rathalos argentato: Corazza ×322<br>Rathalos argentato: Scaglia ×644<br>Pietra Ultimas ×154 | 265.715 | Balestra leggera Fiamma III |
| Balestra leggera Fiamma V | +464% | — | — | — | — | — | Akantor: Gemma ×454<br>Akantor: Mascella ×908<br>Cristallo dell'aurora ×234 | 352.266 | Balestra leggera Fiamma IV |
| Balestra leggera Fiamma VI | +598% | — | — | — | — | — | Lunastra: Gemma ×601<br>Lunastra: Criniera ×1.200<br>Ticket sfida V ×1 | 444.751 | Balestra leggera Fiamma V |
| Balestra leggera Fiamma VII | +764% | — | — | — | — | — | Lunastra: Gemma ×781<br>Lunastra: Criniera ×1.561<br>Ticket sfida VI ×1 | 537.236 | Balestra leggera Fiamma VI |
| Balestra leggera Fiamma VIII | +970% | — | — | — | — | — | Lunastra: Gemma ×1.009<br>Lunastra: Criniera ×2.017<br>Ticket sfida VI ×1 | 629.721 | Balestra leggera Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Gelo I | +110% | +25% | — | — | — | — | Gammoth: Gemma ×27<br>Blangonga rame: Pelle ×53<br>Kushala Daora ruggine: Piastra ×53 | 78.221 | — |
| Balestra leggera Gelo II | +160% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×113<br>Kushala Daora ruggine: Scaglia ×227<br>Pietra focaia ×60 | 141.294 | Balestra leggera Gelo I |
| Balestra leggera Gelo III | +222% | +25% | — | — | — | — | Akantor: Mascella ×212<br>Akantor: Scaglia ×420<br>Pietra Ultimas ×110 | 212.868 | Balestra leggera Gelo II |
| Balestra leggera Gelo IV | +298% | +25% | — | — | — | — | Lunastra: Criniera ×356<br>Lunastra: Scaglia ×709<br>Pietra Ultimas ×166 | 291.383 | Balestra leggera Gelo III |
| Balestra leggera Gelo V | +393% | +25% | — | — | — | — | Ukanlos: Gemma ×454<br>Ukanlos: Zanna ×908<br>Cristallo dell'aurora ×234 | 375.850 | Balestra leggera Gelo IV |
| Balestra leggera Gelo VI | +511% | +25% | — | — | — | — | Shagaru Magala: Gemma ×645<br>Shagaru Magala: Mantello ×1.287<br>Ticket sfida V ×1 | 465.576 | Balestra leggera Gelo V |
| Balestra leggera Gelo VII | +656% | +25% | — | — | — | — | Shagaru Magala: Gemma ×838<br>Shagaru Magala: Mantello ×1.672<br>Ticket sfida VI ×1 | 555.302 | Balestra leggera Gelo VI |
| Balestra leggera Gelo VIII | +836% | +25% | — | — | — | — | Shagaru Magala: Gemma ×1.083<br>Shagaru Magala: Mantello ×2.161<br>Ticket sfida VI ×1 | 645.028 | Balestra leggera Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Drago I | +110% | — | — | 1 | — | — | Chameleos: Gemma ×40<br>Gore Magala: Corno ×80<br>Valstrax: Scaglia ×80 | 135.179 | — |
| Balestra leggera Drago II | +160% | — | — | 1 | — | — | Valstrax: Scaglia ×151<br>Valstrax: Membrana ×302<br>Allfire Stone ×76 | 200.986 | Balestra leggera Drago I |
| Balestra leggera Drago III | +222% | — | — | 1 | — | — | Deviljho: Zanna ×262<br>Deviljho: Scaglia ×524<br>Pietra Ultimas ×131 | 272.986 | Balestra leggera Drago II |
| Balestra leggera Drago IV | +298% | — | — | 2 | — | — | Alatreon: Placca ×386<br>Alatreon: Scaglia ×773<br>Cristallo dell'aurora ×199 | 350.319 | Balestra leggera Drago III |
| Balestra leggera Drago V | +393% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×530<br>Lao-Shan Lung: Roccia ×1.060<br>Cristallo dell'aurora ×268 | 432.375 | Balestra leggera Drago IV |
| Balestra leggera Drago VI | +511% | — | — | 2 | — | — | Shen Gaoren: Gemma ×686<br>Shen Gaoren: Corazza ×1.372<br>Ticket sfida V ×1 | 518.697 | Balestra leggera Drago V |
| Balestra leggera Drago VII | +656% | — | — | 3 | — | — | Shen Gaoren: Gemma ×892<br>Shen Gaoren: Corazza ×1.784<br>Ticket sfida VI ×1 | 605.019 | Balestra leggera Drago VI |
| Balestra leggera Drago VIII | +836% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.153<br>Shen Gaoren: Corazza ×2.305<br>Ticket sfida VI ×1 | 691.341 | Balestra leggera Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Balestra leggera Antico I | +130% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×365<br>Fatalis: Occhio ×730<br>Cristallo dell'aurora ×160 | 546.898 | — |
| Balestra leggera Antico II | +186% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×551<br>Fatalis: Occhio ×1.102<br>Cristallo eterno ×259 | 573.268 | Balestra leggera Antico I |
| Balestra leggera Antico III | +256% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×811<br>Fatalis cremisi: Corno ×1.617<br>Cristallo eterno ×393 | 599.958 | Balestra leggera Antico II |
| Balestra leggera Antico IV | +343% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×994<br>Fatalis cremisi: Corno ×1.987<br>Cristallo eterno ×494 | 626.959 | Balestra leggera Antico III |
| Balestra leggera Antico V | +451% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.233<br>Fatalis bianco: Mantello ×2.466<br>Cristallo eterno ×612 | 654.265 | Balestra leggera Antico IV |
| Balestra leggera Antico VI | +585% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.399<br>Fatalis bianco: Mantello ×2.793<br>Ticket sfida V ×1 | 681.869 | Balestra leggera Antico V |
| Balestra leggera Antico VII | +752% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×1.818<br>Fatalis bianco: Mantello ×3.631<br>Ticket sfida VI ×1 | 709.473 | Balestra leggera Antico VI |
| Balestra leggera Antico VIII | +960% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.350<br>Fatalis bianco: Mantello ×4.692<br>Ticket sfida VI ×1 | 737.077 | Balestra leggera Antico VII |

</div>


## Gemme Maestro e Dio

Dal livello 400. Valgono **solo con un'arma Balestra leggera**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.

| Gemma | Abilità | Gemme richieste | Zenny |
|---|---|---|---|
| [Gemma Maestro della Balestra leggera I](../oggetti/gemma-maestro-della-balestra-leggera-i.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Attacco forte III](../oggetti/gemma-attacco-forte-iii.md) ×10<br>[Gemma Adrenalina III](../oggetti/gemma-adrenalina-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Balestra leggera II](../oggetti/gemma-maestro-della-balestra-leggera-ii.md) | [Lampo](../abilita/lampo.md) +2, [Lupo solitario](../abilita/lupo-solitario.md) +3 | [Gemma Lupo solitario III](../oggetti/gemma-lupo-solitario-iii.md) ×10<br>[Gemma Lampo II](../oggetti/gemma-lampo-ii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Balestra leggera III](../oggetti/gemma-maestro-della-balestra-leggera-iii.md) | [Furia](../abilita/furia.md) +3, [Pazienza](../abilita/pazienza.md) +1 | [Gemma Pazienza I](../oggetti/gemma-pazienza-i.md) ×10<br>[Gemma Furia III](../oggetti/gemma-furia-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Balestra leggera IV](../oggetti/gemma-maestro-della-balestra-leggera-iv.md) | [Anormalità](../abilita/anormalita.md) +3, [Recupero](../abilita/recupero.md) +3 | [Gemma Anormalità III](../oggetti/gemma-anormalita-iii.md) ×10<br>[Gemma Recupero III](../oggetti/gemma-recupero-iii.md) ×10 | 33.333.333 |
| [Gemma Maestro della Balestra leggera V](../oggetti/gemma-maestro-della-balestra-leggera-v.md) | [Oscurità](../abilita/oscurita.md) +2, [Scherma](../abilita/scherma.md) +3 | [Gemma Oscurità II](../oggetti/gemma-oscurita-ii.md) ×10<br>[Gemma Scherma III](../oggetti/gemma-scherma-iii.md) ×10 | 33.333.333 |
| [Gemma Dio della Balestra leggera](../oggetti/gemma-dio-della-balestra-leggera.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Anormalità](../abilita/anormalita.md) +3, [Oscurità](../abilita/oscurita.md) +2, [Scherma](../abilita/scherma.md) +3, [Recupero](../abilita/recupero.md) +3, [Adrenalina](../abilita/adrenalina.md) +3 | [Gemma Maestro della Balestra leggera I](../oggetti/gemma-maestro-della-balestra-leggera-i.md) ×1<br>[Gemma Maestro della Balestra leggera II](../oggetti/gemma-maestro-della-balestra-leggera-ii.md) ×1<br>[Gemma Maestro della Balestra leggera III](../oggetti/gemma-maestro-della-balestra-leggera-iii.md) ×1<br>[Gemma Maestro della Balestra leggera IV](../oggetti/gemma-maestro-della-balestra-leggera-iv.md) ×1<br>[Gemma Maestro della Balestra leggera V](../oggetti/gemma-maestro-della-balestra-leggera-v.md) ×1 | 166.666.665 |

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.13 (parte 2) | **Balestra leggera** 1,2 **+0,05** per ogni stato sul mostro |
| 0.12.1 | **Lancia-fucile**: x1,5 (era 1,3) · **Balestra leggera**: x1,1 (era 1,2) |
| 0.11.4 | **Balestra leggera**: ×1,2 (prima 1,3) |
| 0.10.3 | Probabilità di applicare uno stato a ogni colpo: dal 30% al 50% (in media 3 stati ogni 6 attacchi invece di 1-2). Visto che fa più danno per ogni stato sul mostro, anche il suo danno sale un po' |
| 0.10.3 | Le mosse speciali delle armi ora compaiono nel messaggio della caccia accanto al danno, visibili a tutti: note e recital del Corno, estratti del Falcione, proiettili della Balestra leggera (con lo stato applicato), cariche dello Spadone, colpi delle Doppie lame, spari ed esplosivo della Lancia-fucile, scariche della Lama caricata, trasformazione della Spadascia, esplosione del ryuki dei Tonfa, colpo potenziato della Balestra pesante, spirito della Spada lunga, oli di Spada e scudo e Tutto per tutto |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
