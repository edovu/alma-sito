# Stati e danni

Come si calcola un colpo, cosa fanno gli stati del mostro e come funziona il contrattacco.
I valori sono quelli del bot alla versione 0.10.3.

## Come si calcola un colpo

Ogni attacco passa da questi passaggi, in quest'ordine:

1. **Attacco del cacciatore**: l'attacco del livello (vedi il [profilo](../profilo/index.md)), aumentato dalle abilità d'attacco:
   [Attacco su](../abilita/attacco-su.md) oppure [Attacco forte](../abilita/attacco-forte.md), [Pazienza](../abilita/pazienza.md),
   [Lupo solitario](../abilita/lupo-solitario.md), [Opportunista](../abilita/opportunista.md), [Peso piuma](../abilita/peso-piuma.md),
   [Essenza del Rathalos](../abilita/essenza-del-rathalos.md).
2. **× l'arma**: il moltiplicatore d'attacco dell'[arma](../armi/index.md).
3. **× la combo dell'arma**: ogni classe ha la sua sequenza di colpi (vedi la pagina di ogni arma), più [Giocoliere](../abilita/giocoliere.md).
4. **Difesa del mostro**: viene ridotta dagli stati (fatica, olio resistenza, ryuki), dalla Lancia e da [Attacco perforante](../abilita/attacco-perforante.md); la Balestra pesante la ignora del tutto. Se la difesa è ridotta, valgono anche [Indebolito](../abilita/indebolito.md) e [Punto debole](../abilita/punto-debole.md).
5. **[Incessante](../abilita/incessante.md)**: bonus che cresce con i colpi.
6. **Critico**: la probabilità è l'affinità (arma + abilità + bonus). Se esce, il danno si moltiplica per il **moltiplicatore del critico**: ×1,2 di base, più quello dell'arma e di [Bonus critico](../abilita/bonus-critico.md). Con affinità negativa il "critico" vale ×0,8, cioè indebolisce il colpo.
7. **− difesa del mostro** (il colpo fa sempre almeno 1 danno).
8. **[Scherma](../abilita/scherma.md)**: +% sul danno rimasto.
9. **Bonus della squadra e stati**: il bonus d'attacco del Corno da caccia, il KO e il sonno (vedi sotto).
10. **Veleno e sanguinamento**: si aggiungono al danno del colpo.
11. **Abilità sugli stati**: [Ricerca dello status](../abilita/ricerca-dello-status.md) (×1,15 se il mostro aveva già uno stato) e [Medicina](../abilita/medicina.md) (se il colpo applica uno stato).
12. **Bonus finali**: [Adrenalina](../abilita/adrenalina.md), le essenze di squadra (Gore Magala, Fatalis, Mizutsune), l'[Essenza del Teostra](../abilita/essenza-del-teostra.md), [Tutto per tutto](../abilita/tutto-per-tutto.md) e [Colpo doppio](../abilita/colpo-doppio.md) (danno ×2).

Per provare tutto senza rischi c'è il **Manichino** (`/dummy`), che usa lo stesso calcolo.

## Gli stati del mostro

Gli stati si applicano con le combo delle armi, con le armi che hanno lo **Status** (nella tabella delle armi), e con alcuni critici.
Uno stato già attivo non si riapplica (il sanguinamento invece si accumula).

| Stato | Effetto | Quanto dura |
|---|---|---|
| **Veleno** | a ogni attacco di chiunque, danno extra pari all'1,1% della vita massima del mostro × 3 / stamina massima di chi attacca | fino alla fine del mostro |
| **Sanguinamento** | come il veleno, ma 0,11% della vita massima per ogni stack (massimo 10 stack) | fino alla fine del mostro |
| **Paralisi** | affinità +30 e moltiplicatore del critico +0,2 | 2 attacchi (3 con [Status up](../abilita/status-up.md)) |
| **Sonno** | il prossimo colpo fa danno ×2 (×2,3 con lo Spadone), poi il mostro si sveglia | 1 attacco |
| **KO** | il prossimo colpo fa ×1,10 (×1,15 con la Spada lunga); il KO del Martello (colpi 1-2) allunga di 1 minuto il tempo prima della fuga | 1 attacco |
| **Fatica** (fiala fatica) | difesa del mostro −7% | fino alla fine del mostro |
| **Olio resistenza** | difesa del mostro −10% | 3 attacchi (4 con Status up) |
| **Ryuki** | difesa del mostro −10% | fino alla fine del mostro |

- Il danno di veleno e sanguinamento è diviso per la stamina di chi attacca: così chi ha più attacchi non ne fa di più in totale.
- [Status up](../abilita/status-up.md) moltiplica veleno, sanguinamento, sonno e KO.
- **Armi con Status**: il primo colpo di ogni cacciatore avvelena sempre il mostro; poi la percentuale di Status di quell'arma è la probabilità, a ogni attacco, di paralizzare o addormentare.

## Il contrattacco

Dopo ogni tuo attacco il mostro contrattacca (se non è morto):

- danno = **attacco del mostro − la tua difesa** (minimo 0);
- l'[Essenza del Kushala Daora](../abilita/essenza-del-kushala-daora.md) abbassa l'attacco del mostro per tutta la squadra;
- [Guardia](../abilita/guardia.md) e l'[Essenza del Fatalis](../abilita/essenza-del-fatalis.md) riducono il danno;
- la Lancia lo riduce del 7%, l'Arco ha il 30% di schivarlo, il bonus difesa del Corno, l'estratto giallo del Falcione e lo scudo della Lama caricata alzano la difesa;
- [Evasione](../abilita/evasione.md): probabilità di non subire danni;
- [Tenacia](../abilita/tenacia.md): una volta per mostro, un colpo letale ti lascia a 1 di vita;
- [Recupero](../abilita/recupero.md): dopo ogni attacco recuperi una parte della vita.

A 0 vita sei fuori fino al prossimo mostro, ma tieni le ricompense per i danni già fatti.
