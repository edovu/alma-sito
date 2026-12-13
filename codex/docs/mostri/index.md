# Mostri

Il gioco ha **100 mostri**, in ordine di grado (dal più facile al più difficile). Una volta battuti tutti si passa al **ciclo** successivo: gli stessi mostri tornano più forti, danno più esperienza e lasciano materiali più rari. I cicli sono **20**. Dal **ciclo 3** in poi i mostri hanno in più il **10% di vita** e il **5% di difesa** (l'attacco no): le tabelle lo comprendono già. La [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione) del Villaggio fanno salire o scendere la caccia di un ciclo.

## Rarità dei materiali per ciclo

Ogni mostro ha tre materiali: uno comune, uno non comune e uno raro. Quando il mostro muore, per chi l'ha colpito **ogni materiale si tira a parte**, con la probabilità della tabella.

- **Oltre il 100%** il materiale esce più volte: ogni 100% è un'uscita sicura e il resto è la probabilità di un'uscita in più (120% = 1 sicura + 20% di una seconda). Il massimo è **300%**, cioè 3 uscite.
- **Quantità di ogni uscita:** 1-3 pezzi (+1 ogni 100 livelli, di più con [Fortuna](../abilita/fortuna.md)), e ogni pezzo vale quanto il ciclo.
- [Benedizione](../abilita/benedizione.md): se un materiale non esce, il tiro si ritenta una volta.
- Il sacco abbandonato e la [parte recisa](../guida/03-stati-e-danni.md#parti-del-mostro) danno invece un solo materiale, scelto come prima della 0.10.5.

| Ciclo | Comune | Non comune | Raro |
|---|---|---|---|
| 1 | 100% | — | — |
| 2 | 120% (1 sicuro + 20%) | 15% | — |
| 3 | 140% (1 sicuro + 40%) | 35% | — |
| 4 | 160% (1 sicuro + 60%) | 55% | — |
| 5 | 180% (1 sicuro + 80%) | 80% | 5% |
| 6 | 200% (2 sicuri) | 100% | 15% |
| 7 | 220% (2 sicuri + 20%) | 120% (1 sicuro + 20%) | 20% |
| 8 | 240% (2 sicuri + 40%) | 140% (1 sicuro + 40%) | 30% |
| 9 | 260% (2 sicuri + 60%) | 160% (1 sicuro + 60%) | 35% |
| 10 | 280% (2 sicuri + 80%) | 180% (1 sicuro + 80%) | 45% |
| 11 | 300% (3 sicuri) | 200% (2 sicuri) | 50% |
| 12 | 300% (3 sicuri) | 220% (2 sicuri + 20%) | 60% |
| 13 | 300% (3 sicuri) | 240% (2 sicuri + 40%) | 65% |
| 14 | 300% (3 sicuri) | 260% (2 sicuri + 60%) | 75% |
| 15 | 300% (3 sicuri) | 280% (2 sicuri + 80%) | 80% |
| 16 | 300% (3 sicuri) | 300% (3 sicuri) | 90% |
| 17 | 300% (3 sicuri) | 300% (3 sicuri) | 95% |
| 18 | 300% (3 sicuri) | 300% (3 sicuri) | 100% |
| 19 | 300% (3 sicuri) | 300% (3 sicuri) | 120% (1 sicuro + 20%) |
| 20 | 300% (3 sicuri) | 300% (3 sicuri) | 140% (1 sicuro + 40%) |

## Ticket sfida

Ogni mostro della caccia sconfitto può dare un ticket sfida a chi l'ha colpito (1% ogni 4 gradi del mostro: 1% dai mostri 1-4, 2% dai mostri 5-8… fino al 25% dal mostro 97). Quale ticket esce dipende dal ciclo:

| Cicli | Ticket possibili |
|---|---|
| 1–2 | Ticket sfida I (100%) |
| 3–5 | Ticket sfida I (67%), Ticket sfida II (33%) |
| 6–9 | Ticket sfida I (57%), Ticket sfida II (29%), Ticket sfida III (14%) |
| 10–14 | Ticket sfida I (53%), Ticket sfida II (27%), Ticket sfida III (13%), Ticket sfida IV (6,7%) |
| 15 e oltre | Ticket sfida I (52%), Ticket sfida II (26%), Ticket sfida III (13%), Ticket sfida IV (6,5%), Ticket sfida V (3,2%) |

## Elenco dei mostri

| Grado | Mostro | Livello consigliato (ciclo 1) | Materiali |
|---|---|---|---|
| 1 | [Giaprey](001-giaprey.md) | 1 | Scaglia, Pelle, Artiglio affilato |
| 2 | [Bullfango](002-bullfango.md) | 2 | Pelle, Zanna, Criniera |
| 3 | [Conga](003-conga.md) | 3 | Pelliccia, Artiglio, Sacca di gas |
| 4 | [Genprey](004-genprey.md) | 4 | Scaglia, Zanna, Sacca paralitica |
| 5 | [Blango](005-blango.md) | 4 | Pelliccia, Zanna, Artiglio gelido |
| 6 | [Velociprey](006-velociprey.md) | 5 | Scaglia, Pelle, Artiglio |
| 7 | [Vespoid](007-vespoid.md) | 6 | Ala, Fluido, Pungiglione |
| 8 | [Hermitaur](008-hermitaur.md) | 7 | Corazza, Artiglio, Chela |
| 9 | [Giadrome](009-giadrome.md) | 8 | Pelle, Scaglia, Gemma |
| 10 | [Remobra](010-remobra.md) | 9 | Pelle, Zanna, Sacca velenosa |
| 11 | [Ioprey](011-ioprey.md) | 10 | Scaglia, Pelle, Sacca velenosa |
| 12 | [Hornetaur](012-hornetaur.md) | 10 | Carapace, Ala, Aculeo |
| 13 | [Ceanataur](013-ceanataur.md) | 11 | Corazza, Zampa, Artiglio |
| 14 | [Cephalos](014-cephalos.md) | 12 | Scaglia, Pinna, Orecchio |
| 15 | [Gendrome](015-gendrome.md) | 13 | Pelle, Scaglia, Gemma |
| 16 | [Grande Insetto Tuono](016-grande-insetto-tuono.md) | 14 | Ala, Fluido, Nucleo tonante |
| 17 | [Velocidrome](017-velocidrome.md) | 15 | Pelle, Scaglia, Gemma |
| 18 | [Bulldrome](018-bulldrome.md) | 15 | Zanna, Pelle, Gemma |
| 19 | [Re Shakalaka](019-re-shakalaka.md) | 16 | Piuma, Maschera, Gemma |
| 20 | [Iodrome](020-iodrome.md) | 17 | Pelle, Scaglia, Gemma |
| 21 | [Cephadrome](021-cephadrome.md) | 18 | Scaglia, Pinna, Gemma |
| 22 | [Yian Kut-Ku](022-yian-kut-ku.md) | 19 | Scaglia, Becco, Gemma |
| 23 | [Barroth](023-barroth.md) | 20 | Guscio, Pelle, Gemma |
| 24 | [Regina Vespoid](024-regina-vespoid.md) | 20 | Carapace, Aculeo, Gemma |
| 25 | [Gypceros](025-gypceros.md) | 21 | Pelle, Cresta, Gemma |
| 26 | [Congalala](026-congalala.md) | 22 | Artiglio, Pelliccia, Gemma |
| 27 | [Seltas](027-seltas.md) | 23 | Carapace, Mandibola, Gemma |
| 28 | [Daimyo Hermitaur](028-daimyo-hermitaur.md) | 24 | Guscio, Chela, Gemma |
| 29 | [Khezu](029-khezu.md) | 25 | Fluido, Pelle, Gemma |
| 30 | [Hypnocatrice](030-hypnocatrice.md) | 25 | Becco, Piuma, Gemma |
| 31 | [Shogun Ceanataur](031-shogun-ceanataur.md) | 26 | Guscio, Lama, Gemma |
| 32 | [Tetsucabra](032-tetsucabra.md) | 27 | Pelle, Zanna, Gemma |
| 33 | [Kushala Daora](033-kushala-daora.md) | 28 | Scaglia, Membrana, Gemma |
| 34 | [Qurupeco](034-qurupeco.md) | 29 | Piuma, Sacca, Gemma |
| 35 | [Blangonga](035-blangonga.md) | 30 | Artiglio, Pelliccia, Gemma |
| 36 | [Ludroth Reale](036-ludroth-reale.md) | 30 | Scaglia, Criniera, Gemma |
| 37 | [Nerscylla](037-nerscylla.md) | 31 | Carapace, Seta, Gemma |
| 38 | [Yian Garuga](038-yian-garuga.md) | 32 | Scaglia, Orecchio, Gemma |
| 39 | [Rathian](039-rathian.md) | 33 | Scaglia, Punta, Gemma |
| 40 | [Plesioth](040-plesioth.md) | 34 | Scaglia, Pinna, Gemma |
| 41 | [Monoblos](041-monoblos.md) | 34 | Guscio, Corno, Gemma |
| 42 | [Gobul](042-gobul.md) | 35 | Pelle, Esca, Gemma |
| 43 | [Tigrex](043-tigrex.md) | 36 | Scaglia, Zanna, Gemma |
| 44 | [Yian Kut-Ku blu](044-yian-kut-ku-blu.md) | 37 | Scaglia, Becco, Gemma |
| 45 | [Basarios](045-basarios.md) | 38 | Guscio, Carapace, Gemma |
| 46 | [Seltas Regina](046-seltas-regina.md) | 38 | Carapace, Mandibola, Gemma |
| 47 | [Malfestio](047-malfestio.md) | 39 | Becco, Piuma, Gemma |
| 48 | [Lavasioth](048-lavasioth.md) | 40 | Scaglia, Corazza, Gemma |
| 49 | [Rathalos](049-rathalos.md) | 41 | Scaglia, Corazza, Gemma |
| 50 | [Kirin](050-kirin.md) | 42 | Criniera, Pelliccia, Gemma |
| 51 | [Gypceros porpora](051-gypceros-porpora.md) | 42 | Pelle, Cresta, Gemma |
| 52 | [Daimyo Hermitaur prugna](052-daimyo-hermitaur-prugna.md) | 43 | Guscio, Corazza, Gemma |
| 53 | [Nargacuga](053-nargacuga.md) | 44 | Zanna, Pelle, Gemma |
| 54 | [Agnaktor](054-agnaktor.md) | 45 | Scaglia, Corazza, Gemma |
| 55 | [Teostra](055-teostra.md) | 46 | Scaglia, Criniera, Gemma |
| 56 | [Gammoth](056-gammoth.md) | 46 | Pelliccia, Zanna, Gemma |
| 57 | [Astalos](057-astalos.md) | 47 | Scaglia, Membrana, Gemma |
| 58 | [Mizutsune](058-mizutsune.md) | 48 | Pinna, Scaglia, Gemma |
| 59 | [Glavenus](059-glavenus.md) | 49 | Scaglia, Coda, Gemma |
| 60 | [Barioth](060-barioth.md) | 49 | Pelliccia, Zanna, Gemma |
| 61 | [Diablos](061-diablos.md) | 50 | Guscio, Coda, Gemma |
| 62 | [Lagiacrus](062-lagiacrus.md) | 51 | Scaglia, Artiglio, Gemma |
| 63 | [Zinogre](063-zinogre.md) | 52 | Artiglio, Pelo, Gemma |
| 64 | [Gravios](064-gravios.md) | 53 | Guscio, Carapace, Gemma |
| 65 | [Chameleos](065-chameleos.md) | 53 | Pelle, Coda, Gemma |
| 66 | [Khezu rosso](066-khezu-rosso.md) | 54 | Fluido, Pelle, Gemma |
| 67 | [Najarala](067-najarala.md) | 55 | Pelle, Scaglia, Gemma |
| 68 | [Rathian rosa](068-rathian-rosa.md) | 56 | Scaglia, Punta, Gemma |
| 69 | [Rathalos azzurro](069-rathalos-azzurro.md) | 56 | Scaglia, Corazza, Gemma |
| 70 | [Shogun Ceanataur terra](070-shogun-ceanataur-terra.md) | 57 | Guscio, Corazza, Gemma |
| 71 | [Congalala smeraldo](071-congalala-smeraldo.md) | 58 | Pelliccia, Artiglio, Gemma |
| 72 | [Plesioth verde](072-plesioth-verde.md) | 59 | Scaglia, Squama, Gemma |
| 73 | [Blangonga rame](073-blangonga-rame.md) | 60 | Pelliccia, Pelle, Gemma |
| 74 | [Gore Magala](074-gore-magala.md) | 60 | Scaglia, Corno, Gemma |
| 75 | [Seregios](075-seregios.md) | 61 | Piuma, Scaglia, Gemma |
| 76 | [Diablos nera](076-diablos-nera.md) | 62 | Guscio, Corno, Gemma |
| 77 | [Rajang](077-rajang.md) | 63 | Artiglio, Pelliccia, Gemma |
| 78 | [Valstrax](078-valstrax.md) | 63 | Membrana, Scaglia, Gemma |
| 79 | [Monoblos bianco](079-monoblos-bianco.md) | 64 | Guscio, Corno, Gemma |
| 80 | [Uragaan](080-uragaan.md) | 65 | Scaglia, Mento, Gemma |
| 81 | [Gravios nero](081-gravios-nero.md) | 66 | Guscio, Midollo, Gemma |
| 82 | [Brachydios](082-brachydios.md) | 66 | Scaglia, Melma, Gemma |
| 83 | [Yama Tsukami](083-yama-tsukami.md) | 67 | Tentacolo, Radice, Gemma |
| 84 | [Rathian dorata](084-rathian-dorata.md) | 68 | Scaglia, Ala, Gemma |
| 85 | [Deviljho](085-deviljho.md) | 69 | Scaglia, Zanna, Gemma |
| 86 | [Amatsu](086-amatsu.md) | 69 | Scaglia, Pleura, Gemma |
| 87 | [Rathalos argentato](087-rathalos-argentato.md) | 70 | Scaglia, Corazza, Gemma |
| 88 | [Kushala Daora ruggine](088-kushala-daora-ruggine.md) | 71 | Scaglia, Piastra, Gemma |
| 89 | [Akantor](089-akantor.md) | 72 | Scaglia, Mascella, Gemma |
| 90 | [Lunastra](090-lunastra.md) | 72 | Scaglia, Criniera, Gemma |
| 91 | [Ukanlos](091-ukanlos.md) | 73 | Scaglia, Zanna, Gemma |
| 92 | [Shagaru Magala](092-shagaru-magala.md) | 74 | Scaglia, Mantello, Gemma |
| 93 | [Rajang furioso](093-rajang-furioso.md) | 75 | Pelliccia, Pelle, Gemma |
| 94 | [Alatreon](094-alatreon.md) | 75 | Scaglia, Placca, Gemma |
| 95 | [Lao-Shan Lung](095-lao-shan-lung.md) | 76 | Guscio, Roccia, Gemma |
| 96 | [Nakarkos](096-nakarkos.md) | 77 | Osso, Nucleo, Gemma |
| 97 | [Shen Gaoren](097-shen-gaoren.md) | 78 | Guscio, Corazza, Gemma |
| 98 | [Fatalis](098-fatalis.md) | 78 | Scaglia, Occhio, Gemma |
| 99 | [Fatalis cremisi](099-fatalis-cremisi.md) | 79 | Scaglia, Corno, Gemma |
| 100 | [Fatalis bianco](100-fatalis-bianco.md) | 80 | Scaglia, Mantello, Gemma |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
