# Gioco dei partiti (titolo provvisorio): regolamento

Bozza 0.22, scritta dopo la diciannovesima partita tra agenti. Le modifiche sono elencate nel [changelog](CHANGELOG.md). I numeri sono ipotesi di partenza. Gli elenchi delle carte sono in [carte.md](carte.md). Una partita completa, utile per i casi dubbi, è nell'[Appendice A](appendice-partita.md).

**Giocatori:** 4-6. **Struttura:** campagna iniziale + 3 legislature. **Durata:** da misurare; per una prova breve, giocare 2 legislature.

## 1. Scopo

Ogni giocatore guida un partito. Cavalca gli umori del Paese, nasconde i propri segreti, scopre quelli altrui e prova a governare. Vince chi ha più **punti vittoria (PV)** dopo le elezioni della terza legislatura.

**I tre punteggi**

| Punteggio | A cosa serve | Quando si azzera |
|---|---|---|
| **Consenso** | Popolarità del partito. Se una regola o una carta dice solo "perdi 2", si intende consenso. Non scende sotto 0: le perdite in più non hanno effetto | Torna a 10 dopo ogni elezione |
| **Voti** | Decidono una singola elezione. Sono il consenso più i punti di strategia (sezione 10) | Dopo ogni elezione |
| **Punti vittoria (PV)** | Decidono chi vince la partita | **Mai** |

**Come si ottengono i PV**

| Fonte | PV |
|---|---|
| Prime elezioni, dopo la campagna iniziale: 1°, 2°, 3° posto per Voti | 3, 2, 1 |
| Elezioni intermedie: 1°, 2°, 3° posto per Voti | 6, 4, 2 |
| Ultime elezioni: 1°, 2°, 3° posto per Voti | 9, 6, 3 |
| Ogni turno concluso da premier | 1 |
| Ogni turno concluso da alleato | 1 |
| Ogni turno concluso da premier che ha vinto le elezioni da solo | 2 (invece di 1) |
| Il governo cade: a ogni partito all'opposizione | 1 |
| Fine della partita: ogni tuo accordo estero ancora coperto | 1 se la Dipendenza da quella potenza è 4 o 5, 2 se è 6 |

## 2. Materiale

- Tabellone con i tracciati della sezione 3 e il registro dei temi (4 righe, una per turno).
- 12 carte Strategia, 48 Riforma, 57 Evento, 56 Scandalo, 24 Contatto.
- Un dado a sei facce.
- Per ogni giocatore: 4 carte Reazione e 6 carte Manovra (2 *Sostegno*, 2 *Neutrale*, 2 *Sabotaggio*). Le Manovre hanno tutte lo stesso dorso.
- 24 segnalini Corruzione: valore 0 (x6), 1 (x8), 2 (x6), 3 (x4).
- Per ogni giocatore: 8 segnalini Esteri **personali** (2 Cina, 2 Russia, 2 USA, 2 Israele), con dorso uguale. Si tengono nascosti, come le carte in mano.
- Un segnalino **TV di Stato**, all'inizio di nessuno (sezione 9).
- Monete: 45 da 1 e 18 da 5.
- Lo **schema del turno** (`schema-turno.pdf`): due pagine da tenere al centro del tavolo, una per il turno e una per le elezioni. Una moneta segna a che passo si è delle Conseguenze, così non se ne salta nessuno.
- Indicatori: 11 per i tracciati del Paese, 6 per gli umori dei gruppi, 2 per ogni giocatore (Consenso e PV).

## 3. Il Paese

**Temi**, da 0 a 6, partono da 2: Paura, Rabbia, Fiducia, Ignoranza.

**Condizioni**, da 0 a 6, partono da 3: Economia, Immigrazione irregolare.

**Dipendenza**, da 0 a 6, parte da 1: Cina, Russia, USA, Israele. A **4 o più** la potenza condiziona il Paese in ogni fase Conseguenze:

| Potenza | Effetto a ogni turno |
|---|---|
| Cina | Economia +1, solo se è sotto 4 |
| Russia | Immigrazione +1, solo se è sotto 4 |
| USA | Ignoranza +1, solo se è sotto 3 |
| Israele | Paura +1, solo se è sotto 3 |

**Gruppi sociali**, disposti in cerchio in quest'ordine: Operai, Periferie, Giovani, Imprenditori, Pensionati, Provincia (poi di nuovo Operai). Ogni gruppo è *Sereno*, *Preoccupato* o *Arrabbiato*. Operai e Periferie partono Preoccupati, gli altri Sereni. Economia e Immigrazione ne cambiano l'umore a ogni turno (sezione 7, fase 4).

**Sorteggi**, quando una carta dice "a caso":
- **Gruppo:** tirare il dado. 1 Operai, 2 Periferie, 3 Giovani, 4 Imprenditori, 5 Pensionati, 6 Provincia.
- **Potenza:** 1 Cina, 2 Russia, 3 USA, 4 Israele. Ritirare con 5 o 6.
- **Partito:** contare in senso orario dal primo giocatore, che vale 1. Ritirare i numeri in eccesso.

"Migliora" e "peggiora" spostano l'umore di un livello. Nessun tracciato supera i propri limiti.

**Proteste.** La protesta è il gradino dopo *Arrabbiato*. Quando un gruppo **già Arrabbiato peggiora**, per qualunque motivo e in qualunque fase, protesta **subito**:
1. il gruppo torna Preoccupato;
2. Rabbia +1 e Stabilità -1 (se c'è un governo);
3. il gruppo successivo nel cerchio peggiora. Se era già Arrabbiato, protesta anche lui.

Un gruppo Arrabbiato che nessuno spinge resta Arrabbiato e non fa danni. "Diventa Arrabbiato" non ha effetto su un gruppo che lo è già.

> **Esempio.** Operai Preoccupati, Periferie Arrabbiate, Stabilità 4. Dario usa Infiltrazione sugli Operai: diventano Arrabbiati. Nello stesso turno Bruno fa lo stesso: gli Operai protestano, tornano Preoccupati, Rabbia +1, Stabilità 3. Il contagio colpisce le Periferie, già Arrabbiate: protestano anche loro, Rabbia +1, Stabilità 2, e i Giovani diventano Preoccupati.

## 4. Il partito

**Informazioni pubbliche:** consenso (0-30, parte da 10), monete (partono da 3), PV, numero e tipo dei segnalini coperti davanti a sé, numero di carte in mano.

**Informazioni segrete:** carta Strategia, faccia dei segnalini coperti, segnalini Esteri non ancora usati, carte Scandalo, Contatto e Manovra in mano. Ognuno può sempre guardare i propri segreti.

| Strategia | Guadagna dal tema |
|---|---|
| Nazionalista | Paura |
| Populista | Ignoranza |
| Antagonista | Rabbia |
| Riformista | Fiducia |

A ogni turno la strategia matura **punti pari al livello del tema**, chiunque lo abbia alzato. Non si annotano: si calcolano dal registro quando la carta viene mostrata.

## 5. Preparazione

1. Mescolare separatamente i mazzi e i segnalini Corruzione.
2. Ogni giocatore riceve 3 monete, 2 carte Scandalo, le sue 4 Reazioni e le sue 6 Manovre. Reazioni e Manovre sono mazzetti personali: si tengono in mano e non si pescano mai.
3. Ognuno pesca 2 Strategie, ne tiene una e mette l'altra, coperta, in fondo al mazzo. **Se le due carte sono uguali**, prima di scegliere può mostrarle a tutti, rimescolarle nel mazzo e pescarne altre due. Può rifarlo finché sono uguali.
4. Scegliere a caso il primo giocatore.

## 6. Svolgimento

1. **Campagna iniziale:** 2 turni, tutti all'opposizione. Si salta la fase Governo e il primo giocatore cambia a ogni turno in senso orario.
2. **Elezioni.**
3. **Tre legislature**, ognuna di massimo 4 turni e seguita da elezioni.
4. Dopo le elezioni della terza legislatura la partita finisce, anche se si vota in anticipo perché il governo è caduto.

Durante una legislatura il premier è il primo giocatore.

**Termini:** il *premier* guida il governo, l'*alleato* è l'eventuale secondo partito della coalizione. *Governo* indica entrambi: "ogni partito al governo: -2 consensi" li toglie a ciascuno.

## 7. Il turno

Quattro fasi: Evento, Piazza, Governo, Conseguenze. Gli **scandali** si giocano in qualsiasi momento tra l'inizio della Piazza e la fine del Governo (sezione 8).

### Fase 1: Evento

Pescare un Evento. Se è *Annunciato*, metterlo da parte scoperto (si risolve nelle Conseguenze del turno **successivo**; se era l'ultimo turno della partita, non si risolve) e pescarne un altro.

1. Applicare gli effetti sul Paese.
2. Stabilire **ora** chi è il bersaglio del Danno, ad esempio chi ha più consenso. Le Reazioni non lo cambiano.
3. Ognuno sceglie una Reazione coperta. Si rivelano insieme e si risolvono in quest'ordine. Se più giocatori hanno la stessa, si segue l'ordine di turno:

| Reazione | Effetto |
|---|---|
| **Insabbiare** | Ignori qualunque Danno di questo evento che colpirebbe te, al governo o all'opposizione. Se sei al governo, annulli anche il Danno alla Stabilità. Pesca un segnalino Corruzione. |
| **Aiutare** | Paga 3 monete: +2 consensi, oppure +1 a testa se aiutate in tre o più. Se almeno uno aiuta, un gruppo colpito dall'evento migliora, una volta sola. |
| **Cavalcare** | Da solo: +3 consensi. In due: +1 a testa. In tre o più: niente. |
| **Incolpare** | Scegli un avversario e risolvi la Colpa. |

Con *Aiutare*, se l'evento ha colpito più gruppi migliora **il più scontento**; in parità, il primo nominato dall'evento o uscito con il dado. I gruppi contagiati da una protesta non contano come colpiti.

4. Applicare il **Danno** al bersaglio, se non ha insabbiato. In parità colpisce tutti i pari merito. Se chiede di rivelare un segnalino e non ce ne sono, quella parte si ignora.

**Colpa.** L'accusatore sceglie a caso un segnalino coperto del bersaglio, del tipo indicato (Corruzione, oppure Esteri se la carta nomina una potenza), e lo rivela.
- **Riesce con Corruzione di valore 1 o più:** il bersaglio perde **1 + il valore** in consensi e scarta il segnalino.
- **Riesce con la potenza nominata:** il bersaglio perde **3** consensi e scarta il segnalino.
- **Fallisce** in ogni altro caso, anche se il bersaglio non ha segnalini di quel tipo: l'accusatore perde 2 consensi e il bersaglio ne guadagna 1. Il segnalino torna coperto e si mescola con gli altri dello stesso tipo.
- Più giocatori possono incolpare lo stesso bersaglio: si risolve un'accusa alla volta.
- Con "Colpa: nessuna", solo negli eventi positivi, Incolpare non ha effetto.

Nella campagna iniziale il Danno al governo colpisce chi ha più consenso (in parità, tutti i pari merito). Gli effetti sulla Stabilità si ignorano.

### Fase 2: Piazza

In ordine di turno, ognuno svolge **un'azione alla volta** per 2 giri. Il premier ne svolge poi una terza.

**Nello stesso turno nessuno può ripetere un'azione**, nemmeno con un bersaglio diverso: le 2 azioni (3 per il premier) sono sempre diverse tra loro. Ogni riga della tabella è un'azione. Scandali e Contatti giocati dalla mano non sono azioni.

| Azione | Costo | Effetto |
|---|---|---|
| **Comizio** | - | Alza o abbassa un tema di 1. Se il tema è già al limite, non succede nulla. |
| **Campagna** | - | +1 consenso. |
| **Raccolta fondi** | - | +1 moneta. |
| **Fondi neri** | - | +4 monete. Pesca un segnalino Corruzione. |
| **Accordo estero** | - | +3 monete. Scegli in segreto uno dei **tuoi** segnalini Esteri, di qualunque potenza, e mettilo **coperto** davanti a te. Tutti sanno quanti accordi hai, nessuno sa con chi. **Massimo 3 coperti davanti a te, e al massimo 2 con la stessa potenza, perché hai solo 2 segnalini per ciascuna. Non si può fare nella terza legislatura.** |
| **Fare lobby** | 2 | Alza o abbassa di 1 la Dipendenza da una potenza. |
| **Indagine** | 1 | Guarda in segreto un segnalino coperto di un avversario, oppure le riforme scartate dal governo nell'ultimo turno. |
| **Dossier** | 1 | Pesca una carta Scandalo. |
| **Coltivare un contatto** | 3 + Fiducia - Ignoranza, minimo 1 | Pesca 2 carte Contatto, tienine una e metti l'altra coperta in fondo al mazzo. Massimo 3 in mano. |
| **Assistenza** | 3 | Un gruppo **Preoccupato o Arrabbiato** migliora, +1 consenso. Se sono tutti Sereni non si può fare. |
| **Infiltrazione** | 1 | Un gruppo peggiora. Se era già Arrabbiato, scoppia una **protesta** (sezione 3). |

### Fase 3: Governo

1. **Tenuta della coalizione.** L'alleato può lasciare il governo (sezione 9).
2. **Proposta.** Il premier pesca 3 Riforme (4 se la Stabilità è 7 o più) e le mostra in segreto all'alleato. Ne propone una e mette da parte le altre coperte. Per *Golden power* dichiara subito la potenza. Entrambi possono dire la verità o mentire su ciò che hanno visto.
3. **Veto.** Una volta per legislatura l'alleato può bloccare la proposta. Il premier ne propone un'altra tra quelle pescate. Se non può proporne nessuna, si salta il voto e la Stabilità cala di 1.
4. **Questione di fiducia.** Una volta per legislatura il premier può porla sulla riforma appena proposta, prima della trattativa. Da non confondere con il tema Fiducia. Segnatelo sul registro.
   - **Il voto del premier vale doppio.**
   - **Se la riforma passa**, è attuata subito, con gli stessi effetti del punto 6: **non si giocano Manovre**.
   - **Se non passa, anche solo in parità, il governo cade** (sezione 9). Si perdono solo i 3 consensi della caduta: la parità e la riforma respinta (punto 5) non ne tolgono altri.
5. **Voto palese.** Dopo la trattativa tutti votano insieme. Ognuno vota come vuole: anche il premier può votare contro la propria riforma. Chi ha un *Parlamentare in vendita* può giocarlo dopo che i voti sono stati rivelati: si chiede una volta a testa, in ordine di turno.
   - **Più sì che no:** la riforma passa.
   - **Parità:** è **rinviata**. Si scarta. Premier, alleato **e chiunque abbia votato no** perdono 1 consenso a testa: il Paese se la prende anche con chi blocca. Nessuno ne perde più di 1. La Stabilità non cala.
   - **Più no che sì:** è respinta. Si scarta, premier e alleato perdono 1 consenso a testa e la Stabilità cala di 1.
6. **Attuazione.** Se è approvata senza questione di fiducia, ognuno gioca coperta una Manovra dalla mano. Si mescolano e si rivelano.
   - **Più Sabotaggi che Sostegni:** la riforma fallisce. Stabilità -1, premier e alleato perdono 1 consenso a testa e si applica l'eventuale effetto "Se sabotata".
   - **Altrimenti, anche in parità:** la riforma è attuata. Stabilità +1, premier e alleato guadagnano 1 consenso a testa, qualunque sia stato il loro voto, e si applica l'effetto. **Se un solo partito d'opposizione ha votato sì, guadagna 1 consenso anche lui.** Se hanno votato sì in due o più, nessuno di loro guadagna nulla.

> **Voto e attuazione sono due momenti diversi.** Il premier propone *Controlli alle frontiere*. Bruno vota sì **davanti a tutti**, e la riforma passa. Poi gioca *Sabotaggio* **coperto**: il tavolo vede che qualcuno ha sabotato, non chi. Il *Parlamentare in vendita* raddoppia il voto palese, non la Manovra. Il premier che lo usa sulla questione di fiducia vale 3 voti.

> **Esempio di questione di fiducia.** Anna è premier con Carla. Bruno e Dario sono contrari: 2 a 2, la riforma sarebbe rinviata e tutti e quattro perderebbero 1 consenso. Anna pone la fiducia: 3 a 2, passa ed è attuata subito. Ma se Bruno gioca un *Parlamentare in vendita* si va 3 a 3, e il governo cade.

Le Manovre non si pescano: se ne usa una per ogni riforma approvata, tranne quelle con la questione di fiducia. Quelle usate restano fuori e si riprendono tutte all'inizio della legislatura successiva. Quelle in mano restano segrete. Gli scarti del governo restano a disposizione delle indagini fino alla Proposta successiva.

**Ultima finestra.** Prima di passare alle Conseguenze si chiede a tutti, in ordine di turno, se vogliono ancora giocare uno Scandalo o un Contatto. Dopo ogni giocata può rispondere anche chi aveva già passato. La finestra si chiude quando **tutti passano di seguito**.

### Fase 4: Conseguenze

1. Risolvere l'eventuale Evento Annunciato del turno precedente.
2. **Potenze.** Per ogni Dipendenza a 4 o più: Cina, Economia +1; Russia, Immigrazione +1; USA, Ignoranza +1; Israele, Paura +1. Economia e Immigrazione salgono così **solo se sono sotto 4**, i temi **solo se sono sotto 3**.
3. **Condizioni.** Si guardano i valori dopo il punto 2. Immigrazione 4 o più: Paura +1 e Ignoranza +1. Economia 2 o meno: Rabbia +1. Economia 5 o più: Fiducia +1. Anche qui, ogni aumento avviene **solo se quel tema è sotto 3**. Esempio: con USA a 4, Immigrazione a 4 e Ignoranza a 2, gli USA la portano a 3 e l'Immigrazione non la alza più. Oltre 3 un tema sale solo con Comizi, eventi, riforme e proteste.
4. **Umori.** Si guardano gli stessi valori di Economia e Immigrazione, nell'ordine della tabella:

   | Condizione | Effetto | Perché |
   |---|---|---|
   | Immigrazione 4 o più | Operai, Periferie e Provincia: se Sereni, diventano Preoccupati | Concorrenza sui salari, servizi sotto pressione, paura |
   | Immigrazione 2 o meno | Imprenditori: se Sereni, diventano Preoccupati | Manca manodopera a basso costo |
   | Economia 2 o meno | Giovani, Imprenditori e Pensionati: se Sereni, diventano Preoccupati | Niente lavoro, pochi affari, pensioni a rischio |
   | Economia 5 o più | Giovani, Imprenditori e Pensionati **migliorano** di un livello | Il benessere calma |

   Le condizioni non rendono mai Arrabbiato un gruppo e non fanno scoppiare proteste: a quello pensano i giocatori, gli eventi e le riforme. Con Immigrazione 2 o meno ed Economia 5 o più, gli Imprenditori Sereni diventano Preoccupati e tornano subito Sereni.
5. **Registro:** segnare il livello dei quattro temi. Poi l'attenzione cala: ogni tema a **6 scende di 2**, ogni tema a **4 o 5 scende di 1**.
6. Stabilità -1. Se il governo è ancora in carica, assegnare i PV del turno a premier e alleato. Se è caduto in questo turno, assegnare invece **1 PV a ogni partito all'opposizione** (sezione 9).
7. Rendite: 2 monete a testa, 3 al premier. Massimo 4 carte Scandalo in mano.
8. Verificare se si va alle elezioni.

## 8. Scandali, Contatti e segnalini

### Quando si gioca uno scandalo

In qualsiasi momento durante Piazza e Governo, appena risolta l'azione o il passaggio in corso. Se più giocatori vogliono intervenire insieme, si segue l'ordine di turno.

- Ognuno può giocare **una** carta Scandalo per turno. Contano le Accuse e le carte *Azione*, non le *Risposte*.
- Ogni partito può subire **una** accusa per turno. Un'accusa archiviata non conta. Una infondata sì: chi l'ha subita è al sicuro fino al turno dopo (eccezione tra premier e alleato, qui sotto).

### Come si risolve un'accusa

1. L'accusatore gioca la carta contro un avversario.
2. **Prima di mostrare le prove**, l'accusato può giocare un *Magistrato amico*: l'accusa è archiviata, nessuno perde nulla e non si mostra niente. La carta Scandalo si scarta.
3. Dopo un Magistrato, chiunque tranne l'accusato può giocare un *Cronista d'inchiesta*: l'accusa prosegue e non può più essere archiviata.
4. Se non è archiviata, l'accusato **mostra a tutti la prova**.
   - **Fondata:** perde i consensi indicati sulla carta. Se è al governo, l'altro partito della coalizione perde 1 consenso e la Stabilità cala di 2 (accusato il premier) o di 1 (accusato l'alleato).
   - **Infondata:** guadagna 2 consensi e l'accusatore ne perde 1. Se l'accusato è al governo, Stabilità +1.
   - **Infondata, tra premier e alleato:** l'accusato non guadagna consensi, l'accusatore perde 1 consenso e la **Stabilità cala di 1**: il litigio è pubblico. L'accusa non conta nel limite: gli altri possono ancora accusare lo stesso partito in questo turno.

Con Ignoranza 5 o più, un'accusa fondata toglie 1 consenso in meno. Con Ignoranza 1 o meno, ne toglie 1 in più. A chi è protetto dalla **TV di Stato** ne toglie poi 2 in meno, ma sempre almeno 1 (sezione 9).

### Accuse sulla strategia

La prova è la carta Strategia. Dopo averla mostrata, in ogni caso l'accusato:

1. Incassa in pubblico, come **Voti**, i punti maturati con quella carta nei turni **già registrati**.
2. Pesca una Strategia coperta, ne tiene una delle due e mette l'altra, coperta, in fondo al mazzo.
3. Mette un segno sul registro: la carta scelta matura punti **dal turno in corso**.

> **Esempio.** Al turno 3 Bruno mostra *Nazionalista*. La Paura registrata era 2 e 3: incassa 5 Voti. La carta che tiene, uguale o diversa, renderà dal turno 3 in poi. Vale anche nell'ultimo turno: la nuova carta matura quel solo turno.

### Accuse sui segnalini

**Corruzione:** la prova sono **tutti** i segnalini Corruzione, e si **sommano i valori**.

**Esteri:** l'accusato mescola i suoi segnalini Esteri coperti e **l'accusatore ne pesca a caso e ne scopre uno**, due per *Doppio gioco*. Conta solo ciò che si è scoperto. Gli altri restano coperti e l'accusato non deve dire nulla.

- **Corruzione fondata:** l'accusato perde il numero sulla carta oppure **il totale dei suoi segnalini, se è più alto**. Poi li scarta.
- **Esteri, fondata:** l'accusato perde il numero sulla carta e scarta **solo** i segnalini Esteri scoperti.
- **Infondata:** tutti i segnalini mostrati tornano coperti. Gli Esteri si rimescolano.

Il bersaglio deve avere **almeno un segnalino coperto** dei tipi indicati dalla carta, due Esteri per *Doppio gioco*: altrimenti non si può giocare. *Incolpare*, che è una Reazione, si può invece usare contro chiunque.

> **Esempio.** Dario ha segnalini 3, 2, 2 e 0: totale 7. L'*Inchiesta sulle tangenti* chiede 3 o più ed è fondata. Dario perde 7 consensi, non 3, e scarta tutti e quattro.

### Azioni e Risposte

L'effetto è scritto sulla carta. Con *Cambio di agenda*, se gli Eventi Annunciati in attesa sono più di uno, **chi gioca la carta sceglie** quale scartare.

### Contatti

Persone nei posti giusti. Si ottengono con l'azione *Coltivare un contatto* e restano in mano anche dopo le elezioni. L'effetto è scritto sulla carta.

- Dopo l'uso la carta si scarta. Chi la usa **pesca subito un segnalino Corruzione**, salvo che per il *Cronista d'inchiesta*.
- Il segnalino conta da subito: se un Cronista riapre l'accusa, vale anche quello appena pescato.
- Ogni giocatore può usare un solo *Parlamentare in vendita* per votazione.

### Segnalini Esteri

Un accordo resta **coperto finché qualcuno non lo scopre**: con un'accusa, con *Incolpare* o con un evento. Se nessuno interviene, la fai franca: gli accordi coperti restano davanti a te anche dopo le elezioni e **a fine partita danno PV** (sezione 11).

Chi viene scoperto perde i consensi indicati e **scarta** i segnalini. "Scartare" un segnalino Estero significa riprenderlo tra i propri, per poterlo usare di nuovo. Se era coperto, non si mostra. Nella terza legislatura non si firmano nuovi accordi, quindi un accordo scoperto lì è perso.

Con 3 accordi coperti non puoi firmarne altri finché non ne scarti uno.

## 9. Governo, Stabilità e coalizioni

Un governo è formato da un partito solo o da una coalizione di **massimo 2 partiti**. Il consenso resta sempre individuale.

La Stabilità va da 0 a 10 e parte da **6**. Parte da **5** se la stessa coppia ha vinto anche le elezioni precedenti, pure a ruoli invertiti.

**Se l'alleato lascia:** perde 2 consensi e la Stabilità cala di 3. Il premier prosegue da solo, con 1 PV per turno, e non può prendere un altro alleato fino alle elezioni. Se così la Stabilità arriva a 0, il governo cade subito e in quel turno non si propone nessuna riforma.

**A 0 il governo cade**, anche se succede per una protesta a metà turno, a fine turno o nell'ultimo turno della legislatura. Cade anche se perde la questione di fiducia: la Stabilità va subito a 0. Ogni partito ancora al governo perde subito 3 consensi. Il turno si conclude normalmente: si svolgono le azioni di Piazza rimaste, ma si salta la fase Governo se non è ancora iniziata. Il premier perde la terza azione se non l'ha già svolta e la moneta in più, e non si assegnano PV di governo. Ogni partito all'opposizione riceve **1 PV**, tranne l'alleato che ha lasciato il governo in quello stesso turno. Poi si va alle elezioni. Dopo la caduta la Stabilità non può risalire.

Accordi, minacce e scambi di monete sono sempre liberi. **Le promesse non sono vincolanti**, tranne le coalizioni dichiarate alle elezioni. Le carte e i segnalini segreti non si possono mostrare né scambiare, salvo quando una regola lo richiede; se ne può parlare, anche mentendo.

### La TV di Stato

Il segnalino è scoperto: tutti sanno chi controlla la TV. **Si sposta solo con la *Riforma della TV di Stato***: se è attuata, lo prende il premier in carica, anche togliendolo a un altro partito. Ce ne sono 3 copie nel mazzo.

- Resta a chi ce l'ha **anche dopo le elezioni**, la caduta del governo o il passaggio all'opposizione. Se il premier ce l'ha già, la riforma ha solo gli altri effetti.
- Quando un'accusa contro chi la controlla è **fondata**, i consensi persi sono **2 in meno, ma sempre almeno 1**. La *Conferenza stampa* si applica dopo.
- **Finché chi la controlla è al governo, protegge allo stesso modo anche il suo compagno di coalizione**, premier o alleato che sia. La protezione del compagno finisce se la coalizione si rompe, se il governo cade o alle elezioni.
- Non protegge altro: chi non è l'accusato perde comunque il suo consenso per lo scandalo del partner, la Stabilità cala come sempre, i segnalini scoperti si scartano. Non vale contro *Incolpare* e gli eventi.

> **Esempio.** Bruno è premier e controlla la TV. Un'accusa sulla strategia fondata gli costa 1 consenso invece di 3, ma la Stabilità cala di 2. Finché governano insieme, anche Dario, suo alleato, perderebbe 1 consenso invece di 3. Alle elezioni Bruno perde il governo e tiene la TV, che ora protegge solo lui. Per portargliela via, Carla, nuovo premier, deve pescare la riforma e farla approvare.

## 10. Elezioni

Si tengono dopo il quarto turno della legislatura, dopo il secondo della campagna iniziale o quando il governo cade.

1. **Coalizioni.** Prima di scoprire le carte si tratta per massimo 3 minuti. Poi si dichiara in **due giri**. In ogni giro chi è ancora libero sceglie in segreto un partito libero, o nessuno; si rivela insieme. Due partiti che si sono scelti a vicenda formano una coalizione vincolante. Le scelte non ricambiate decadono. Chi resta libero dopo il secondo giro corre da solo. Alle ultime elezioni non si formano coalizioni: contano solo i Voti individuali.
2. **Spoglio.** Tutti mostrano la Strategia. I segnalini Corruzione ed Esteri restano coperti.
3. **Voti.** Ognuno somma:
   - consenso;
   - Voti già incassati durante la legislatura;
   - punti maturati dalla Strategia attuale, letti sul registro.
4. **Punti vittoria.** Chi ha più Voti riceve **6 PV**, il secondo **4**, il terzo **2**. Alle prime elezioni, dopo la campagna iniziale, se ne assegnano **3, 2 e 1**; alle ultime **9, 6 e 3**. Contano i Voti **individuali**, non quelli della coalizione.
5. **Governo.** Vince la coalizione, o il partito solo, con la somma più alta. Il partito con più Voti dà il premier, l'altro è l'alleato.

In ogni parità prevale chi ha più consenso, poi chi ha più monete (contate dopo le rendite del turno e gli eventuali scambi), poi il sorteggio. Alle elezioni della terza legislatura non ci sono trattative per le coalizioni: le monete si possono cedere fino alla chiusura dell'ultima finestra (sezione 7). Per le coalizioni si sommano i valori dei due partiti.

> **Esempio.** Voti: Bruno 26, Anna 21, Carla 19, Dario 17. Anna e Carla sono in coalizione e arrivano a 40: governano, con Anna premier. Bruno è solo e va all'opposizione, ma ha più Voti di tutti: riceve i PV del primo posto (punto 4). Alleandosi con Dario sarebbe arrivato a 43.

Se la partita continua:
- il consenso di tutti torna a 10 e i Voti a 0. **I PV restano**;
- si svuota il registro;
- tutti riprendono in mano le 6 Manovre;
- si rimescolano le Strategie e ognuno ne sceglie una su 2, con la stessa regola per le carte uguali (sezione 5);
- le coalizioni si sciolgono e il nuovo governo fissa la Stabilità iniziale (sezione 9).

**Restano** PV, monete, segnalini Corruzione ed Esteri, carte Scandalo e Contatto, il controllo della TV di Stato, temi, condizioni, Dipendenza e umori: il nuovo governo eredita il Paese com'è.

## 11. Fine della partita

Dopo le elezioni della terza legislatura si assegnano i loro PV. Poi tutti mostrano i segnalini Esteri ancora coperti: **ognuno vale PV solo se la Dipendenza** da quella potenza è **4 o più**, la stessa soglia a cui la potenza condiziona il Paese.

| Dipendenza finale | 0-3 | 4-5 | 6 |
|---|---|---|---|
| PV per ogni segnalino | 0 | 1 | 2 |

> **Esempio.** Dario arriva in fondo con due accordi mai scoperti, entrambi con la Cina, che è a 5: riceve 1 + 1 = 2 PV. Se Carla lo avesse accusato con *La pista di Pechino*, avrebbe pescato di sicuro un segnalino Cina: Dario avrebbe perso 3 consensi e 1 dei 2 PV.

Vince chi ne ha di più in tutta la partita. In parità prevale chi ha il valore totale di Corruzione più basso, poi chi è arrivato più in alto nelle ultime elezioni.

Quando un mazzo o una riserva finisce, si rimescolano gli scarti.

## 12. Da osservare nelle prove

- **Durata:** quanto dura un turno? Quanti turni regge un governo? Se cade sempre entro il secondo, partire da Stabilità 8.
- **Coalizioni:** quante volte si vince da soli? Le stesse coppie si ripetono? L'alleato ha abbastanza motivi per restare?
- **Voto e questione di fiducia:** quante riforme sono rinviate? Ora che la parità costa anche a chi vota no, e che il sì premia solo chi rompe il fronte da solo, l'opposizione tratta, si divide, o vota ancora sempre allo stesso modo? Il premier riesce a comprare voti? La fiducia è una scelta rischiosa o un automatismo? Le Manovre si usano ancora?
- **Accuse tra alleati:** ora costano Stabilità anche se infondate. Conviene ancora accusare il partner per fargli cambiare Strategia, o per far cadere il governo?
- **Casualità:** gli eventi creano occasioni o decidono la partita? Se pesano troppo, togliere prima quelli che colpiscono un partito a caso.
- **Governare conviene?** Se nessuno vuole governare, dare più PV. Se chi vince le prime elezioni vince sempre la partita, darne meno.
- **Sabotaggi:** l'opposizione vota ancora sì per poi sabotare? I governi cadono ancora, o sono diventati troppo stabili? Se le riforme falliscono quasi sempre, passare a 1 Sabotaggio a testa.
- **Strategie:** annotare quanti punti rende ciascuna. Ora che le spinte automatiche sui temi si fermano a 3, rendono allo stesso modo? *Riformista* e *Antagonista* si contendono l'Economia: è uno scontro interessante o uno svantaggio?
- **Strategie uguali:** se due giocatori con la stessa carta dominano, dividere i punti tra loro.
- **Corruzione:** qualcuno riesce a farla franca fino alla fine? È giusto quanto rischia? Se nessuno si corrompe, abbassare il costo dei Contatti.
- **Contatti:** ce ne sono 4 per tipo. Il *Cronista d'inchiesta* annulla quasi sempre il *Magistrato amico*? Se sì, scendere a 3 copie per tipo. Qualche Contatto resta sempre in mano?
- **TV di Stato:** la riforma accende il voto e i veti? Chi ha la TV diventa irraggiungibile, o gli altri riescono a portargliela via? Ora che protegge anche il compagno di coalizione, l'alleato la lascia passare?
- **Aiutare:** il rischio di essere in tre basta a farla scegliere meno di una volta su due?
- **Monete:** se avanzano ancora, alzare i costi. Se mancano sempre, riportare la Raccolta fondi a 2. Con 1 moneta i metodi illeciti tentano di più?
- **Azioni diverse:** ora che la Campagna si fa una volta per turno, i Comizi danno più indizi sulle Strategie? O tutti fanno sempre la stessa coppia di azioni? Il premier con tre azioni è ancora troppo avanti?
- **Caduta del governo:** 1 PV all'opposizione è troppo, o troppo poco?
- **Potenze estere:** gli accordi decidono la partita, o non spostano nulla? Con massimo 3 coperti e PV più bassi si firmano ancora? Qualcuno spinge la Dipendenza a 4 o più per incassare, e gli altri la abbassano? Convengono troppo rispetto ai *Fondi neri*? Con quattro potenze le accuse *La pista di…* riescono ancora?
- **Immigrazione:** ora si muove? Qualcuno spinge la Russia per alzare Paura e Ignoranza, e qualcuno la contrasta? *Nazionalista* ne ricava troppo?
- **Umori:** ora che dipendono da Economia e Immigrazione, la piazza resta viva per tutta la partita? Il governo cura le cause o rincorre i gruppi con l'Assistenza? Le proteste diventano troppe?
- **Temi:** oscillano o si fermano sempre agli stessi livelli? Conviene spingerne uno fino a 5? Qualcuno resta bloccato in alto?
- **Premier e alleato:** ora ricevono gli stessi PV per turno. Il premier ha ancora abbastanza vantaggi?
- **Scandali in ogni momento:** rendono il turno più vivo o lo interrompono troppo?
- **Accuse:** se quasi tutte sono infondate mancano indizi; se quasi tutte sono fondate, le strategie sono troppo leggibili.
- **Prima partita:** se spiegare le regole richiede troppo, giocare la campagna iniziale senza Contatti e introdurli dalla prima legislatura.
