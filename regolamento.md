# Gioco dei partiti (titolo provvisorio): regolamento

Bozza 0.2, da provare. I numeri sono ipotesi di partenza. Gli elenchi delle carte sono in [carte.md](carte.md).

**Giocatori:** 4-6. **Struttura:** campagna iniziale + 3 legislature. **Durata:** da misurare; per una prova breve, giocare 2 legislature.

## 1. Scopo

Ogni giocatore guida un partito. Cavalca gli umori del Paese, nasconde i propri segreti, scopre quelli altrui e prova a governare. Alla fine vince chi ha più **punti vittoria (PV)**.

| Fonte | PV |
|---|---|
| Elezioni: 1°, 2°, 3° posto | 6, 4, 2 |
| Ogni turno concluso da premier | 2 |
| Ogni turno concluso da alleato | 1 |
| Ogni turno concluso da premier che ha vinto le elezioni da solo | 3 (invece di 2) |

## 2. Materiale

- Tabellone con i tracciati della sezione 3 e il registro dei temi (4 righe, una per turno).
- 12 carte Strategia, 48 Riforma, 48 Evento, 54 Scandalo.
- Un dado a sei facce.
- Per ogni giocatore: 4 carte Reazione e 6 carte Manovra (2 *Sostegno*, 2 *Neutrale*, 2 *Sabotaggio*). Le Manovre hanno tutte lo stesso dorso.
- 24 segnalini Corruzione: valore 0 (x6), 1 (x8), 2 (x6), 3 (x4).
- 12 segnalini Esteri: Cina, Russia, USA (x4 ciascuno), con dorso uguale.
- Monete, segnalini Protesta, indicatori per i tracciati.

## 3. Il Paese

**Temi**, da 0 a 6, partono da 2: Paura, Rabbia, Fiducia, Ignoranza.

**Condizioni**, da 0 a 6, partono da 3: Economia, Immigrazione irregolare.

**Dipendenza**, da 0 a 6, parte da 1: Cina, Russia, USA.

**Gruppi sociali**, disposti in cerchio in quest'ordine: Operai, Periferie, Giovani, Imprenditori, Pensionati, Provincia (poi di nuovo Operai). Ogni gruppo è *Sereno*, *Preoccupato* o *Arrabbiato*. Operai e Periferie partono Preoccupati, gli altri Sereni.

**Sorteggi**, quando una carta dice "a caso":
- **Gruppo:** tirare il dado. 1 Operai, 2 Periferie, 3 Giovani, 4 Imprenditori, 5 Pensionati, 6 Provincia.
- **Potenza:** 1-2 Cina, 3-4 Russia, 5-6 USA.
- **Partito:** contare in senso orario dal primo giocatore, che vale 1. Ritirare i numeri in eccesso.

"Migliora" e "peggiora" spostano l'umore di un livello. Nessun tracciato supera i propri limiti.

## 4. Il partito

**Informazioni pubbliche:** consenso (0-30, parte da 10), monete (partono da 3), PV, numero e tipo dei segnalini coperti.

**Informazioni segrete:** carta Strategia, faccia dei segnalini, carte Scandalo e Manovra in mano. Ognuno può sempre guardare i propri segreti.

| Strategia | Guadagna dal tema |
|---|---|
| Nazionalista | Paura |
| Populista | Ignoranza |
| Antagonista | Rabbia |
| Riformista | Fiducia |

A ogni turno la strategia matura **punti pari al livello del tema**, chiunque lo abbia alzato. Non si annotano: si calcolano dal registro quando la carta viene mostrata.

## 5. Preparazione

1. Mescolare separatamente i mazzi e i segnalini Corruzione.
2. Ogni giocatore riceve 3 monete, le sue Reazioni e 2 carte Scandalo.
3. Ognuno pesca 2 Strategie, ne tiene una e mette l'altra, coperta, in fondo al mazzo.
4. Scegliere a caso il primo giocatore.

## 6. Svolgimento

1. **Campagna iniziale:** 2 turni, tutti all'opposizione. Si salta la fase Governo e il primo giocatore cambia a ogni turno in senso orario.
2. **Elezioni.**
3. **Tre legislature**, ognuna di massimo 4 turni e seguita da elezioni.
4. Dopo le elezioni della terza legislatura la partita finisce.

Durante una legislatura il premier è il primo giocatore.

**Termini:** il *premier* guida il governo, l'*alleato* è l'eventuale secondo partito della coalizione. *Governo* indica entrambi: "Governo -2" toglie 2 consensi a ciascuno.

## 7. Il turno

### Fase 1: Evento

Pescare un Evento. Se è *Annunciato*, metterlo da parte scoperto (si risolve nella fase 5 del turno **successivo**) e pescarne un altro.

1. Applicare gli effetti sul Paese.
2. Ognuno sceglie una Reazione coperta. Si rivelano insieme e si risolvono in quest'ordine:

| Reazione | Effetto |
|---|---|
| **Insabbiare** | Ignori il Danno al tuo partito. Se sei al governo, annulli anche il Danno alla Stabilità. Pesca un segnalino Corruzione. |
| **Aiutare** | Paga 2 monete: +2 consensi. Se almeno uno aiuta, un gruppo colpito dall'evento migliora. Se aiutano in due o più, Fiducia +1. |
| **Cavalcare** | Da solo: +3 consensi. In due: +1 a testa. In tre o più: niente. |
| **Incolpare** | Scegli un avversario e risolvi la Colpa. |

3. Applicare il **Danno** indicato.

**Colpa.** L'accusatore sceglie a caso un segnalino coperto del bersaglio, del tipo indicato (Corruzione, oppure Esteri se la carta nomina una potenza), e lo rivela.
- Se è Corruzione di valore 1 o più, oppure la potenza nominata: il bersaglio perde 2 consensi.
- Altrimenti, o se il bersaglio non ha segnalini di quel tipo: l'accusatore perde 2 consensi e il bersaglio ne guadagna 1.
- Il segnalino rivelato si scarta. Se la carta dice "Colpa: nessuna", Incolpare non ha effetto.

Nella campagna iniziale il Danno al governo colpisce chi ha più consenso (in parità, tutti i pari merito). Gli effetti sulla Stabilità si ignorano.

### Fase 2: Piazza

In ordine di turno, ognuno svolge **un'azione alla volta** per 2 giri. Il premier ne svolge poi una terza.

| Azione | Costo | Effetto |
|---|---|---|
| **Comizio** | - | Alza o abbassa un tema di 1. Non puoi scegliere due volte lo stesso tema nel turno. |
| **Campagna** | - | +1 consenso. |
| **Raccolta fondi** | - | +2 monete. |
| **Fondi neri** | - | +4 monete. Pesca un segnalino Corruzione. |
| **Accordo estero** | - | +4 monete. Scegli in segreto un segnalino Estero disponibile. |
| **Indagine** | 1 | Guarda in segreto un segnalino coperto di un avversario, oppure le riforme scartate dal governo nell'ultimo turno. |
| **Dossier** | 1 | Pesca una carta Scandalo. |
| **Assistenza** | 2 | Un gruppo migliora, +1 consenso. |
| **Infiltrazione** | 1 | Un gruppo peggiora. Se era già Arrabbiato, +1 consenso. |

### Fase 3: Governo

1. **Tenuta della coalizione.** L'alleato può lasciare il governo (sezione 9).
2. **Proposta.** Il premier pesca 3 Riforme (4 se la Stabilità è 7 o più) e le mostra in segreto all'alleato. Ne propone una e mette da parte le altre coperte. Entrambi possono dire la verità o mentire su ciò che hanno visto.
3. **Veto.** Una volta per legislatura l'alleato può bloccare la proposta. Il premier ne propone un'altra tra quelle pescate.
4. **Voto palese.** Dopo la trattativa tutti votano insieme. Serve la maggioranza: **in parità la riforma è respinta**. Se è respinta, si scarta e la Stabilità cala di 1.
5. **Attuazione.** Se è approvata, ognuno gioca coperta una Manovra dalla mano. Si mescolano e si rivelano.
   - **Sabotaggi superiori ai Sostegni:** la riforma fallisce. Stabilità -1, premier e alleato perdono 1 consenso a testa e si applica l'eventuale effetto "Se sabotata".
   - **Altrimenti:** la riforma è attuata. Stabilità +1, premier e alleato guadagnano 1 consenso a testa e si applica l'effetto.

Le Manovre usate restano fuori fino alla legislatura successiva. Quelle in mano restano segrete. Gli scarti del governo restano a disposizione delle indagini fino alla Proposta successiva.

### Fase 4: Scandali

In ordine di turno, con il premier per ultimo, ognuno può giocare **una** carta Scandalo. Le Risposte non contano nel limite. Ogni partito può subire **una sola accusa per turno**. Vedi sezione 8.

### Fase 5: Conseguenze

1. Risolvere l'eventuale Evento Annunciato del turno precedente.
2. Immigrazione 4 o più: Paura +1. Economia 2 o meno: Rabbia +1. Economia 5 o più: Fiducia +1.
3. **Proteste.** Per ogni gruppo Arrabbiato che ha già un segnalino Protesta: Rabbia +1, Stabilità -1, il gruppo successivo nel cerchio peggiora, quello in protesta torna Preoccupato e perde il segnalino. Poi si mette un segnalino su ogni altro gruppo Arrabbiato. I gruppi non più Arrabbiati lo perdono.
4. Con almeno 4 gruppi Sereni, Stabilità +1.
5. **Registro:** segnare il livello dei quattro temi.
6. Stabilità -1. Se il governo è ancora in carica, assegnare i PV del turno a premier e alleato.
7. Rendite: 2 monete a testa, 3 al premier. Massimo 4 carte Scandalo in mano.
8. Verificare se si va alle elezioni.

## 8. Accuse

L'accusatore gioca la carta contro un avversario. **La prova si mostra sempre a tutti**: nessuno deve fidarsi.

- **Fondata:** l'accusato perde i consensi indicati sulla carta. Se è al governo, l'altro partito della coalizione perde 1 consenso e la Stabilità cala di 2 (accusato il premier) o di 1 (accusato l'alleato).
- **Infondata:** l'accusato guadagna 2 consensi e l'accusatore ne perde 1. Se l'accusato è al governo, Stabilità +1.

Con Ignoranza 5 o più, un'accusa fondata toglie 1 consenso in meno. Con Ignoranza 1 o meno, ne toglie 1 in più.

### Accuse sulla strategia

L'accusato mostra la carta Strategia, poi in ogni caso:

1. Incassa in pubblico, come **punti elettorali**, quelli maturati con quella carta nei turni **già registrati**.
2. Pesca una Strategia coperta, ne tiene una delle due e mette l'altra, coperta, in fondo al mazzo.
3. Mette un segno sul registro: la carta scelta matura punti **dal turno in corso**.

> **Esempio.** Al turno 3 Bruno mostra *Nazionalista*. La Paura registrata era 2 e 3: incassa 5 punti elettorali. La carta che tiene, uguale o diversa, renderà dal turno 3 in poi.

### Accuse sui segnalini

L'accusato scopre **tutti** i segnalini dei tipi indicati dalla carta (Corruzione, Esteri o entrambi). Si verifica il requisito, poi quelli mostrati si scartano in ogni caso.

## 9. Governo, Stabilità e coalizioni

Un governo è formato da un partito solo o da una coalizione di **massimo 2 partiti**. Il consenso resta sempre individuale.

La Stabilità va da 0 a 10 e parte da **6**. Parte da **5** se la stessa coppia ha vinto anche le elezioni precedenti, pure a ruoli invertiti.

**Se l'alleato lascia:** perde 2 consensi e la Stabilità cala di 3. Il premier prosegue da solo, con 2 PV per turno, e non può prendere un altro alleato fino alle elezioni.

**A 0 il governo cade.** Ogni partito ancora al governo perde subito 3 consensi. Il turno si conclude normalmente, senza fase Governo se non è ancora iniziata e senza PV di governo, poi si va alle elezioni. Dopo la caduta la Stabilità non può risalire.

Accordi, minacce e scambi di monete sono sempre liberi. **Le promesse non sono vincolanti**, tranne le coalizioni dichiarate alle elezioni. Le carte e i segnalini segreti non si possono mostrare né scambiare, salvo quando una regola lo richiede; se ne può parlare, anche mentendo.

## 10. Elezioni

Si tengono dopo il quarto turno della legislatura, dopo il secondo della campagna iniziale o quando il governo cade.

1. **Coalizioni.** Prima di scoprire le carte si tratta per massimo 3 minuti. Due partiti d'accordo dichiarano la coalizione, che da quel momento è vincolante. Si può restare soli.
2. **Spoglio.** Tutti mostrano Strategia e segnalini Esteri. I segnalini Corruzione restano coperti.
3. **Totale elettorale.** Ognuno somma:
   - consenso;
   - punti elettorali già incassati;
   - punti maturati dalla Strategia attuale, letti sul registro;
   - per ogni potenza di cui ha almeno un segnalino, punti pari alla sua Dipendenza. Ogni potenza conta **una volta sola**.
4. **PV elettorali.** Si assegnano in base ai totali **individuali**, senza contare le coalizioni.
5. **Governo.** Vince la coalizione, o il partito solo, con la somma più alta. Il partito con il totale maggiore dà il premier, l'altro è l'alleato.

In ogni parità prevale chi ha più consenso, poi chi ha più monete, poi il sorteggio. Per le coalizioni si sommano i valori dei due partiti.

> **Esempio.** Totali: Bruno 26, Anna 21, Carla 19, Dario 17. Anna e Carla sono in coalizione e arrivano a 40: governano, con Anna premier. Bruno è solo e va all'opposizione, ma prende i 6 PV del primo posto. Alleandosi con Dario sarebbe arrivato a 43.

Se la partita continua:
- il consenso di tutti torna a 10 e i punti elettorali a 0;
- si scartano i segnalini Esteri e si svuota il registro;
- tutti riprendono le 6 Manovre;
- si rimescolano le Strategie e ognuno ne sceglie una su 2;
- le coalizioni si sciolgono e il nuovo governo fissa la Stabilità iniziale (sezione 9).

**Restano** monete, segnalini Corruzione, carte Scandalo, temi, condizioni, Dipendenza e umori: il nuovo governo eredita il Paese com'è.

## 11. Fine della partita

Vince chi ha più PV. In parità prevale chi ha il valore totale di Corruzione più basso, poi chi è arrivato più in alto nelle ultime elezioni.

Quando un mazzo o una riserva finisce, si rimescolano gli scarti.

## 12. Da osservare nelle prove

- **Durata:** quanto dura un turno? Quanti turni regge un governo? Se cade sempre entro il secondo, partire da Stabilità 8.
- **Coalizioni:** quante volte si vince da soli? Le stesse coppie si ripetono? L'alleato ha abbastanza motivi per restare?
- **Voto:** in quattro, con la parità che respinge, le riforme passano abbastanza spesso?
- **Casualità:** gli eventi creano occasioni o decidono la partita? Se pesano troppo, togliere prima quelli che colpiscono un partito a caso.
- **Governare conviene?** Se nessuno vuole governare, dare più PV. Se chi vince le prime elezioni vince sempre la partita, darne meno.
- **Sabotaggi:** se le riforme falliscono quasi sempre, passare a 1 Sabotaggio a testa.
- **Strategie:** annotare quanti punti rende ciascuna. *Riformista* e *Populista* sono le più a rischio di squilibrio.
- **Strategie uguali:** se due giocatori con la stessa carta dominano, dividere i punti tra loro.
- **Accuse:** se quasi tutte sono infondate mancano indizi; se quasi tutte sono fondate, le strategie sono troppo leggibili.
- **Pulizia dei segnalini:** controllare se farsi accusare per scartarli diventa conveniente.
