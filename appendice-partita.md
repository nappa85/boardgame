# Appendice A: una partita completa

Abbinata alla bozza 0.22 del [regolamento](regolamento.md). Se i due testi si contraddicono, vale il regolamento.

**Come è nata.** È una partita a 4 simulata da `simula_partita.py`, che mescola le carte di `carte.md` e applica le regole. Le decisioni sono prese da automi semplici, senza vere trattative: serve a chiarire **come si applicano le regole**, non come si gioca bene. È stata scelta tra 1000 perché tocca molti casi diversi. Si rigenera con `python3 simula_partita.py 829`.

**Come leggerla**
- *(Tra parentesi in corsivo)* c'è ciò che al tavolo sarebbe **segreto**: Strategie, valori dei segnalini, carte in mano, Manovre.
- "Paura 3→4" indica il valore prima e dopo. "Resta 6" significa che il tracciato era già al limite.
- I riquadri **Regola** spiegano un caso la prima volta che si presenta.
- La tabella a fine turno riporta la situazione di ogni partito.

- Bruno ha pescato due Strategie uguali: le mostra (Populista), le rimescola e ne pesca altre due.
### Preparazione

- Ognuno ha 10 consensi, 3 monete, 2 Scandali, 4 Reazioni e 6 Manovre.
- Strategie scelte in segreto: *Anna Antagonista, Bruno Antagonista, Carla Antagonista, Dario Riformista*.
- Primo giocatore sorteggiato: Bruno.

## Campagna iniziale

### Turno 1

**Evento**

- **Prodotti ritirati dal mercato** (E51). Effetto: Cina -1, Paura +1. Danno: Ogni partito al governo: -1 consenso. Colpa: Cina.
  - Cina 1→0; Paura 2→3.
  - Reazioni: Anna *Insabbiare*, Bruno *Cavalcare*, Carla *Cavalcare*, Dario *Cavalcare*.
  - Insabbiare: Anna pesca Corruzione *(2)*.
  - Cavalcare, in troppi: nessun effetto.
  - Danno: Bruno 10→9; Carla 10→9; Dario 10→9; Anna evita il danno.

> **Regola.** Nella campagna iniziale non c'è un governo: il Danno al governo colpisce chi ha più consenso prima delle Reazioni, e in parità tutti i pari merito.


**Piazza**

- Bruno: Comizio, Rabbia 2→3.
- Carla: Comizio, Rabbia 3→4.
- Dario: Comizio, Fiducia 2→3.
- Anna: Comizio, Rabbia 4→5.
- Bruno: Campagna, Bruno 9→10.
- Carla: Fondi neri, +4 monete; Carla pesca Corruzione *(3)*.
- Dario: Assistenza, paga 3; Operai: Preoccupato→Sereno; Dario 9→10.
- Anna: Infiltrazione, paga 1; Periferie: Preoccupato→Arrabbiato.
- Carla gioca *Macchina del fango*: contro Anna, dado 5: Anna 10→8.
- Dario gioca *Donazione misteriosa*: dado 2, riceve 2 monete.
- Anna gioca *Opinione volubile*: dado 1, Operai: Sereno→Preoccupato.

**Conseguenze**

- Registro: Paura 3, Rabbia 5, Fiducia 3, Ignoranza 2.
- L'attenzione cala: Rabbia 5→4.

> **Regola.** Prima si scrive il registro, poi i temi a 6 scendono di 2 e quelli a 4 o 5 di 1. La Strategia matura il livello registrato, non quello dopo il calo.


| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 8 | 4 | 0 | 1 *(2)* | 0 *(-)* | 1 | 0 |
| Bruno | 10 | 5 | 0 | 0 *(-)* | 0 *(-)* | 2 | 0 |
| Carla | 9 | 9 | 0 | 1 *(3)* | 0 *(-)* | 1 | 0 |
| Dario | 10 | 4 | 0 | 0 *(-)* | 0 *(-)* | 1 | 0 |

Economia 3, Immigrazione 3, Dipendenza: Cina 0, Russia 1, USA 1, Israele 1. Gruppi: Operai Preoccupato, Periferie Arrabbiato.

### Turno 2

**Evento**

- **Video virale** (E04). Effetto: Ignoranza +1. Danno: Chi ha più consenso: -2 consensi. Colpa: Cina.
  - Ignoranza 2→3.
  - Reazioni: Anna *Cavalcare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Insabbiare*.
  - Insabbiare: Dario pesca Corruzione *(1)*.
  - Aiutare: Carla paga 3, Carla 9→11; Bruno paga 3, Bruno 10→12.
  - Cavalcare, da solo: Anna 8→11.
  - Danno: Bruno 12→10; Dario evita il danno.

**Piazza**

- Carla: Coltiva un contatto, paga 3 (3 + Fiducia 3 - Ignoranza 3); ne tiene uno *(Agente dei servizi)*.
- Dario: Coltiva un contatto, paga 3 (3 + Fiducia 3 - Ignoranza 3); ne tiene uno *(Magistrato amico)*.
- Anna: Coltiva un contatto, paga 3 (3 + Fiducia 3 - Ignoranza 3); ne tiene uno *(Procuratore compiacente)*.
- Bruno: Fondi neri, +4 monete; Bruno pesca Corruzione *(3)*.
- Carla: Campagna, Carla 11→12.
- Dario: Accordo estero, +3 monete e un segnalino Estero *(USA)*.

> **Regola.** Il segnalino è uno dei sei personali e va coperto davanti a sé: gli altri sanno quanti accordi hai, non con chi. Resta anche dopo le elezioni, finché qualcuno non lo scopre. Se ne possono avere al massimo 3 coperti. Nella terza legislatura non si firma più.

- Anna: Infiltrazione, paga 1; **protesta di Periferie** (torna Preoccupato): Rabbia 4→5, contagio Giovani: Sereno→Preoccupato.

> **Regola.** La protesta è il gradino dopo Arrabbiato: scoppia subito, ogni volta che un gruppo già Arrabbiato peggiora. Il contagio può farne scoppiare un'altra.

- Bruno: Coltiva un contatto, paga 3 (3 + Fiducia 3 - Ignoranza 3); ne tiene uno *(Procuratore compiacente)*.
- Carla gioca *Macchina del fango*: contro Anna, dado 5: Anna 11→9.

**Conseguenze**

- Registro: Paura 3, Rabbia 5, Fiducia 3, Ignoranza 3.
- L'attenzione cala: Rabbia 5→4.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 9 | 2 | 0 | 1 *(2)* | 0 *(-)* | 1 | 1 |
| Bruno | 10 | 5 | 0 | 1 *(3)* | 0 *(-)* | 2 | 1 |
| Carla | 12 | 5 | 0 | 1 *(3)* | 0 *(-)* | 0 | 1 |
| Dario | 10 | 6 | 0 | 1 *(1)* | 1 *(USA)* | 1 | 1 |

Economia 3, Immigrazione 3, Dipendenza: Cina 0, Russia 1, USA 1, Israele 1. Gruppi: Operai Preoccupato, Periferie Preoccupato, Giovani Preoccupato.

### Elezioni

- Coalizioni dichiarate prima dello spoglio: Carla con Anna; Dario con Bruno.

> **Regola.** Le coalizioni si dichiarano prima di scoprire le carte e sono vincolanti. Massimo 2 partiti.


| Partito | Strategia | Consenso | Già incassati | Strategia (turni registrati) | **Voti** |
|---|---|---|---|---|---|
| Anna | Antagonista | 9 | 0 | Rabbia: 5 + 5 = 10 | **19** |
| Bruno | Antagonista | 10 | 0 | Rabbia: 5 + 5 = 10 | **20** |
| Carla | Antagonista | 12 | 0 | Rabbia: 5 + 5 = 10 | **22** |
| Dario | Riformista | 10 | 0 | Fiducia: 3 + 3 = 6 | **16** |

- PV per Voti individuali: Carla +3, Bruno +2, Anna +1.
- Somme: Carla e Anna 41; Dario e Bruno 36.
- **Governo:** Carla premier, Anna alleato. Stabilità iniziale 6.
- Carla ha pescato due Strategie uguali: le mostra (Riformista), le rimescola e ne pesca altre due.
- Consenso di nuovo a 10, Voti azzerati, Manovre riprese, nuove Strategie *(Anna Populista, Bruno Nazionalista, Carla Populista, Dario Nazionalista)*. Restano PV, monete, Corruzione, Esteri, Scandali e Contatti.

## Prima legislatura

### Turno 1

**Evento**

- **Chiude una fabbrica** (E01). Effetto: Economia -1, Operai diventa Arrabbiato. Danno: Ogni partito al governo: -2 consensi. Colpa: Cina.
  - Economia 3→2; Operai: Preoccupato→Arrabbiato.
  - Reazioni: Anna *Incolpare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Aiutare*.
  - Aiutare, in tre o più: Carla paga 3, Carla 10→11; Dario paga 3, Dario 10→11; Bruno paga 3, Bruno 10→11; Operai: Arrabbiato→Preoccupato.
  - Incolpare: Anna contro Dario. Rivela USA: fallisce, ma Anna gioca *Procuratore compiacente* e fabbrica le prove: Dario 11→9; Anna pesca Corruzione *(0)*.

> **Regola.** Con Corruzione si perde 1 + il valore rivelato, con la potenza nominata 3. Se fallisce, l'accusatore perde 2 e il bersaglio guadagna 1.

  - Danno: Carla 11→9; Anna 10→8.

**Piazza**

- Carla: Comizio, Ignoranza 3→4.
- Dario: Comizio, Paura 3→4.
- Anna: Comizio, Ignoranza 4→5.
- Bruno: Comizio, Paura 4→5.
- Carla: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Dario: Dossier, paga 1 e pesca uno Scandalo *(La pista di Tel Aviv)*.
- Anna: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Magistrato amico)*.
- Bruno: Accordo estero, +3 monete e un segnalino Estero *(Israele)*.
- Carla: Assistenza, paga 3; Operai: Preoccupato→Sereno; Carla 9→10.

**Governo**

- Carla pesca 3 riforme e le mostra ad Anna *(Bilancio trasparente, Liberalizzazione del gioco d'azzardo, Diversificazione energetica)*.
- Proposta: **Liberalizzazione del gioco d'azzardo** (R43). Effetto: Economia +1, Ignoranza +1, Periferie peggiora.
  - Carla offre 2 monete a Dario per il suo voto. Dario accetta.

> **Regola.** Gli scambi di monete sono liberi. La promessa non è vincolante: incassate le monete, si può votare come si vuole.

  - Voto palese: sì Anna, Carla, Dario; no Bruno.
  - Approvata 3 a 1. Manovre mescolate: 2 Sostegno, 2 Neutrale, 0 Sabotaggio *(Anna Sostegno, Bruno Neutrale, Carla Sostegno, Dario Neutrale)*.
  - **Attuata**. Stabilità 6→7; Anna 8→9; Carla 10→11; Dario 9→10; Economia 2→3; Ignoranza 5→6; Periferie: Preoccupato→Arrabbiato.

> **Regola.** A riforma attuata, Stabilità +1 e +1 consenso a premier e alleato. Poi si applica l'effetto della carta.


**Conseguenze**

- Registro: Paura 5, Rabbia 4, Fiducia 3, Ignoranza 6.
- L'attenzione cala: Paura 5→4, Rabbia 4→3, Ignoranza 6→4.
- Fine turno: Stabilità 7→6.
- PV di governo: Carla +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 9 | 3 | 2 | 2 *(2+0)* | 0 *(-)* | 1 | 1 |
| Bruno | 11 | 7 | 2 | 1 *(3)* | 1 *(Israele)* | 2 | 1 |
| Carla (premier) | 11 | 3 | 4 | 1 *(3)* | 1 *(Russia)* | 0 | 1 |
| Dario | 10 | 6 | 0 | 1 *(1)* | 1 *(USA)* | 2 | 1 |

Economia 3, Immigrazione 3, Dipendenza: Cina 0, Russia 1, USA 1, Israele 1. Stabilità 6. Gruppi: Periferie Arrabbiato, Giovani Preoccupato.

### Turno 2

**Evento**

- **Fuorionda** (E31). Effetto: Nessuno. Danno: Un partito a caso: -2 consensi. Colpa: Corruzione.
  - Sorteggio del bersaglio: Bruno.
  - Reazioni: Anna *Incolpare*, Bruno *Incolpare*, Carla *Cavalcare*, Dario *Aiutare*.
  - Aiutare: Dario paga 3, Dario 10→12.
  - Cavalcare, da solo: Carla 11→14.
  - Incolpare: Anna contro Bruno. Rivela Corruzione 3: riesce, Bruno 11→7.
  - Incolpare: Bruno contro Anna. Rivela Corruzione 0: fallisce, ma Bruno gioca *Procuratore compiacente* e fabbrica le prove: Anna 9→7; Bruno pesca Corruzione *(1)*.
  - Danno: Bruno 7→5.

**Piazza**

- Carla: Comizio, Ignoranza 4→5.
- Dario: Comizio, Paura 4→5.
- Anna: Comizio, Ignoranza 5→6.
- Bruno: Comizio, Paura 5→6.
- Carla: Assistenza, paga 3; Periferie: Arrabbiato→Preoccupato; Carla 14→15.
- Dario: Infiltrazione, paga 1; Periferie: Preoccupato→Arrabbiato.
- Anna: Assistenza, paga 3; Periferie: Arrabbiato→Preoccupato; Anna 7→8.
- Bruno: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 6); ne tiene uno *(Direttore di giornale)*.
- Carla: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.

**Governo**

- Carla pesca 3 riforme e le mostra ad Anna *(Autorità anticorruzione, Registro delle lobby, Fondi alla scuola pubblica)*.
- Proposta: **Registro delle lobby** (R24). Effetto: Ognuno che ha segnalini Esteri ne scarta uno senza mostrarlo, oppure ne mostra uno a tutti e lo ricopre.
  - Carla offre 2 monete a Dario per il suo voto. Dario accetta.
  - Voto palese: sì Anna, Carla, Dario; no Bruno.
  - Approvata 3 a 1. Manovre mescolate: 2 Sostegno, 2 Neutrale, 0 Sabotaggio *(Anna Sostegno, Bruno Neutrale, Carla Sostegno, Dario Neutrale)*.
  - **Attuata**. Stabilità 6→7; Anna 8→9; Carla 15→16; Dario 12→13; Bruno scarta un segnalino Estero senza mostrarlo *(Israele)*; Carla scarta un segnalino Estero senza mostrarlo *(Russia)*; Dario scarta un segnalino Estero senza mostrarlo *(USA)*.

**Conseguenze**

- Registro: Paura 6, Rabbia 3, Fiducia 3, Ignoranza 6.
- L'attenzione cala: Paura 6→4, Ignoranza 6→4.
- Fine turno: Stabilità 7→6.
- PV di governo: Carla +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 9 | 2 | 3 | 2 *(2+0)* | 0 *(-)* | 1 | 1 |
| Bruno | 5 | 8 | 2 | 1 *(1)* | 0 *(-)* | 2 | 1 |
| Carla (premier) | 16 | 4 | 5 | 1 *(3)* | 1 *(Russia)* | 0 | 1 |
| Dario | 13 | 6 | 0 | 1 *(1)* | 0 *(-)* | 2 | 1 |

Economia 3, Immigrazione 3, Dipendenza: Cina 0, Russia 1, USA 1, Israele 1. Stabilità 6. Gruppi: Periferie Preoccupato, Giovani Preoccupato.

### Turno 3

**Evento**

- **Accordo europeo sui migranti** (E39). Effetto: Immigrazione -1, Fiducia +1. Danno: nessuno. Colpa: Nessuna.
  - Immigrazione 3→2; Fiducia 3→4.
  - Reazioni: Anna *Cavalcare*, Bruno *Cavalcare*, Carla *Cavalcare*, Dario *Aiutare*.
  - Aiutare: Dario paga 3, Dario 13→15.
  - Cavalcare, in troppi: nessun effetto.

**Piazza**

- Carla: Assistenza, paga 3; Periferie: Preoccupato→Sereno; Carla 16→17.
- Dario: Assistenza, paga 3; Giovani: Preoccupato→Sereno; Dario 15→16.
- Anna: Comizio, Ignoranza 4→5.
- Bruno: Comizio, Paura 4→5.
- Carla: Dossier, paga 1 e pesca uno Scandalo *(«Sovversivi!»)*.
- Dario: Fondi neri, +4 monete; Dario pesca Corruzione *(1)*.
- Anna: Indagine su Dario, paga 1 e vede un segnalino *(Corruzione 1)*.
- Bruno: Infiltrazione, paga 1; Periferie: Sereno→Preoccupato.
- Carla: Fondi neri, +4 monete; Carla pesca Corruzione *(2)*.
- Carla usa *Agente dei servizi* e guarda la Strategia di Dario *(Nazionalista)*; Carla pesca Corruzione *(2)*.
- Bruno usa *Direttore di giornale*: Paura 5→6, Ignoranza 5→4; Bruno pesca Corruzione *(3)*.

**Governo**

- Carla pesca 3 riforme e le mostra ad Anna *(Accordo sui dati, Scudo missilistico, Cooperazione militare)*.
- Proposta: **Scudo missilistico** (R46). Effetto: USA +2, Provincia migliora.
  - Carla offre 2 monete a Dario per il suo voto. Dario accetta.
  - Voto palese: sì Anna, Carla, Dario; no Bruno.
  - Approvata 3 a 1. Manovre mescolate: 0 Sostegno, 2 Neutrale, 2 Sabotaggio *(Anna Neutrale, Bruno Sabotaggio, Carla Neutrale, Dario Sabotaggio)*.
  - Sabotaggi superiori ai Sostegni: **fallisce**. Stabilità 6→5; Carla 17→16; Anna 9→8.
- **Scandalo.** Bruno accusa Carla: *Inchiesta sulle tangenti*. Mostra Corruzione 3 + 2 + 2 (totale 7). **Fondata**, perde 7 consensi: Carla 16→9; Anna 8→7; Stabilità 5→3.

> **Regola.** Nelle accuse di corruzione fondate si perde il numero sulla carta o il totale dei segnalini, se è più alto. Poi i segnalini si scartano. Se l'accusa è infondata tornano coperti.


**Conseguenze**

- Umori: Immigrazione 2: Imprenditori: Sereno→Preoccupato.

> **Regola.** Economia e Immigrazione portano i gruppi Sereni al massimo a Preoccupati: da sole non fanno scoppiare proteste. L'Economia a 5 o più calma invece di un livello.

- Registro: Paura 6, Rabbia 3, Fiducia 4, Ignoranza 4.
- L'attenzione cala: Paura 6→4, Fiducia 4→3, Ignoranza 4→3.
- Fine turno: Stabilità 3→2.
- PV di governo: Carla +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 7 | 3 | 4 | 2 *(2+0)* | 0 *(-)* | 1 | 1 |
| Bruno | 5 | 9 | 2 | 2 *(1+3)* | 0 *(-)* | 1 | 0 |
| Carla (premier) | 9 | 5 | 6 | 0 *(-)* | 1 *(Russia)* | 1 | 0 |
| Dario | 16 | 8 | 0 | 2 *(1+1)* | 0 *(-)* | 2 | 1 |

Economia 3, Immigrazione 2, Dipendenza: Cina 0, Russia 1, USA 1, Israele 1. Stabilità 2. Gruppi: Periferie Preoccupato, Imprenditori Preoccupato.

### Turno 4

**Evento**

- **Alluvione** (E02). Effetto: Fiducia +1 (solidarietà), Provincia peggiora. Danno: Ogni partito al governo: -2 consensi. Colpa: Corruzione.
  - Fiducia 3→4; Provincia: Sereno→Preoccupato.
  - Reazioni: Anna *Aiutare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Cavalcare*.
  - Aiutare, in tre o più: Carla paga 3, Carla 9→10; Anna paga 3, Anna 7→8; Bruno paga 3, Bruno 5→6; Provincia: Preoccupato→Sereno.
  - Cavalcare, da solo: Dario 16→19.
  - Danno: Carla 10→8; Anna 8→6.

**Piazza**

- Carla: Fondi neri, +4 monete; Carla pesca Corruzione *(1)*.
- Dario: Campagna, Dario 19→20.
- Anna: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Bruno: Coltiva un contatto, paga 4 (3 + Fiducia 4 - Ignoranza 3); ne tiene uno *(Magistrato amico)*.
- Carla: Assistenza, paga 3; Periferie: Preoccupato→Sereno; Carla 8→9.
- Dario: Assistenza, paga 3; Imprenditori: Preoccupato→Sereno; Dario 20→21.
- Anna: Campagna, Anna 6→7.
- Bruno: Dossier, paga 1 e pesca uno Scandalo *(«Demagoghi!»)*.
- **Scandalo.** Bruno accusa Anna: *«Demagoghi!»*. Anna gioca *Magistrato amico* (Anna pesca Corruzione *(1)*): accusa archiviata, nessuna prova mostrata.

> **Regola.** L'accusa archiviata non dice a nessuno se fosse fondata e non conta nel limite: un altro giocatore può accusare lo stesso partito in questo turno. Chi ha accusato ha comunque speso la sua carta del turno.

- Carla: Comizio, Paura 4→3.

**Governo**

- Carla pesca 3 riforme e le mostra ad Anna *(Gasdotto orientale, Bonus giovani, Software di sorveglianza)*.
- Proposta: **Gasdotto orientale** (R21). Effetto: Russia +2, Rabbia -1.
  - Voto palese: sì Anna, Bruno, Carla, Dario; nessun no.
  - Approvata 4 a 0. Manovre mescolate: 1 Sostegno, 2 Neutrale, 1 Sabotaggio *(Anna Neutrale, Bruno Sabotaggio, Carla Neutrale, Dario Sostegno)*.
  - **Attuata**. Stabilità 2→3; Anna 7→8; Carla 9→10; Russia 1→3; Rabbia 3→2.

**Conseguenze**

- Umori: Immigrazione 2: Imprenditori: Sereno→Preoccupato.
- Registro: Paura 3, Rabbia 2, Fiducia 4, Ignoranza 3.
- L'attenzione cala: Fiducia 4→3.
- Fine turno: Stabilità 3→2.
- PV di governo: Carla +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 8 | 5 | 5 | 3 *(2+0+1)* | 1 *(Russia)* | 1 | 0 |
| Bruno | 6 | 3 | 2 | 2 *(1+3)* | 0 *(-)* | 1 | 1 |
| Carla (premier) | 10 | 6 | 7 | 1 *(1)* | 1 *(Russia)* | 1 | 0 |
| Dario | 21 | 7 | 0 | 2 *(1+1)* | 0 *(-)* | 2 | 1 |

Economia 3, Immigrazione 2, Dipendenza: Cina 0, Russia 3, USA 1, Israele 1. Stabilità 2. Gruppi: Imprenditori Preoccupato.

### Elezioni

- Coalizioni dichiarate prima dello spoglio: Carla con Bruno; Dario con Anna.

| Partito | Strategia | Consenso | Già incassati | Strategia (turni registrati) | **Voti** |
|---|---|---|---|---|---|
| Anna | Populista | 8 | 0 | Ignoranza: 6 + 6 + 4 + 3 = 19 | **27** |
| Bruno | Nazionalista | 6 | 0 | Paura: 5 + 6 + 6 + 3 = 20 | **26** |
| Carla | Populista | 10 | 0 | Ignoranza: 6 + 6 + 4 + 3 = 19 | **29** |
| Dario | Nazionalista | 21 | 0 | Paura: 5 + 6 + 6 + 3 = 20 | **41** |

- PV per Voti individuali: Dario +6, Carla +4, Anna +2.
- Somme: Dario e Anna 68; Carla e Bruno 55.
- **Governo:** Dario premier, Anna alleato. Stabilità iniziale 6.
- Bruno ha pescato due Strategie uguali: le mostra (Nazionalista), le rimescola e ne pesca altre due.
- Consenso di nuovo a 10, Voti azzerati, Manovre riprese, nuove Strategie *(Anna Riformista, Bruno Nazionalista, Carla Riformista, Dario Populista)*. Restano PV, monete, Corruzione, Esteri, Scandali e Contatti.

## Seconda legislatura

### Turno 1

**Evento**

- **Sbarchi record** (E06). Effetto: Immigrazione +1, Paura +1. Danno: Stabilità -1. Colpa: Corruzione.
  - Immigrazione 2→3; Paura 3→4.
  - Reazioni: Anna *Aiutare*, Bruno *Incolpare*, Carla *Aiutare*, Dario *Cavalcare*.
  - Aiutare: Anna paga 3, Anna 10→12; Carla paga 3, Carla 10→12.
  - Cavalcare, da solo: Dario 10→13.
  - Incolpare: Bruno contro Anna. Rivela Corruzione 1: riesce, Anna 12→10.
  - Danno: Stabilità 6→5.

**Piazza**

- Dario: Comizio, Ignoranza 3→4.
- Anna: Comizio, Fiducia 3→4.
- Bruno: Comizio, Paura 4→5.
- Carla: Comizio, Fiducia 4→5.
- Dario: Assistenza, paga 3; Imprenditori: Preoccupato→Sereno; Dario 13→14.
- Anna: Campagna, Anna 10→11.
- Bruno: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Carla: Campagna, Carla 12→13.
- Dario: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.

**Governo**

- Dario pesca 3 riforme e le mostra ad Anna *(Riforma della TV di Stato, Biblioteche e cultura, Centrale nucleare in appalto)*.
- Proposta: **Riforma della TV di Stato** (R19). Effetto: Ignoranza +1. Il premier prende la TV di Stato.
  - Dario offre 2 monete a Carla per il suo voto. Carla accetta.
  - Voto palese: sì Anna, Carla, Dario; no Bruno.
  - Approvata 3 a 1. Manovre mescolate: 2 Sostegno, 0 Neutrale, 2 Sabotaggio *(Anna Sostegno, Bruno Sabotaggio, Carla Sabotaggio, Dario Sostegno)*.
  - **Attuata**. Stabilità 5→6; Anna 11→12; Carla 13→14; Dario 14→15; Ignoranza 4→5; Dario prende la TV di Stato.

**Conseguenze**

- Registro: Paura 5, Rabbia 2, Fiducia 5, Ignoranza 5.
- L'attenzione cala: Paura 5→4, Fiducia 5→4, Ignoranza 5→4.
- Fine turno: Stabilità 6→5.
- PV di governo: Dario +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 12 | 4 | 8 | 2 *(2+0)* | 1 *(Russia)* | 1 | 0 |
| Bruno | 10 | 8 | 2 | 2 *(1+3)* | 1 *(Russia)* | 1 | 1 |
| Carla | 14 | 7 | 11 | 1 *(1)* | 1 *(Russia)* | 1 | 0 |
| Dario (premier) | 15 | 8 | 7 | 2 *(1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 3, Immigrazione 3, Dipendenza: Cina 0, Russia 3, USA 1, Israele 1. Stabilità 5. Gruppi: tutti Sereni. TV di Stato: Dario.

### Turno 2

**Evento**

- **Cortei per Gaza** (E35). Effetto: Israele -1, Rabbia +1. Danno: Ogni partito al governo: -1 consenso. Colpa: Israele.
  - Israele 1→0; Rabbia 2→3.
  - Reazioni: Anna *Cavalcare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Aiutare*.
  - Aiutare, in tre o più: Dario paga 3, Dario 15→16; Bruno paga 3, Bruno 10→11; Carla paga 3, Carla 14→15.
  - Cavalcare, da solo: Anna 12→15.
  - Danno: Dario 16→15; Anna 15→14.

**Piazza**

- Dario: Comizio, Ignoranza 4→5.
- Anna: Comizio, Fiducia 4→5.
- Bruno: Comizio, Paura 4→5.
- Carla: Comizio, Fiducia 5→6.
- Dario: Indagine su Anna, paga 1 e vede un segnalino *(Corruzione 2)*.
- Anna: Fare lobby, paga 2; Russia 3→4.

> **Regola.** La lobby è pubblica: tutti vedono quale potenza viene spinta, non il motivo. Come ogni azione, si fa al massimo una volta per turno.

- Bruno: Coltiva un contatto, paga 4 (3 + Fiducia 6 - Ignoranza 5); ne tiene uno *(Magistrato amico)*.
- Carla: Fare lobby, paga 2; Russia 4→5.
- Dario: Dossier, paga 1 e pesca uno Scandalo *(Conti all'estero)*.
- **Scandalo.** Dario accusa Bruno: *Conti all'estero*. Bruno gioca *Magistrato amico* (Bruno pesca Corruzione *(0)*): accusa archiviata, nessuna prova mostrata.

**Governo**

- Dario pesca 3 riforme e le mostra ad Anna *(Tagli alla scuola, Decreto sicurezza, Controlli alle frontiere)*.
- Proposta: **Tagli alla scuola** (R04). Effetto: Ignoranza +2, Economia +1, Giovani peggiora.
  - Dario offre 2 monete a Carla per il suo voto. Carla accetta.
  - Voto palese: sì Anna, Carla, Dario; no Bruno.
  - Approvata 3 a 1. Manovre mescolate: 2 Sostegno, 2 Neutrale, 0 Sabotaggio *(Anna Sostegno, Bruno Neutrale, Carla Neutrale, Dario Sostegno)*.
  - **Attuata**. Stabilità 5→6; Anna 14→15; Carla 15→16; Dario 15→16; Ignoranza 5→6; Economia 3→4; Giovani: Sereno→Preoccupato.

**Conseguenze**

- Potenze: Russia a 5: Immigrazione 3→4.
- Condizioni: Immigrazione 4: Paura già a 5, non sale, Ignoranza già a 6, non sale.
- Umori: Immigrazione 4: Operai: Sereno→Preoccupato, Periferie: Sereno→Preoccupato, Provincia: Sereno→Preoccupato.
- Registro: Paura 5, Rabbia 3, Fiducia 6, Ignoranza 6.
- L'attenzione cala: Paura 5→4, Fiducia 6→4, Ignoranza 6→4.
- Fine turno: Stabilità 6→5.
- PV di governo: Dario +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 15 | 4 | 9 | 2 *(2+0)* | 1 *(Russia)* | 1 | 0 |
| Bruno | 11 | 3 | 2 | 3 *(1+3+0)* | 1 *(Russia)* | 1 | 1 |
| Carla | 16 | 6 | 11 | 1 *(1)* | 1 *(Russia)* | 1 | 0 |
| Dario (premier) | 16 | 4 | 8 | 2 *(1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 4, Immigrazione 4, Dipendenza: Cina 0, Russia 5, USA 1, Israele 0. Stabilità 5. Gruppi: Operai Preoccupato, Periferie Preoccupato, Giovani Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Turno 3

**Evento**

- **Caro bollette** (E08). Effetto: Economia -1, Rabbia +1, Pensionati peggiora. Danno: Stabilità -1. Colpa: Russia.
  - Economia 4→3; Rabbia 3→4; Pensionati: Sereno→Preoccupato.
  - Reazioni: Anna *Cavalcare*, Bruno *Cavalcare*, Carla *Aiutare*, Dario *Cavalcare*.
  - Aiutare: Carla paga 3, Carla 16→18; Pensionati: Preoccupato→Sereno.
  - Cavalcare, in troppi: nessun effetto.
  - Danno: Stabilità 5→4.

**Piazza**

- Dario: Assistenza, paga 3; Operai: Preoccupato→Sereno; Dario 16→17.
- Anna: Assistenza, paga 3; Periferie: Preoccupato→Sereno; Anna 15→16.
- Bruno: Comizio, Paura 4→5.
- Carla: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 0)*.
- Dario: Fondi neri, +4 monete; Dario pesca Corruzione *(1)*.
- Anna: Comizio, Fiducia 4→5.
- Bruno: Indagine su Dario, paga 1 e vede un segnalino *(Corruzione 1)*.
- Carla: Comizio, Fiducia 5→6.
- Dario: Comizio, Ignoranza 4→5.

**Governo**

- Dario pesca 3 riforme e le mostra ad Anna *(Taglio delle tasse, Condono, Pensione anticipata)*.
- Proposta: **Condono** (R09). Effetto: Economia +1, Fiducia -1. Ognuno può scartare un proprio segnalino Corruzione senza mostrarlo.
  - Voto palese: sì Anna, Bruno, Dario; no Carla.
  - Approvata 3 a 1. Manovre mescolate: 0 Sostegno, 2 Neutrale, 2 Sabotaggio *(Anna Sabotaggio, Bruno Neutrale, Carla Sabotaggio, Dario Neutrale)*.
  - Sabotaggi superiori ai Sostegni: **fallisce**. Stabilità 4→3; Dario 17→16; Anna 16→15.

**Conseguenze**

- Potenze: Russia a 5: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 5, non sale, Ignoranza già a 5, non sale.
- Umori: Immigrazione 4: Operai: Sereno→Preoccupato, Periferie: Sereno→Preoccupato.
- Registro: Paura 5, Rabbia 4, Fiducia 6, Ignoranza 5.
- L'attenzione cala: Paura 5→4, Rabbia 4→3, Fiducia 6→4, Ignoranza 5→4.
- Fine turno: Stabilità 3→2.
- PV di governo: Dario +1, Anna +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 15 | 3 | 10 | 2 *(2+0)* | 1 *(Russia)* | 1 | 0 |
| Bruno | 11 | 4 | 2 | 3 *(1+3+0)* | 1 *(Russia)* | 1 | 1 |
| Carla | 18 | 4 | 11 | 1 *(1)* | 1 *(Russia)* | 1 | 0 |
| Dario (premier) | 16 | 8 | 9 | 3 *(1+1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 3, Immigrazione 4, Dipendenza: Cina 0, Russia 5, USA 1, Israele 0. Stabilità 2. Gruppi: Operai Preoccupato, Periferie Preoccupato, Giovani Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Turno 4

**Evento**

- **Esercitazioni congiunte** (E55). Effetto: USA +1, Paura -1. Danno: nessuno. Colpa: Nessuna.
  - USA 1→2; Paura 4→3.
  - Reazioni: Anna *Cavalcare*, Bruno *Cavalcare*, Carla *Cavalcare*, Dario *Cavalcare*.
  - Cavalcare, in troppi: nessun effetto.

**Piazza**

- Dario: Assistenza, paga 3; Operai: Preoccupato→Sereno; Dario 16→17.
- Anna: Assistenza, paga 3; Periferie: Preoccupato→Sereno; Anna 15→16.
- Bruno: Coltiva un contatto, paga 3 (3 + Fiducia 4 - Ignoranza 4); ne tiene uno *(Parlamentare in vendita)*.
- Carla: Assistenza, paga 3; Giovani: Preoccupato→Sereno; Carla 18→19.
- Dario: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 0)*.
- Anna: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Bruno: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Carla: Accordo estero, +3 monete e un segnalino Estero *(Russia)*.
- Dario: Fare lobby, paga 2; Russia 5→6.

**Governo**

- Dario pesca 3 riforme e le mostra ad Anna *(Stretta sulle intercettazioni, Limiti alle manifestazioni, Salario minimo)*.
- Proposta: **Stretta sulle intercettazioni** (R07). Effetto: Fiducia -1. Fino alle elezioni ogni Indagine costa 1 moneta in più.
  - **Questione di fiducia.** Il voto di Dario vale doppio: se la riforma non passa, il governo cade.

> **Regola.** La questione di fiducia si pone una volta per legislatura, prima della trattativa. Se passa non si giocano Manovre. Se non passa, anche solo in parità, il governo cade.

  - Voto palese: sì Anna, Dario; no Bruno, Carla.
  - Bruno gioca *Parlamentare in vendita*, un voto in più: 3 a 3; Bruno pesca Corruzione *(1)*.
  - 3 a 3: **fiducia negata**. Stabilità 2→0. **Il governo cade**: Dario 17→14, Anna 16→13.

> **Regola.** A Stabilità 0 ogni partito ancora al governo perde 3 consensi. Il turno si conclude senza fase Governo, senza terza azione del premier e senza PV di governo. Ogni partito all'opposizione riceve 1 PV, poi si vota.


**Conseguenze**

- Potenze: Russia a 6: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 3, non sale, Ignoranza già a 4, non sale.
- Umori: Immigrazione 4: Operai: Sereno→Preoccupato, Periferie: Sereno→Preoccupato.
- Registro: Paura 3, Rabbia 3, Fiducia 4, Ignoranza 4.
- L'attenzione cala: Fiducia 4→3, Ignoranza 4→3.
- Governo caduto, PV all'opposizione: Bruno +1, Carla +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna (alleato) | 13 | 5 | 10 | 2 *(2+0)* | 2 *(Russia, Russia)* | 1 | 0 |
| Bruno | 11 | 6 | 3 | 4 *(1+3+0+1)* | 2 *(Russia, Russia)* | 1 | 1 |
| Carla | 19 | 6 | 12 | 1 *(1)* | 2 *(Russia, Russia)* | 1 | 0 |
| Dario (premier) | 14 | 4 | 9 | 3 *(1+1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 3, Immigrazione 4, Dipendenza: Cina 0, Russia 6, USA 2, Israele 0. Stabilità 0. Gruppi: Operai Preoccupato, Periferie Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Elezioni

- Coalizioni dichiarate prima dello spoglio: nessuna.

| Partito | Strategia | Consenso | Già incassati | Strategia (turni registrati) | **Voti** |
|---|---|---|---|---|---|
| Anna | Riformista | 13 | 0 | Fiducia: 5 + 6 + 6 + 4 = 21 | **34** |
| Bruno | Nazionalista | 11 | 0 | Paura: 5 + 5 + 5 + 3 = 18 | **29** |
| Carla | Riformista | 19 | 0 | Fiducia: 5 + 6 + 6 + 4 = 21 | **40** |
| Dario | Populista | 14 | 0 | Ignoranza: 5 + 6 + 5 + 4 = 20 | **34** |

- PV per Voti individuali: Carla +6, Dario +4, Anna +2.
- Somme: Carla 40; Anna 34; Dario 34; Bruno 29.
- **Governo:** Carla premier, da solo. Stabilità iniziale 6.
- Carla ha pescato due Strategie uguali: le mostra (Antagonista), le rimescola e ne pesca altre due.
- Consenso di nuovo a 10, Voti azzerati, Manovre riprese, nuove Strategie *(Anna Populista, Bruno Populista, Carla Nazionalista, Dario Nazionalista)*. Restano PV, monete, Corruzione, Esteri, Scandali e Contatti.

## Terza legislatura

### Turno 1

**Evento**

- **Sciopero generale** (E13). Effetto: Rabbia +1, Operai peggiora. Danno: Stabilità -1. Colpa: Corruzione.
  - Rabbia 3→4; Operai: Preoccupato→Arrabbiato.
  - Reazioni: Anna *Aiutare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Incolpare*.
  - Aiutare, in tre o più: Carla paga 3, Carla 10→11; Anna paga 3, Anna 10→11; Bruno paga 3, Bruno 10→11; Operai: Arrabbiato→Preoccupato.
  - Incolpare: Dario contro Anna. Rivela Corruzione 2: riesce, Anna 11→8.
  - Danno: Stabilità 6→5.

**Piazza**

- Carla: Comizio, Paura 3→4.
- Dario: Comizio, Paura 4→5.
- Anna: Comizio, Ignoranza 3→4.
- Bruno: Comizio, Ignoranza 4→5.
- Carla: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 1)*.
- Dario: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 1)*.
- Anna: Fondi neri, +4 monete; Anna pesca Corruzione *(0)*.
- Bruno: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Agente dei servizi)*.
- Carla: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Direttore di giornale)*.
- Carla usa *Direttore di giornale*: Paura 5→6, Ignoranza 5→4; Carla pesca Corruzione *(2)*.

**Governo**

- Carla pesca 3 riforme *(Golden power, Commesse militari, Fondi alla provincia)*.
- Proposta: **Golden power** (R23), contro USA. Effetto: Una potenza a scelta del premier -2, Economia -1.
  - Voto palese: sì Carla; no Anna, Bruno, Dario.
  - 1 a 3: **respinta**. Stabilità 5→4; Carla 11→10.

> **Regola.** Con più no che sì la riforma è respinta: toglie Stabilità e consenso come una riforma sabotata, e non si giocano Manovre.


**Conseguenze**

- Potenze: Russia a 6: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 6, non sale, Ignoranza già a 4, non sale.
- Registro: Paura 6, Rabbia 4, Fiducia 3, Ignoranza 4.
- L'attenzione cala: Paura 6→4, Rabbia 4→3, Ignoranza 4→3.
- Fine turno: Stabilità 4→3.
- PV di governo: Carla +2.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 8 | 8 | 12 | 2 *(0+0)* | 2 *(Russia, Russia)* | 1 | 0 |
| Bruno | 11 | 4 | 3 | 4 *(1+3+0+1)* | 2 *(Russia, Russia)* | 1 | 2 |
| Carla (premier) | 10 | 4 | 20 | 2 *(1+2)* | 2 *(Russia, Russia)* | 1 | 0 |
| Dario | 10 | 5 | 13 | 3 *(1+1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 3, Immigrazione 4, Dipendenza: Cina 0, Russia 6, USA 2, Israele 0. Stabilità 3. Gruppi: Operai Preoccupato, Periferie Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Turno 2

**Evento**

- **Prestito per le infrastrutture** (E50). Effetto: Cina +1, Economia +1. Danno: nessuno. Colpa: Nessuna.
  - Cina 0→1; Economia 3→4.
  - Reazioni: Anna *Aiutare*, Bruno *Aiutare*, Carla *Aiutare*, Dario *Aiutare*.
  - Aiutare, in tre o più: Carla paga 3, Carla 10→11; Dario paga 3, Dario 10→11; Anna paga 3, Anna 8→9; Bruno paga 3, Bruno 11→12.

**Piazza**

- Carla: Comizio, Paura 4→5.
- Dario: Comizio, Paura 5→6.
- Anna: Comizio, Ignoranza 3→4.
- Bruno: Comizio, Ignoranza 4→5.
- Carla: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Direttore di giornale)*.
- Dario: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 1)*.
- **Scandalo.** Anna accusa Bruno: *«Demagoghi!»*. Bruno gioca *Magistrato amico* (Bruno pesca Corruzione *(3)*): accusa archiviata, nessuna prova mostrata.
- Anna: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Bruno: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Parlamentare in vendita)*.
- Carla: Fondi neri, +4 monete; Carla pesca Corruzione *(0)*.

**Governo**

- Carla pesca 3 riforme *(Premio di maggioranza, Centri di accoglienza, Reddito di sostegno)*.
- Proposta: **Premio di maggioranza** (R29). Effetto: Rabbia +1, Fiducia -1. Il premier ottiene 3 Voti.
  - Carla offre 2 monete a Dario per il suo voto. Dario accetta.
  - Voto palese: sì Carla, Dario; no Anna, Bruno.
  - 2 a 2: **rinviata**, la Stabilità non cala. Anna 9→8; Bruno 12→11; Carla 11→10.

> **Regola.** In parità la riforma non passa, e perdono 1 consenso a testa premier, alleato e chi ha votato no. La Stabilità non cala. Per approvarla serve un voto in più, comprato, promesso o ottenuto con la questione di fiducia.


**Conseguenze**

- Potenze: Russia a 6: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 6, non sale, Ignoranza già a 5, non sale.
- Registro: Paura 6, Rabbia 3, Fiducia 3, Ignoranza 5.
- L'attenzione cala: Paura 6→4, Ignoranza 5→4.
- Fine turno: Stabilità 3→2.
- PV di governo: Carla +2.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 8 | 6 | 12 | 2 *(0+0)* | 2 *(Russia, Russia)* | 0 | 0 |
| Bruno | 11 | 2 | 3 | 5 *(1+3+0+1+3)* | 2 *(Russia, Russia)* | 1 | 2 |
| Carla (premier) | 10 | 5 | 22 | 3 *(1+2+0)* | 2 *(Russia, Russia)* | 1 | 1 |
| Dario | 11 | 5 | 13 | 3 *(1+1+1)* | 1 *(Russia)* | 2 | 1 |

Economia 4, Immigrazione 4, Dipendenza: Cina 1, Russia 6, USA 2, Israele 0. Stabilità 2. Gruppi: Operai Preoccupato, Periferie Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Turno 3

**Evento**

- **Campagna di disinformazione** (E53). Effetto: Russia +1, Ignoranza +1. Danno: Chi ha più consenso: -1 consenso. Colpa: Russia.
  - Russia resta 6; Ignoranza 4→5.
  - Reazioni: Anna *Aiutare*, Bruno *Cavalcare*, Carla *Aiutare*, Dario *Aiutare*.
  - Aiutare, in tre o più: Carla paga 3, Carla 10→11; Dario paga 3, Dario 11→12; Anna paga 3, Anna 8→9.
  - Cavalcare, da solo: Bruno 11→14.
  - Danno: Bruno 14→13; Dario 12→11.

**Piazza**

- Carla: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Dario: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Anna: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Bruno: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Parlamentare in vendita)*.
- Carla: Coltiva un contatto, paga 1 (3 + Fiducia 3 - Ignoranza 5); ne tiene uno *(Cronista d'inchiesta)*.
- Dario: Fondi neri, +4 monete; Dario pesca Corruzione *(0)*.
- Anna: Fondi neri, +4 monete; Anna pesca Corruzione *(0)*.
- Bruno: Indagine su Dario, paga 1 e vede un segnalino *(Corruzione 0)*.
- Carla: Fondi neri, +4 monete; Carla pesca Corruzione *(2)*.
- Carla usa *Direttore di giornale*: Paura 4→5, Ignoranza 5→4; Carla pesca Corruzione *(2)*.

**Governo**

- Carla pesca 3 riforme *(Riforma della TV di Stato, Deroga alle sanzioni, Smartphone in classe)*.
- Proposta: **Deroga alle sanzioni** (R26). Effetto: Russia +2, Imprenditori migliora.
  - Voto palese: sì Anna, Bruno, Carla, Dario; nessun no.
  - Approvata 4 a 0. Manovre mescolate: 4 Sostegno, 0 Neutrale, 0 Sabotaggio *(Anna Sostegno, Bruno Sostegno, Carla Sostegno, Dario Sostegno)*.
  - **Attuata**. Stabilità 2→3; Carla 11→12; Russia resta 6; Imprenditori resta Sereno.

**Conseguenze**

- Potenze: Russia a 6: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 5, non sale, Ignoranza già a 4, non sale.
- Registro: Paura 5, Rabbia 3, Fiducia 3, Ignoranza 4.
- L'attenzione cala: Paura 5→4, Ignoranza 4→3.
- Fine turno: Stabilità 3→2.
- PV di governo: Carla +2.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 9 | 8 | 12 | 3 *(0+0+0)* | 2 *(Russia, Russia)* | 0 | 0 |
| Bruno | 13 | 2 | 3 | 5 *(1+3+0+1+3)* | 2 *(Russia, Russia)* | 1 | 3 |
| Carla (premier) | 12 | 7 | 24 | 5 *(1+2+0+2+2)* | 2 *(Russia, Russia)* | 1 | 1 |
| Dario | 11 | 7 | 13 | 4 *(1+1+1+0)* | 1 *(Russia)* | 2 | 1 |

Economia 4, Immigrazione 4, Dipendenza: Cina 1, Russia 6, USA 2, Israele 0. Stabilità 2. Gruppi: Operai Preoccupato, Periferie Preoccupato, Provincia Preoccupato. TV di Stato: Dario.

### Turno 4

**Evento**

- **Crollo in borsa** (E29). Effetto: Economia -2, Imprenditori peggiora. Danno: Ogni partito al governo: -2 consensi. Colpa: USA.
  - Economia 4→2; Imprenditori: Sereno→Preoccupato.
  - Reazioni: Anna *Incolpare*, Bruno *Incolpare*, Carla *Incolpare*, Dario *Cavalcare*.
  - Cavalcare, da solo: Dario 11→14.
  - Incolpare: Carla contro Dario. Rivela Russia: fallisce, Carla 12→10, Dario 14→15.
  - Incolpare: Anna contro Dario. Rivela Russia: fallisce, Anna 9→7, Dario 15→16.
  - Incolpare: Bruno contro Dario. Rivela Russia: fallisce, Bruno 13→11, Dario 16→17.
  - Danno: Carla 10→8.

**Piazza**

- Carla: Coltiva un contatto, paga 3 (3 + Fiducia 3 - Ignoranza 3); ne tiene uno *(Direttore di giornale)*.
- Dario: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Anna: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 1)*.
- Bruno: Indagine su Carla, paga 1 e vede un segnalino *(Corruzione 0)*.
- Carla: Assistenza, paga 3; Operai: Preoccupato→Sereno; Carla 8→9.
- Dario: Assistenza, paga 3; Periferie: Preoccupato→Sereno; Dario 17→18.
- Anna: Dossier, paga 1 e pesca uno Scandalo *(«Fascisti!»)*.
- Bruno: Infiltrazione, paga 1; Provincia: Preoccupato→Arrabbiato.
- Carla: Indagine su Bruno, paga 1 e vede un segnalino *(Corruzione 3)*.
- Carla usa *Direttore di giornale*: Paura 4→5, Rabbia 3→2; Carla pesca Corruzione *(1)*.
- **Scandalo.** Anna accusa Dario: *«Fascisti!»*. Dario gioca *Magistrato amico* (Dario pesca Corruzione *(2)*): ma Carla gioca *Cronista d'inchiesta* e l'accusa prosegue. Mostra la Strategia: *Nazionalista*. **Fondata**, perde 1 consenso, ridotti dalla TV di Stato: Dario 18→17.

> **Regola.** Chi controlla la TV di Stato perde 2 consensi in meno per un'accusa fondata, ma sempre almeno 1. Finché è al governo, vale anche per il suo compagno di coalizione. La Stabilità cala lo stesso.

  - Dario incassa 17 Voti dai turni già registrati, pesca una Strategia e ne tiene una *(Nazionalista → Nazionalista)*.

> **Regola.** La nuova Strategia rende dal turno in corso, perché il registro di questo turno non è ancora stato scritto. Gli altri non sanno se è cambiata.


**Governo**

- Carla pesca 3 riforme *(Piano periferie, Scuola del merito, Banca d'investimento orientale)*.
- Proposta: **Banca d'investimento orientale** (R44). Effetto: Cina +2, Imprenditori migliora.
  - Voto palese: sì Carla; no Anna, Bruno, Dario.
  - 1 a 3: **respinta**. Stabilità 2→1; Carla 9→8.

**Conseguenze**

- Potenze: Russia a 6: Immigrazione già a 4, non sale.
- Condizioni: Immigrazione 4: Paura già a 5, non sale, Ignoranza già a 3, non sale; Economia 2: Rabbia 2→3.
- Umori: Immigrazione 4: Operai: Sereno→Preoccupato, Periferie: Sereno→Preoccupato; Economia 2: Giovani: Sereno→Preoccupato, Pensionati: Sereno→Preoccupato.
- Registro: Paura 5, Rabbia 3, Fiducia 3, Ignoranza 3.
- L'attenzione cala: Paura 5→4.
- Fine turno: Stabilità 1→0. **Il governo cade**: Carla 8→5.
- Governo caduto, PV all'opposizione: Anna +1, Bruno +1, Dario +1.

| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |
|---|---|---|---|---|---|---|---|
| Anna | 7 | 8 | 13 | 3 *(0+0+0)* | 2 *(Russia, Russia)* | 0 | 0 |
| Bruno | 11 | 2 | 4 | 5 *(1+3+0+1+3)* | 2 *(Russia, Russia)* | 1 | 3 |
| Carla (premier) | 5 | 2 | 24 | 6 *(1+2+0+2+2+1)* | 2 *(Russia, Russia)* | 1 | 0 |
| Dario | 17 | 5 | 14 | 5 *(1+1+1+0+2)* | 1 *(Russia)* | 2 | 0 |

Economia 2, Immigrazione 4, Dipendenza: Cina 1, Russia 6, USA 2, Israele 0. Stabilità 0. Gruppi: Operai Preoccupato, Periferie Preoccupato, Giovani Preoccupato, Imprenditori Preoccupato, Pensionati Preoccupato, Provincia Arrabbiato. TV di Stato: Dario.

### Elezioni

- Ultime elezioni: niente coalizioni, contano solo i Voti individuali.

| Partito | Strategia | Consenso | Già incassati | Strategia (turni registrati) | **Voti** |
|---|---|---|---|---|---|
| Anna | Populista | 7 | 0 | Ignoranza: 4 + 5 + 4 + 3 = 16 | **23** |
| Bruno | Populista | 11 | 0 | Ignoranza: 4 + 5 + 4 + 3 = 16 | **27** |
| Carla | Nazionalista | 5 | 0 | Paura: 6 + 6 + 5 + 5 = 22 | **27** |
| Dario | Nazionalista | 17 | 17 | Paura: 5 = 5 | **39** |

- PV per Voti individuali: Dario +9, Bruno +6, Carla +3.

### Accordi esteri

- Dipendenza finale: Cina 1, Russia 6, USA 2, Israele 0.
- Anna mostra Russia, Russia: +4 PV.
- Bruno mostra Russia, Russia: +4 PV.
- Carla mostra Russia, Russia: +4 PV.
- Dario mostra Russia: +2 PV.

> **Regola.** A fine partita ogni accordo mai scoperto vale 1 PV se la Dipendenza da quella potenza è 4 o 5, 2 PV se è 6, niente se è più bassa.


## Fine della partita

| Partito | PV | Corruzione finale |
|---|---|---|
| Carla | 31 | 8 |
| Dario | 25 | 5 |
| Anna | 17 | 0 |
| Bruno | 14 | 8 |

**Vince Carla**.
