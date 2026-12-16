# Mostri

Il gioco ha **100 mostri**, in ordine di grado (dal più facile al più difficile). Una volta battuti tutti si passa al **ciclo** successivo: gli stessi mostri tornano più forti, danno più esperienza e lasciano materiali più rari. I cicli sono **10** (1000 mostri in tutto): dopo il ciclo 10 si ripete il 10. Dal **mostro 101** (cioè dal ciclo 2) i mostri hanno vita **×1,21**, difesa **×1,155**. Dalla 0.11.1 la difesa di tutti i mostri della caccia è **−5%** (già compresa nei valori delle schede). L'attacco invece cresce poco a poco lungo tutti i 1000 mostri, da +0% al mostro 1 fino a +15% al mostro 1000; l'esperienza scende poco a poco, da −0% fino a −70% al mostro 1000, ma non cala mai da un mostro al successivo (dal mostro 819 resta ferma). Le tabelle comprendono già tutto. Ogni mostro ha un **livello consigliato** (nella sua pagina, per ogni ciclo), che conta anche per l'[esperienza](../profilo/index.md#esperienza-e-livelli). La [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione) del Villaggio fanno salire o scendere la caccia di un ciclo.

## Rarità dei materiali per ciclo

Ogni mostro ha tre materiali: uno comune, uno non comune e uno raro. Quando il mostro muore, per chi l'ha colpito **ogni materiale si tira a parte**, con la probabilità della tabella.

- **Oltre il 100%** il materiale esce sicuro e il resto è la probabilità di avere **2 pezzi in più** (120% = sicuro + 20% di 2 pezzi in più). Il massimo è **200%**.
- **Quantità di ogni uscita** (dalla 0.11.1): un numero a caso **da 1 al massimo**. Il massimo è 3 pezzi, +1 ogni 100 livelli, a volte 1-3 in più per fortuna e +2 se il materiale supera il 100% e il tiro riesce, il tutto **moltiplicato per il ciclo**. L'abilità [Fortuna](../abilita/fortuna.md) aggiunge poi +1/+2 di ogni oggetto.
- [Benedizione](../abilita/benedizione.md): se un materiale non esce, il tiro si ritenta una volta.
- Il sacco abbandonato e la [parte recisa](../guida/03-stati-e-danni.md#parti-del-mostro) danno invece un solo materiale: nei primi cicli quasi sempre il comune, nei cicli alti più spesso il non comune e il raro.

| Ciclo | Comune | Non comune | Raro |
|---|---|---|---|
| 1 | 100% | — | — |
| 2 | 120% (sicuro + 20% di 2 pezzi in più) | 30% | — |
| 3 | 140% (sicuro + 40% di 2 pezzi in più) | 60% | — |
| 4 | 160% (sicuro + 60% di 2 pezzi in più) | 100% | — |
| 5 | 180% (sicuro + 80% di 2 pezzi in più) | 120% (sicuro + 20% di 2 pezzi in più) | 5% |
| 6 | 200% (sicuro + 2 pezzi in più) | 140% (sicuro + 40% di 2 pezzi in più) | 30% |
| 7 | 200% (sicuro + 2 pezzi in più) | 160% (sicuro + 60% di 2 pezzi in più) | 35% |
| 8 | 200% (sicuro + 2 pezzi in più) | 180% (sicuro + 80% di 2 pezzi in più) | 60% |
| 9 | 200% (sicuro + 2 pezzi in più) | 200% (sicuro + 2 pezzi in più) | 65% |
| 10 | 200% (sicuro + 2 pezzi in più) | 200% (sicuro + 2 pezzi in più) | 100% |

## Ticket sfida

Ogni mostro della caccia sconfitto può dare un ticket sfida a chi l'ha colpito (1% ogni 4 gradi del mostro: 1% dai mostri 1-4, 2% dai mostri 5-8… fino al 25% dal mostro 97). Quale ticket esce dipende dal ciclo:

| Cicli | Ticket possibili |
|---|---|
| 1 | Ticket sfida I (100%) |
| 2–3 | Ticket sfida I (67%), Ticket sfida II (33%) |
| 4–5 | Ticket sfida I (57%), Ticket sfida II (29%), Ticket sfida III (14%) |
| 6–7 | Ticket sfida I (53%), Ticket sfida II (27%), Ticket sfida III (13%), Ticket sfida IV (6,7%) |
| 8 e oltre | Ticket sfida I (52%), Ticket sfida II (26%), Ticket sfida III (13%), Ticket sfida IV (6,5%), Ticket sfida V (3,2%) |

## Elenco dei mostri

| Grado | Mostro | Livello consigliato (ciclo 1) | Materiali |
|---|---|---|---|
| 1 | [Giaprey](001-giaprey.md) | 1 | Scaglia, Pelle, Artiglio affilato |
| 2 | [Bullfango](002-bullfango.md) | 3 | Pelle, Zanna, Criniera |
| 3 | [Conga](003-conga.md) | 4 | Pelliccia, Artiglio, Sacca di gas |
| 4 | [Genprey](004-genprey.md) | 6 | Scaglia, Zanna, Sacca paralitica |
| 5 | [Blango](005-blango.md) | 8 | Pelliccia, Zanna, Artiglio gelido |
| 6 | [Velociprey](006-velociprey.md) | 10 | Scaglia, Pelle, Artiglio |
| 7 | [Vespoid](007-vespoid.md) | 11 | Ala, Fluido, Pungiglione |
| 8 | [Hermitaur](008-hermitaur.md) | 13 | Corazza, Artiglio, Chela |
| 9 | [Giadrome](009-giadrome.md) | 15 | Pelle, Scaglia, Gemma |
| 10 | [Remobra](010-remobra.md) | 16 | Pelle, Zanna, Sacca velenosa |
| 11 | [Ioprey](011-ioprey.md) | 18 | Scaglia, Pelle, Sacca velenosa |
| 12 | [Hornetaur](012-hornetaur.md) | 20 | Carapace, Ala, Aculeo |
| 13 | [Ceanataur](013-ceanataur.md) | 21 | Corazza, Zampa, Artiglio |
| 14 | [Cephalos](014-cephalos.md) | 23 | Scaglia, Pinna, Orecchio |
| 15 | [Gendrome](015-gendrome.md) | 25 | Pelle, Scaglia, Gemma |
| 16 | [Grande Insetto Tuono](016-grande-insetto-tuono.md) | 26 | Ala, Fluido, Nucleo tonante |
| 17 | [Velocidrome](017-velocidrome.md) | 28 | Pelle, Scaglia, Gemma |
| 18 | [Bulldrome](018-bulldrome.md) | 30 | Zanna, Pelle, Gemma |
| 19 | [Re Shakalaka](019-re-shakalaka.md) | 31 | Piuma, Maschera, Gemma |
| 20 | [Iodrome](020-iodrome.md) | 33 | Pelle, Scaglia, Gemma |
| 21 | [Cephadrome](021-cephadrome.md) | 34 | Scaglia, Pinna, Gemma |
| 22 | [Yian Kut-Ku](022-yian-kut-ku.md) | 36 | Scaglia, Becco, Gemma |
| 23 | [Barroth](023-barroth.md) | 38 | Guscio, Pelle, Gemma |
| 24 | [Regina Vespoid](024-regina-vespoid.md) | 39 | Carapace, Aculeo, Gemma |
| 25 | [Gypceros](025-gypceros.md) | 41 | Pelle, Cresta, Gemma |
| 26 | [Congalala](026-congalala.md) | 42 | Artiglio, Pelliccia, Gemma |
| 27 | [Seltas](027-seltas.md) | 44 | Carapace, Mandibola, Gemma |
| 28 | [Daimyo Hermitaur](028-daimyo-hermitaur.md) | 46 | Guscio, Chela, Gemma |
| 29 | [Khezu](029-khezu.md) | 47 | Fluido, Pelle, Gemma |
| 30 | [Hypnocatrice](030-hypnocatrice.md) | 49 | Becco, Piuma, Gemma |
| 31 | [Shogun Ceanataur](031-shogun-ceanataur.md) | 50 | Guscio, Lama, Gemma |
| 32 | [Tetsucabra](032-tetsucabra.md) | 52 | Pelle, Zanna, Gemma |
| 33 | [Kushala Daora](033-kushala-daora.md) | 53 | Scaglia, Membrana, Gemma |
| 34 | [Qurupeco](034-qurupeco.md) | 55 | Piuma, Sacca, Gemma |
| 35 | [Blangonga](035-blangonga.md) | 56 | Artiglio, Pelliccia, Gemma |
| 36 | [Ludroth Reale](036-ludroth-reale.md) | 58 | Scaglia, Criniera, Gemma |
| 37 | [Nerscylla](037-nerscylla.md) | 60 | Carapace, Seta, Gemma |
| 38 | [Yian Garuga](038-yian-garuga.md) | 61 | Scaglia, Orecchio, Gemma |
| 39 | [Rathian](039-rathian.md) | 63 | Scaglia, Punta, Gemma |
| 40 | [Plesioth](040-plesioth.md) | 64 | Scaglia, Pinna, Gemma |
| 41 | [Monoblos](041-monoblos.md) | 66 | Guscio, Corno, Gemma |
| 42 | [Gobul](042-gobul.md) | 67 | Pelle, Esca, Gemma |
| 43 | [Tigrex](043-tigrex.md) | 69 | Scaglia, Zanna, Gemma |
| 44 | [Yian Kut-Ku blu](044-yian-kut-ku-blu.md) | 70 | Scaglia, Becco, Gemma |
| 45 | [Basarios](045-basarios.md) | 72 | Guscio, Carapace, Gemma |
| 46 | [Seltas Regina](046-seltas-regina.md) | 73 | Carapace, Mandibola, Gemma |
| 47 | [Malfestio](047-malfestio.md) | 75 | Becco, Piuma, Gemma |
| 48 | [Lavasioth](048-lavasioth.md) | 76 | Scaglia, Corazza, Gemma |
| 49 | [Rathalos](049-rathalos.md) | 78 | Scaglia, Corazza, Gemma |
| 50 | [Kirin](050-kirin.md) | 79 | Criniera, Pelliccia, Gemma |
| 51 | [Gypceros porpora](051-gypceros-porpora.md) | 80 | Pelle, Cresta, Gemma |
| 52 | [Daimyo Hermitaur prugna](052-daimyo-hermitaur-prugna.md) | 82 | Guscio, Corazza, Gemma |
| 53 | [Nargacuga](053-nargacuga.md) | 83 | Zanna, Pelle, Gemma |
| 54 | [Agnaktor](054-agnaktor.md) | 85 | Scaglia, Corazza, Gemma |
| 55 | [Teostra](055-teostra.md) | 86 | Scaglia, Criniera, Gemma |
| 56 | [Gammoth](056-gammoth.md) | 88 | Pelliccia, Zanna, Gemma |
| 57 | [Astalos](057-astalos.md) | 89 | Scaglia, Membrana, Gemma |
| 58 | [Mizutsune](058-mizutsune.md) | 91 | Pinna, Scaglia, Gemma |
| 59 | [Glavenus](059-glavenus.md) | 92 | Scaglia, Coda, Gemma |
| 60 | [Barioth](060-barioth.md) | 93 | Pelliccia, Zanna, Gemma |
| 61 | [Diablos](061-diablos.md) | 95 | Guscio, Coda, Gemma |
| 62 | [Lagiacrus](062-lagiacrus.md) | 96 | Scaglia, Artiglio, Gemma |
| 63 | [Zinogre](063-zinogre.md) | 98 | Artiglio, Pelo, Gemma |
| 64 | [Gravios](064-gravios.md) | 99 | Guscio, Carapace, Gemma |
| 65 | [Chameleos](065-chameleos.md) | 100 | Pelle, Coda, Gemma |
| 66 | [Khezu rosso](066-khezu-rosso.md) | 102 | Fluido, Pelle, Gemma |
| 67 | [Najarala](067-najarala.md) | 103 | Pelle, Scaglia, Gemma |
| 68 | [Rathian rosa](068-rathian-rosa.md) | 105 | Scaglia, Punta, Gemma |
| 69 | [Rathalos azzurro](069-rathalos-azzurro.md) | 106 | Scaglia, Corazza, Gemma |
| 70 | [Shogun Ceanataur terra](070-shogun-ceanataur-terra.md) | 107 | Guscio, Corazza, Gemma |
| 71 | [Congalala smeraldo](071-congalala-smeraldo.md) | 109 | Pelliccia, Artiglio, Gemma |
| 72 | [Plesioth verde](072-plesioth-verde.md) | 110 | Scaglia, Squama, Gemma |
| 73 | [Blangonga rame](073-blangonga-rame.md) | 111 | Pelliccia, Pelle, Gemma |
| 74 | [Gore Magala](074-gore-magala.md) | 113 | Scaglia, Corno, Gemma |
| 75 | [Seregios](075-seregios.md) | 114 | Piuma, Scaglia, Gemma |
| 76 | [Diablos nera](076-diablos-nera.md) | 115 | Guscio, Corno, Gemma |
| 77 | [Rajang](077-rajang.md) | 117 | Artiglio, Pelliccia, Gemma |
| 78 | [Valstrax](078-valstrax.md) | 118 | Membrana, Scaglia, Gemma |
| 79 | [Monoblos bianco](079-monoblos-bianco.md) | 119 | Guscio, Corno, Gemma |
| 80 | [Uragaan](080-uragaan.md) | 121 | Scaglia, Mento, Gemma |
| 81 | [Gravios nero](081-gravios-nero.md) | 122 | Guscio, Midollo, Gemma |
| 82 | [Brachydios](082-brachydios.md) | 123 | Scaglia, Melma, Gemma |
| 83 | [Yama Tsukami](083-yama-tsukami.md) | 125 | Tentacolo, Radice, Gemma |
| 84 | [Rathian dorata](084-rathian-dorata.md) | 126 | Scaglia, Ala, Gemma |
| 85 | [Deviljho](085-deviljho.md) | 127 | Scaglia, Zanna, Gemma |
| 86 | [Amatsu](086-amatsu.md) | 129 | Scaglia, Pleura, Gemma |
| 87 | [Rathalos argentato](087-rathalos-argentato.md) | 130 | Scaglia, Corazza, Gemma |
| 88 | [Kushala Daora ruggine](088-kushala-daora-ruggine.md) | 131 | Scaglia, Piastra, Gemma |
| 89 | [Akantor](089-akantor.md) | 133 | Scaglia, Mascella, Gemma |
| 90 | [Lunastra](090-lunastra.md) | 134 | Scaglia, Criniera, Gemma |
| 91 | [Ukanlos](091-ukanlos.md) | 135 | Scaglia, Zanna, Gemma |
| 92 | [Shagaru Magala](092-shagaru-magala.md) | 136 | Scaglia, Mantello, Gemma |
| 93 | [Rajang furioso](093-rajang-furioso.md) | 138 | Pelliccia, Pelle, Gemma |
| 94 | [Alatreon](094-alatreon.md) | 139 | Scaglia, Placca, Gemma |
| 95 | [Lao-Shan Lung](095-lao-shan-lung.md) | 140 | Guscio, Roccia, Gemma |
| 96 | [Nakarkos](096-nakarkos.md) | 141 | Osso, Nucleo, Gemma |
| 97 | [Shen Gaoren](097-shen-gaoren.md) | 143 | Guscio, Corazza, Gemma |
| 98 | [Fatalis](098-fatalis.md) | 144 | Scaglia, Occhio, Gemma |
| 99 | [Fatalis cremisi](099-fatalis-cremisi.md) | 145 | Scaglia, Corno, Gemma |
| 100 | [Fatalis bianco](100-fatalis-bianco.md) | 146 | Scaglia, Mantello, Gemma |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
