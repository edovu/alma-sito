# Armi

Ci sono **15 classi d'arma**. Ogni classe ha **10 rami** di potenziamento, e ogni ramo ha **6 versioni** (da I a VI).

## Come si calcola il danno

In breve, il colpo del cacciatore vale:

**attacco del cacciatore × attacco dell'arma × moltiplicatore della classe**

- **Attacco del cacciatore:** cresce con il livello e con le abilità (Attacco su, Attacco forte...).
- **Attacco dell'arma:** il moltiplicatore scritto su ogni arma (×1 per la prima, fino a oltre ×5 per le ultime).
- **Moltiplicatore della classe:** dipende da come si usa l'arma (cariche, combo, stack...).

Dal risultato si toglie la **difesa del mostro**. Se il colpo è **critico** si moltiplica per il moltiplicatore critico (×1,2 di base, più le abilità e il valore *critico* dell'arma). La probabilità di critico è l'**affinità** dell'arma più quella delle abilità.

!!! tip "Prova i numeri"
    Nella [Forgia di Gemma](/forgia/) scegli arma, armatura e livello e vedi il danno esatto.

## Le classi

| Classe | Moltiplicatore | Come funziona |
|---|---|---|
| [Spadone](spadone.md) | ×1,5 → ×3 | cariche 1,5 / 1,7 / 2,2; supercarica 3,0 senza critico |
| [Spada e scudo](spada-e-scudo.md) | ×1,3 → ×1,8 | 1,3 / 1,6 / 1,8; +0,3 al moltiplicatore critico |
| [Duals](duals.md) | ×1,4 → ×2,8 | totale per n colpi 1,4 / 1,9 / 2,3 / 2,6 / 2,8 |
| [Martello](martello.md) | ×1,4 → ×2 | 1,4 / 1,6 / 2,0 |
| [Corno da caccia](corno-da-caccia.md) | ×1,4 | fisso |
| [Lancia](lancia.md) | ×1,5 → ×2 | 1,5 / 1,5 / 2,0 |
| [Spada lunga](spada-lunga.md) | ×1,5 → ×1,95 | ×(1 + 0,10 per stack, max 3) |
| [Falcione](falcione.md) | ×1,65 | fisso |
| [Lama caricata](lama-caricata.md) | ×1,3 → ×2,6 | scarica 2,6 |
| [Spadascia](spadascia.md) | ×1,4 → ×2,24 | +60% al 3° colpo, +25% dal 4° al 6° |
| [Lancia-fucile](lancia-fucile.md) | ×1,4 | più colpi che ignorano la difesa |
| [Balestra leggera](balestra-leggera.md) | ×1,4 | ×(1 + 0,08 per status) |
| [Balestra pesante](balestra-pesante.md) | ×1,15 → ×1,65 | +0,05 al minuto (max 10) |
| [Arco](arco.md) | ×1,15 → ×2,25 | da 1,15 (vita piena) a 2,25 (vita 0) |
| [Tonfa](tonfa.md) | ×1,45 | fisso |

## I rami

Tutte le classi hanno gli stessi rami. Si parte dal ramo Iniziale e, arrivati a una certa versione, si può passare a un ramo nuovo.

| Ramo | Nome nell'arma | Caratteristica | Si sblocca da | Mostri |
|---|---|---|---|---|
| Iniziale | Osso | base, materiali facili (mostri piccoli) | — | mostri piccoli |
| Fattoria | Ferro | materiali di fattoria, più forte dell'iniziale | Iniziale III | fattoria |
| Brutale | Brutale | mostri senza elemento: tanto attacco, critico negativo | Iniziale VI | Barroth, Tetsucabra, Monoblos, Tigrex, Nargacuga, Diablos, Diablos nera, Monoblos bianco |
| Tuono | Fulmine | un po' di tutto sul critico (affinità + molt. critico) | Iniziale VI | Grande Insetto Tuono, Khezu, Kirin, Astalos, Lagiacrus, Zinogre, Khezu rosso, Rajang, Rajang furioso |
| Status | Status | attacco più basso; avvelena sempre il mostro al primo colpo del giocatore, poi la % (10-20) vale per paralisi e sonno | Fattoria II | Iodrome, Gypceros, Hypnocatrice, Nerscylla, Malfestio, Gypceros porpora, Chameleos, Najarala |
| Acqua | Marea | molt. critico alto: premia chi ha affinità dalle abilità | Fattoria III | Daimyo Hermitaur, Shogun Ceanataur, Ludroth Reale, Plesioth, Gobul, Mizutsune, Shogun Ceanataur terra, Plesioth verde, Yama Tsukami, Amatsu |
| Fuoco | Fiamma | attacco più alto | Brutale II | Yian Kut-Ku, Rathian, Lavasioth, Rathalos, Agnaktor, Teostra, Gravios, Uragaan, Brachydios, Rathalos argentato, Akantor, Lunastra |
| Ghiaccio | Gelo | affinità alta | Fattoria VI | Blango, Kushala Daora, Blangonga, Gammoth, Barioth, Blangonga rame, Kushala Daora ruggine, Ukanlos |
| Drago | Drago | attacco e affinità più bassi, slot gemma 1-3 | Brutale IV | Gore Magala, Valstrax, Deviljho, Shagaru Magala, Alatreon, Lao-Shan Lung, Shen Gaoren |
| Finale | Fatalis | Fatalis: attacco e affinità alti, molto costosa, perde gli slot del Drago | Drago VI | Fatalis, Fatalis cremisi, Fatalis bianco |

## Le voci di un'arma

| Voce | Significato |
|---|---|
| Attacco | moltiplicatore dell'attacco del cacciatore |
| Affinità | probabilità di critico in più (può essere negativa) |
| Critico | moltiplicatore che si aggiunge al danno critico |
| Slot | quante gemme si possono incastonare |
| Status | probabilità di paralizzare o addormentare il mostro (solo ramo Status, che avvelena sempre al primo colpo) |
| Deriva da | l'arma da potenziare per ottenerla |

<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->
