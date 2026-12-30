# Falcione

Arma da taglio. Tre colpi raccolgono gli estratti, tre li sfruttano; ogni colpo avvelena.

## Come si calcola il danno

1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.
2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).
3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).
4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per **×1,2** più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).
5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).

**Esempio:** al livello 100 (attacco 233) con **Falcione Osso VI** (attacco ×1,772), il primo colpo della combo (×1,2) vale 233 × 1,772 × 1,2 ≈ **495**, prima di critico e difesa del mostro.

Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).

## Combo

Giro di **6 colpi**: i primi 3 raccolgono gli **estratti**, gli ultimi 3 li sfruttano.

| Colpo | Danno |
|---|---|
| 1, 4 | ×1,2 |
| 2, 5 | ×1,4 |
| 3, 6 | ×1,7 |

- Colpi 1-3: ogni colpo prende un estratto che **non hai ancora** (al colpo 1 si ricomincia da zero), quindi dopo 3 colpi li hai tutti e tre.
- Colpi 4-6: gli estratti valgono:

| Estratto | Effetto |
|---|---|
| rosso | attacco +5% |
| giallo | difesa +5% contro i contrattacchi |
| bianco | affinità +5 |

- **Tutti e tre insieme**: +10% ciascuno e, a ogni colpo 4-6, 33% di probabilità di un **estratto verde** che cura il **5%** della vita massima.
- **Ogni colpo** avvelena il mostro (uno stack di veleno).

## Armi

Si parte da un grado I qualsiasi, per esempio **Falcione Osso I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.

<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em"><svg class="albero" viewBox="0 0 846 124" width="846" style="display:block;min-width:560px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t8"><title id="alb-t8">I rami delle armi: ognuno va dal grado I all'VIII</title><defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs><a href="?ramo=iniziale#armi" data-imposta="ramo" data-v="iniziale"><title>Mostra le armi del ramo Iniziale</title><rect class="nodo r-iniziale" fill="#eee8dc" stroke="#8a7a5c" stroke-width="1.5" x="8" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="28" text-anchor="middle">Iniziale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="45" text-anchor="middle">Osso I–VIII</text></a><a href="?ramo=fattoria#armi" data-imposta="ramo" data-v="fattoria"><title>Mostra le armi del ramo Fattoria</title><rect class="nodo r-fattoria" fill="#e3e1d8" stroke="#7d7a6c" stroke-width="1.5" x="178" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="28" text-anchor="middle">Fattoria</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="45" text-anchor="middle">Ferro I–VIII</text></a><a href="?ramo=brutale#armi" data-imposta="ramo" data-v="brutale"><title>Mostra le armi del ramo Brutale</title><rect class="nodo r-brutale" fill="#e8d2bd" stroke="#8f5f36" stroke-width="1.5" x="348" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="28" text-anchor="middle">Brutale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="45" text-anchor="middle">Brutale I–VIII</text></a><a href="?ramo=tuono#armi" data-imposta="ramo" data-v="tuono"><title>Mostra le armi del ramo Tuono</title><rect class="nodo r-tuono" fill="#f6e7a4" stroke="#a8871a" stroke-width="1.5" x="518" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="28" text-anchor="middle">Tuono</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="45" text-anchor="middle">Tuono I–VIII</text></a><a href="?ramo=status#armi" data-imposta="ramo" data-v="status"><title>Mostra le armi del ramo Status</title><rect class="nodo r-status" fill="#d9ebc4" stroke="#5d8a33" stroke-width="1.5" x="688" y="8" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="28" text-anchor="middle">Status</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="45" text-anchor="middle">Status I–VIII</text></a><a href="?ramo=acqua#armi" data-imposta="ramo" data-v="acqua"><title>Mostra le armi del ramo Acqua</title><rect class="nodo r-acqua" fill="#c9def5" stroke="#3b6ea8" stroke-width="1.5" x="8" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="83" y="90" text-anchor="middle">Acqua</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="83" y="107" text-anchor="middle">Marea I–VIII</text></a><a href="?ramo=fuoco#armi" data-imposta="ramo" data-v="fuoco"><title>Mostra le armi del ramo Fuoco</title><rect class="nodo r-fuoco" fill="#f6c7b6" stroke="#b4472a" stroke-width="1.5" x="178" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="253" y="90" text-anchor="middle">Fuoco</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="253" y="107" text-anchor="middle">Fiamma I–VIII</text></a><a href="?ramo=ghiaccio#armi" data-imposta="ramo" data-v="ghiaccio"><title>Mostra le armi del ramo Ghiaccio</title><rect class="nodo r-ghiaccio" fill="#d3f0f2" stroke="#3c99a3" stroke-width="1.5" x="348" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="423" y="90" text-anchor="middle">Ghiaccio</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="423" y="107" text-anchor="middle">Gelo I–VIII</text></a><a href="?ramo=drago#armi" data-imposta="ramo" data-v="drago"><title>Mostra le armi del ramo Drago</title><rect class="nodo r-drago" fill="#e0d0ee" stroke="#6d4592" stroke-width="1.5" x="518" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="593" y="90" text-anchor="middle">Drago</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="593" y="107" text-anchor="middle">Drago I–VIII</text></a><a href="?ramo=finale#armi" data-imposta="ramo" data-v="finale"><title>Mostra le armi del ramo Finale</title><rect class="nodo r-finale" fill="#f1d9a0" stroke="#8c1f1f" stroke-width="2.5" x="688" y="70" width="150" height="46" rx="7"/><text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="763" y="90" text-anchor="middle">Finale</text><text class="sotto" fill="#4a3f33" font-size="11.5" x="763" y="107" text-anchor="middle">Antico I–VIII</text></a></svg></div>

<p class="selettore"><label>Ramo <select data-sel="ramo"><option value="iniziale" selected>Iniziale</option><option value="fattoria">Fattoria</option><option value="brutale">Brutale</option><option value="tuono">Tuono</option><option value="status">Status</option><option value="acqua">Acqua</option><option value="fuoco">Fuoco</option><option value="ghiaccio">Ghiaccio</option><option value="drago">Drago</option><option value="finale">Finale</option></select></label></p>

<div class="blocco" data-blocco="ramo" data-v="iniziale" markdown>

<p class="blocco-titolo">Ramo Iniziale</p>

*Base, materiali facili (mostri piccoli).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Osso I | +10% | — | — | — | — | — | Giaprey: Scaglia ×2 | 40 | — |
| Falcione Osso II | +21% | — | — | — | — | — | Conga: Pelliccia ×4<br>Minerale di ferro ×3 | 715 | Falcione Osso I |
| Falcione Osso III | +33% | — | — | — | — | — | Velociprey: Scaglia ×6<br>Minerale di ferro ×4 | 1.601 | Falcione Osso II |
| Falcione Osso IV | +46% | — | — | — | — | — | Remobra: Pelle ×14<br>Cristallo terra ×9 | 2.648 | Falcione Osso III |
| Falcione Osso V | +61% | — | — | — | — | — | Hornetaur: Carapace ×16<br>Cristallo terra ×10 | 3.818 | Falcione Osso IV |
| Falcione Osso VI | +77% | — | — | 1 | — | — | Cephalos: Scaglia ×18<br>Cristallo terra ×11<br>Ticket sfida I ×1 | 5.091 | Falcione Osso V |
| Falcione Osso VII | +95% | — | — | 1 | — | — | Cephalos: Scaglia ×23<br>Cristallo terra ×14 | 6.364 | Falcione Osso VI |
| Falcione Osso VIII | +114% | — | — | 1 | — | — | Cephalos: Scaglia ×31<br>Cristallo terra ×19 | 7.637 | Falcione Osso VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fattoria" markdown>

<p class="blocco-titolo">Ramo Fattoria</p>

*Materiali di fattoria: l'Osso +10% al grado I, fino a +15% all'VIII.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Ferro I | +21% | — | — | — | — | — | Pianta da linfa ×10<br>Insetto ercole ×10<br>Cristallo terra ×5 | 6.096 | — |
| Falcione Ferro II | +34% | — | — | — | — | — | Dosbiscus ×14<br>Insetto ercole ×14<br>Minerale di machalite ×7 | 14.416 | Falcione Ferro I |
| Falcione Ferro III | +48% | — | — | — | — | — | Dosbiscus ×21<br>Mosca corno ×21<br>Minerale di dragonite ×11 | 24.291 | Falcione Ferro II |
| Falcione Ferro IV | +64% | — | — | — | — | — | Grancorno ×46<br>Scarabeo farfalla ×46<br>Minerale di dragonite ×23 | 35.361 | Falcione Ferro III |
| Falcione Ferro V | +82% | — | — | — | — | — | Tarassaco prismatico ×52<br>Insetto drago ×52<br>Minerale di carbalite ×27 | 47.423 | Falcione Ferro IV |
| Falcione Ferro VI | +101% | — | — | 1 | — | — | Erba lunare ×59<br>Insetto drago ×59<br>Ticket sfida II ×1 | 60.344 | Falcione Ferro V |
| Falcione Ferro VII | +123% | — | — | 1 | — | — | Erba lunare ×77<br>Insetto drago ×77 | 73.265 | Falcione Ferro VI |
| Falcione Ferro VIII | +146% | — | — | 1 | — | — | Erba lunare ×100<br>Insetto drago ×100 | 86.186 | Falcione Ferro VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="brutale" markdown>

<p class="blocco-titolo">Ramo Brutale</p>

*Mostri senza elemento: il Ferro +10% di attacco, affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Brutale I | +33% | -20% | — | — | — | — | Barroth: Guscio ×8<br>Minerale di machalite ×5 | 15.445 | — |
| Falcione Brutale II | +47% | -20% | — | — | — | — | Tetsucabra: Pelle ×11<br>Minerale di dragonite ×7 | 34.932 | Falcione Brutale I |
| Falcione Brutale III | +63% | -20% | — | — | — | — | Tigrex: Scaglia ×23<br>Minerale di meldspar ×14 | 57.891 | Falcione Brutale II |
| Falcione Brutale IV | +81% | -20% | — | — | — | — | Nargacuga: Pelle ×63<br>Nargacuga: Zanna ×126<br>Minerale di fucium ×37 | 83.543 | Falcione Brutale III |
| Falcione Brutale V | +100% | -20% | — | — | — | — | Diablos nera: Corno ×92<br>Diablos nera: Guscio ×184<br>Minerale di eltalite ×52 | 111.442 | Falcione Brutale IV |
| Falcione Brutale VI | +121% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×38<br>Monoblos bianco: Corno ×125<br>Ticket sfida III ×1 | 141.294 | Falcione Brutale V |
| Falcione Brutale VII | +145% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×50<br>Monoblos bianco: Corno ×163 | 171.146 | Falcione Brutale VI |
| Falcione Brutale VIII | +171% | -20% | — | 1 | — | — | Monoblos bianco: Gemma ×65<br>Monoblos bianco: Corno ×211 | 200.998 | Falcione Brutale VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="tuono" markdown>

<p class="blocco-titolo">Ramo Tuono</p>

*Elementale: ignora il 15% della difesa del mostro.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Tuono I | +109% | — | — | — | — | 15% | Grande Insetto Tuono: Nucleo tonante ×15<br>Khezu: Pelle ×30<br>Kirin: Pelliccia ×30 | 30.722 | — |
| Falcione Tuono II | +137% | — | — | — | — | 15% | Kirin: Pelliccia ×92<br>Kirin: Criniera ×182<br>Minerale di fucium ×50 | 83.543 | Falcione Tuono I |
| Falcione Tuono III | +168% | — | — | — | — | 15% | Astalos: Membrana ×206<br>Astalos: Scaglia ×410<br>Pietra focaia ×114 | 147.479 | Falcione Tuono II |
| Falcione Tuono IV | +204% | — | — | — | — | 15% | Zinogre: Pelo ×362<br>Zinogre: Artiglio ×721<br>Pietra Ultimas ×194 | 219.737 | Falcione Tuono III |
| Falcione Tuono V | +246% | — | — | — | — | 15% | Khezu rosso: Gemma ×627<br>Khezu rosso: Pelle ×1.248<br>Pietra Ultimas ×296 | 298.827 | Falcione Tuono IV |
| Falcione Tuono VI | +293% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×895<br>Rajang furioso: Pelle ×1.784<br>Ticket sfida IV ×1 | 383.798 | Falcione Tuono V |
| Falcione Tuono VII | +347% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×1.235<br>Rajang furioso: Pelle ×2.465<br>Ticket sfida VI ×1 | 468.769 | Falcione Tuono VI |
| Falcione Tuono VIII | +408% | — | — | 1 | — | 15% | Rajang furioso: Gemma ×1.689<br>Rajang furioso: Pelle ×3.372<br>Ticket sfida VI ×1 | 553.740 | Falcione Tuono VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="status" markdown>

<p class="blocco-titolo">Ramo Status</p>

*Lo stesso attacco del Tuono; avvelena sempre il mostro al primo colpo del giocatore, poi la % (dal 10 al 50) vale per paralisi e sonno.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Status I | +109% | — | — | — | 10% | — | Iodrome: Gemma ×15<br>Gypceros: Cresta ×30<br>Nerscylla: Seta ×30 | 26.657 | — |
| Falcione Status II | +137% | — | — | — | 16% | — | Gypceros: Cresta ×92<br>Gypceros: Pelle ×182<br>Minerale di fucium ×50 | 78.221 | Falcione Status I |
| Falcione Status III | +168% | — | — | — | 21% | — | Nerscylla: Seta ×206<br>Nerscylla: Carapace ×410<br>Pietra focaia ×114 | 141.294 | Falcione Status II |
| Falcione Status IV | +204% | — | — | — | 27% | — | Malfestio: Piuma ×362<br>Malfestio: Becco ×721<br>Pietra Ultimas ×194 | 212.868 | Falcione Status III |
| Falcione Status V | +246% | — | — | — | 33% | — | Chameleos: Gemma ×627<br>Chameleos: Coda ×1.248<br>Pietra Ultimas ×296 | 291.383 | Falcione Status IV |
| Falcione Status VI | +293% | — | — | 1 | 39% | — | Najarala: Gemma ×895<br>Najarala: Scaglia ×1.784<br>Ticket sfida IV ×1 | 375.850 | Falcione Status V |
| Falcione Status VII | +347% | — | — | 1 | 44% | — | Najarala: Gemma ×1.235<br>Najarala: Scaglia ×2.465<br>Ticket sfida VI ×1 | 460.317 | Falcione Status VI |
| Falcione Status VIII | +408% | — | — | 1 | 50% | — | Najarala: Gemma ×1.689<br>Najarala: Scaglia ×3.372<br>Ticket sfida VI ×1 | 544.784 | Falcione Status VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="acqua" markdown>

<p class="blocco-titolo">Ramo Acqua</p>

*Elementale: critico +0,2.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Marea I | +109% | — | +20% | — | — | — | Ceanataur: Artiglio ×22<br>Daimyo Hermitaur: Chela ×44<br>Ludroth Reale: Criniera ×44 | 41.501 | — |
| Falcione Marea II | +137% | — | +20% | — | — | — | Ludroth Reale: Criniera ×113<br>Ludroth Reale: Scaglia ×227<br>Minerale di eltalite ×50 | 100.034 | Falcione Marea I |
| Falcione Marea III | +168% | — | +20% | — | — | — | Gobul: Esca ×240<br>Gobul: Pelle ×480<br>Allfire Stone ×124 | 169.654 | Falcione Marea II |
| Falcione Marea IV | +204% | — | +20% | — | — | — | Mizutsune: Scaglia ×408<br>Mizutsune: Pinna ×812<br>Pietra Ultimas ×216 | 247.764 | Falcione Marea III |
| Falcione Marea V | +246% | — | +20% | — | — | — | Plesioth verde: Gemma ×627<br>Plesioth verde: Squama ×1.248<br>Cristallo dell'aurora ×323 | 332.920 | Falcione Marea IV |
| Falcione Marea VI | +293% | — | +20% | 1 | — | — | Amatsu: Gemma ×962<br>Amatsu: Pleura ×1.920<br>Ticket sfida IV ×1 | 424.175 | Falcione Marea V |
| Falcione Marea VII | +347% | — | +20% | 1 | — | — | Amatsu: Gemma ×1.328<br>Amatsu: Pleura ×2.654<br>Ticket sfida VI ×1 | 515.430 | Falcione Marea VI |
| Falcione Marea VIII | +408% | — | +20% | 1 | — | — | Amatsu: Gemma ×1.817<br>Amatsu: Pleura ×3.631<br>Ticket sfida VI ×1 | 606.685 | Falcione Marea VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="fuoco" markdown>

<p class="blocco-titolo">Ramo Fuoco</p>

*Elementale: l'attacco più alto (fino a ×5,66 all'VIII), affinità -20%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Fiamma I | +124% | -20% | — | — | — | — | Rathalos azzurro: Gemma ×22<br>Uragaan: Mento ×44<br>Gravios nero: Midollo ×44 | 53.066 | — |
| Falcione Fiamma II | +156% | -20% | — | — | — | — | Brachydios: Melma ×113<br>Brachydios: Scaglia ×227<br>Minerale di eltalite ×60 | 114.344 | Falcione Fiamma I |
| Falcione Fiamma III | +192% | -20% | — | — | — | — | Rathian dorata: Ala ×276<br>Rathian dorata: Scaglia ×546<br>Allfire Stone ×124 | 185.973 | Falcione Fiamma II |
| Falcione Fiamma IV | +233% | -20% | — | — | — | — | Rathalos argentato: Corazza ×451<br>Rathalos argentato: Scaglia ×902<br>Pietra Ultimas ×216 | 265.715 | Falcione Fiamma III |
| Falcione Fiamma V | +280% | -20% | — | — | — | — | Akantor: Gemma ×681<br>Akantor: Mascella ×1.362<br>Cristallo dell'aurora ×351 | 352.266 | Falcione Fiamma IV |
| Falcione Fiamma VI | +334% | -20% | — | 1 | — | — | Lunastra: Gemma ×962<br>Lunastra: Criniera ×1.920<br>Ticket sfida V ×1 | 444.751 | Falcione Fiamma V |
| Falcione Fiamma VII | +396% | -20% | — | 1 | — | — | Lunastra: Gemma ×1.328<br>Lunastra: Criniera ×2.654<br>Ticket sfida VI ×1 | 537.236 | Falcione Fiamma VI |
| Falcione Fiamma VIII | +466% | -20% | — | 1 | — | — | Lunastra: Gemma ×1.817<br>Lunastra: Criniera ×3.631<br>Ticket sfida VI ×1 | 629.721 | Falcione Fiamma VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="ghiaccio" markdown>

<p class="blocco-titolo">Ramo Ghiaccio</p>

*Elementale: affinità 25%.*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Gelo I | +109% | +25% | — | — | — | — | Gammoth: Gemma ×30<br>Blangonga rame: Pelle ×59<br>Kushala Daora ruggine: Piastra ×59 | 78.221 | — |
| Falcione Gelo II | +137% | +25% | — | — | — | — | Kushala Daora ruggine: Piastra ×136<br>Kushala Daora ruggine: Scaglia ×273<br>Pietra focaia ×72 | 141.294 | Falcione Gelo I |
| Falcione Gelo III | +168% | +25% | — | — | — | — | Barioth: Zanna ×276<br>Barioth: Pelliccia ×546<br>Pietra Ultimas ×143 | 212.868 | Falcione Gelo II |
| Falcione Gelo IV | +204% | +25% | — | — | — | — | Gammoth: Zanna ×499<br>Gammoth: Pelliccia ×993<br>Pietra Ultimas ×233 | 291.383 | Falcione Gelo III |
| Falcione Gelo V | +246% | +25% | — | — | — | — | Ukanlos: Gemma ×681<br>Ukanlos: Zanna ×1.362<br>Cristallo dell'aurora ×351 | 375.850 | Falcione Gelo IV |
| Falcione Gelo VI | +293% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.032<br>Shagaru Magala: Mantello ×2.060<br>Ticket sfida V ×1 | 465.576 | Falcione Gelo V |
| Falcione Gelo VII | +347% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.425<br>Shagaru Magala: Mantello ×2.843<br>Ticket sfida VI ×1 | 555.302 | Falcione Gelo VI |
| Falcione Gelo VIII | +408% | +25% | — | 1 | — | — | Shagaru Magala: Gemma ×1.950<br>Shagaru Magala: Mantello ×3.890<br>Ticket sfida VI ×1 | 645.028 | Falcione Gelo VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="drago" markdown>

<p class="blocco-titolo">Ramo Drago</p>

*Elementale: slot gemma 1 / 2 / 3 (I-III, IV-VI, VII-VIII).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Drago I | +109% | — | — | 1 | — | — | Chameleos: Gemma ×44<br>Gore Magala: Corno ×88<br>Valstrax: Scaglia ×88 | 135.179 | — |
| Falcione Drago II | +137% | — | — | 1 | — | — | Valstrax: Scaglia ×182<br>Valstrax: Membrana ×363<br>Allfire Stone ×92 | 200.986 | Falcione Drago I |
| Falcione Drago III | +168% | — | — | 1 | — | — | Deviljho: Zanna ×341<br>Deviljho: Scaglia ×682<br>Pietra Ultimas ×171 | 272.986 | Falcione Drago II |
| Falcione Drago IV | +204% | — | — | 2 | — | — | Alatreon: Placca ×541<br>Alatreon: Scaglia ×1.083<br>Cristallo dell'aurora ×279 | 350.319 | Falcione Drago III |
| Falcione Drago V | +246% | — | — | 2 | — | — | Lao-Shan Lung: Gemma ×795<br>Lao-Shan Lung: Roccia ×1.590<br>Cristallo dell'aurora ×402 | 432.375 | Falcione Drago IV |
| Falcione Drago VI | +293% | — | — | 2 | — | — | Shen Gaoren: Gemma ×1.098<br>Shen Gaoren: Corazza ×2.196<br>Ticket sfida V ×1 | 518.697 | Falcione Drago V |
| Falcione Drago VII | +347% | — | — | 3 | — | — | Shen Gaoren: Gemma ×1.517<br>Shen Gaoren: Corazza ×3.033<br>Ticket sfida VI ×1 | 605.019 | Falcione Drago VI |
| Falcione Drago VIII | +408% | — | — | 3 | — | — | Shen Gaoren: Gemma ×2.076<br>Shen Gaoren: Corazza ×4.149<br>Ticket sfida VI ×1 | 691.341 | Falcione Drago VII |

</div>

<div class="blocco" data-blocco="ramo" data-v="finale" markdown>

<p class="blocco-titolo">Ramo Finale</p>

*Il ramo dei Fatalis: affinità 10%, critico +0,1, ignora il 10% della difesa, 1 slot gemma (2 dal VI).*

| Arma | Attacco | Affinità | Critico | Slot arma | Status | Perf. | Materiali | Zenny | Deriva da |
|---|---|---|---|---|---|---|---|---|---|
| Falcione Antico I | +115% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×402<br>Fatalis: Occhio ×803<br>Cristallo dell'aurora ×176 | 546.898 | — |
| Falcione Antico II | +146% | +10% | +10% | 1 | — | 10% | Fatalis: Gemma ×662<br>Fatalis: Occhio ×1.323<br>Cristallo eterno ×311 | 573.268 | Falcione Antico I |
| Falcione Antico III | +182% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.055<br>Fatalis cremisi: Corno ×2.103<br>Cristallo eterno ×511 | 599.958 | Falcione Antico II |
| Falcione Antico IV | +224% | +10% | +10% | 1 | — | 10% | Fatalis cremisi: Gemma ×1.392<br>Fatalis cremisi: Corno ×2.782<br>Cristallo eterno ×692 | 626.959 | Falcione Antico III |
| Falcione Antico V | +272% | +10% | +10% | 1 | — | 10% | Fatalis bianco: Gemma ×1.850<br>Fatalis bianco: Mantello ×3.699<br>Cristallo eterno ×918 | 654.265 | Falcione Antico IV |
| Falcione Antico VI | +326% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×2.239<br>Fatalis bianco: Mantello ×4.469<br>Ticket sfida V ×1 | 681.869 | Falcione Antico V |
| Falcione Antico VII | +389% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×3.091<br>Fatalis bianco: Mantello ×6.173<br>Ticket sfida VI ×1 | 709.473 | Falcione Antico VI |
| Falcione Antico VIII | +461% | +10% | +10% | 2 | — | 10% | Fatalis bianco: Gemma ×4.230<br>Fatalis bianco: Mantello ×8.446<br>Ticket sfida VI ×1 | 737.077 | Falcione Antico VII |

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
| [Gemma Dio del Falcione](../oggetti/gemma-dio-del-falcione.md) | [Attacco forte](../abilita/attacco-forte.md) +3, [Lupo solitario](../abilita/lupo-solitario.md) +3, [Pazienza](../abilita/pazienza.md) +1, [Lampo](../abilita/lampo.md) +2, [Furia](../abilita/furia.md) +3, [Anormalità](../abilita/anormalita.md) +3, [Oscurità](../abilita/oscurita.md) +2, [Scherma](../abilita/scherma.md) +3, [Recupero](../abilita/recupero.md) +3, [Adrenalina](../abilita/adrenalina.md) +3, [Sincronia](../abilita/sincronia.md) +3, [Raccolta rapida](../abilita/raccolta-rapida.md) +3 | [Gemma Maestro del Falcione I](../oggetti/gemma-maestro-del-falcione-i.md) ×1<br>[Gemma Maestro del Falcione II](../oggetti/gemma-maestro-del-falcione-ii.md) ×1<br>[Gemma Maestro del Falcione III](../oggetti/gemma-maestro-del-falcione-iii.md) ×1<br>[Gemma Maestro del Falcione IV](../oggetti/gemma-maestro-del-falcione-iv.md) ×1<br>[Gemma Maestro del Falcione V](../oggetti/gemma-maestro-del-falcione-v.md) ×1 | 166.666.665 |

## Modifiche

Come è cambiato nelle versioni del bot (dalla più recente); tutte le note in [Novità](../guida/04-novita.md).

| Versione | Modifica |
|---|---|
| 0.14 (parte 2) | **Falcione insetto**: Caccia estratti, Insetto curativo, Volo |
| 0.13 (parte 2) | **Falcione insetto** 1,2 / 1,4 / 1,7 |
| 0.12.1 | **Tonfa**: x1,3 (era 1,4) · **Falcione**: x1,5 (era 1,6) |
| 0.12 | Nuovi cicli d'attacco per **Corno**, **Lancia**, **Spada Lunga**, **Falcione**, **Lama caricata**, **Lancia-fucile**, **Balestra pesante**, **Arco** e **Tonfa** |
| 0.11.4 | **Falcione**: ×1,60 (prima 1,65); estratti +5% (prima +10%), con tutti e tre +10% (prima +15%) |
| 0.10.11 | **Falcione insetto**: un estratto già attivo esce 1 volta su 11 (prima 1 su 3); l'**estratto verde** cura il **5%** |
| 0.10.4 | **Falcione insetto**: ogni colpo ottiene un estratto (prima il 33%); il colore resta casuale (1 su 3 per ognuno) |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
