#!/usr/bin/env python3
"""Genera tabellone.pdf (3 fogli + registro) e scheda-giocatore.pdf, in A4.
Uso: python3 genera_tabellone.py"""
import cairo
from genera_carte import MM, PW, PH, QUI, font, largo, acapo, centrato, tinta, icona, arrotondato, ICONE, GRUPPI

M = 12 * MM
W = PW - 2 * M

def testo(c, s, x, y, dim=9, g=False):
    font(c, dim, g); c.move_to(x, y); c.show_text(s)

def cella(c, x, y, w, h, s="", inizio=False, dim=13, colore=None, forza=.18):
    """Casella: tinta di colore se ha un effetto, bordo spesso e scritta se è il valore iniziale."""
    if colore: tinta(c, colore, forza); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(.3, .3, .3); c.set_line_width(.6); c.rectangle(x, y, w, h); c.stroke()
    if inizio:
        c.set_source_rgb(0, 0, 0); c.set_line_width(1.8); c.rectangle(x + 1, y + 1, w - 2, h - 2); c.stroke()
        font(c, 6); centrato(c, "inizio", x + w/2, y + h - 1.5*MM)
    c.set_source_rgb(0, 0, 0)
    if s: testo(c, s, x + 1.5*MM, y + dim * .8 + 1.5*MM, dim, True)

def titolo(c, s, nota=""):
    tinta(c, "Grigio"); arrotondato(c, M, 10*MM, W, 11*MM, 2*MM); c.fill()
    c.set_source_rgb(1, 1, 1); testo(c, s, M + 4*MM, 17.6*MM, 17, True); c.set_source_rgb(0, 0, 0)
    if nota:
        font(c, 8.5); assert largo(c, nota) <= W, nota
        testo(c, nota, M, 25*MM, 8.5)

def paese(c):
    titolo(c, "Il Paese", "Bordo spesso: valore iniziale. Casella colorata: lì succede qualcosa (effetto, calo o soglia). Servono 11 indicatori.")
    y = 34*MM
    sezioni = [
        ("Temi (dopo il registro: a 6 scendono di 2, a 4 o 5 di 1)", 2, [("Paura", "Nazionalista"), ("Rabbia", "Antagonista"), ("Fiducia", "Riformista"), ("Ignoranza", "Populista")]),
        ("Condizioni (nelle Conseguenze, solo se il tema è sotto 3)", 3, [("Economia", "0-2: Rabbia +1, umori | 5-6: Fiducia +1, umori"), ("Immigrazione", "4-6: Paura +1, Ignoranza +1 | 0-2 e 4-6: umori (La società)")]),
        ("Dipendenza (effetti nelle Conseguenze)", 1, [("Cina", "4-6: Economia +1 (se sotto 4)"), ("Russia", "4-6: Immigrazione +1 (se sotto 4)"), ("USA", "4-6: Ignoranza +1 (se sotto 3)"), ("Israele", "4-6: Paura +1 (se sotto 3)")]),
    ]
    cw, ch, et = 19.5*MM, 16.5*MM, W - 7*19.5*MM
    for nome, inizio, righe in sezioni:
        testo(c, nome, M, y, 11, True); y += 2.5*MM
        for r, nota in righe:
            tema = r if r in ICONE else "Dipendenza"
            tinta(c, tema); icona(c, r if r in ICONE else "Esteri", M + 4*MM, y + 5*MM, 7.5*MM); testo(c, r, M + 11*MM, y + 7*MM, 12, True); c.set_source_rgb(0, 0, 0)
            for i, n in enumerate(nota.split(" | ")): testo(c, n, M, y + (12 + 3*i)*MM, 7.5)
            for v in range(7): cella(c, M + et + v*cw, y, cw, ch, str(v), v == inizio, colore=tema if v >= 4 and not (r == "Economia" and v == 4) or v <= 2 and r in ("Economia", "Immigrazione") else None)
            y += ch
        y += 8*MM
    testo(c, "Stabilità del governo (5 se la stessa coppia è confermata)", M, y, 11, True); y += 2.5*MM
    for v in range(11): cella(c, M + v*W/11, y, W/11, ch, str(v), v == 6, colore="Rabbia" if v == 0 else "Fiducia" if v >= 7 else None)
    testo(c, "0: il governo cade. 7 o più: il premier pesca 4 riforme.", M, y + ch + 5*MM, 8.5)
    assert y + ch + 6*MM < PH - 8*MM

def freccia(c, x1, y1, x2, y2):
    c.set_line_width(2); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1); a = 2.5*MM
    c.move_to(x2 + dx*a, y2 + dy*a); c.line_to(x2 - dy*a*.8, y2 + dx*a*.8); c.line_to(x2 + dy*a*.8, y2 - dx*a*.8); c.close_path(); c.fill()

FACCE = ("\U0001F642", "\U0001F61F", "\U0001F620")

def societa(c):
    titolo(c, "La società", "Le frecce indicano chi viene contagiato da una protesta. Il numero serve per i sorteggi con il dado.")
    bw, bh, gx, gy = 81*MM, 66*MM, W - 162*MM, 13*MM
    pos = [(0, 0), (1, 0), (1, 1), (1, 2), (0, 2), (0, 1)]
    nomi = ["Operai", "Periferie", "Giovani", "Imprenditori", "Pensionati", "Provincia"]
    xy = [(M + a*(bw + gx), 33*MM + b*(bh + gy)) for a, b in pos]
    for n, (nome, (x, y)) in enumerate(zip(nomi, xy)):
        cella(c, x, y, bw, bh)
        tinta(c, "Grigio", .12); c.rectangle(x + .6, y + .6, bw - 1.2, 12.5*MM); c.fill(); tinta(c, "Grigio"); icona(c, GRUPPI[nome], x + bw - 9*MM, y + 6.7*MM, 10*MM); c.set_source_rgb(0, 0, 0)
        testo(c, f"{n+1}  {nome}", x + 4*MM, y + 9*MM, 15, True)
        iniziale = 1 if nome in ("Operai", "Periferie") else 0
        for i, u in enumerate(("Sereno", "Preoccupato", "Arrabbiato")):
            cella(c, x + (3 + 25*i)*MM, y + 14*MM, 25*MM, 25*MM, u, i == iniziale, 8.5, colore=("Fiducia", "Economia", "Rabbia")[i])
            tinta(c, ("Fiducia", "Economia", "Rabbia")[i], .55); icona(c, FACCE[i], x + (15.5 + 25*i)*MM, y + 27*MM, 13*MM); c.set_source_rgb(0, 0, 0)
        testo(c, "Arrabbiato che peggiora: PROTESTA", x + 4*MM, y + 44.5*MM, 9, True)
        for k, s in enumerate(("Torna Preoccupato. Rabbia +1, Stabilità -1.", "Il gruppo indicato dalla freccia peggiora.")): testo(c, s, x + 4*MM, y + (49 + 4.2*k)*MM, 8)
        if nome in ("Operai", "Periferie", "Provincia"): cause = ["Immigrazione 4-6: da Sereno a Preoccupato."]
        else: cause = ["Economia 0-2: da Sereno a Preoccupato. 5-6: migliora."]
        if nome == "Imprenditori": cause.insert(0, "Immigrazione 0-2: da Sereno a Preoccupato.")
        for k, s in enumerate(cause): testo(c, s, x + 4*MM, y + (59 + 4*k)*MM, 7.5)
    s = 2*MM
    freccia(c, M + bw + s, xy[0][1] + bh/2, M + bw + gx - 2*s, xy[0][1] + bh/2)
    freccia(c, M + bw + gx - s, xy[3][1] + bh/2, M + bw + 2*s, xy[3][1] + bh/2)
    for a in (1, 2): freccia(c, xy[a][0] + bw/2, xy[a][1] + bh + s, xy[a][0] + bw/2, xy[a+1][1] - 2*s)
    for a, b in ((4, 5), (5, 0)): freccia(c, xy[a][0] + bw/2, xy[a][1] - s, xy[a][0] + bw/2, xy[b][1] + bh + 2*s)

def punteggi(c):
    titolo(c, "Punteggi", "Ogni partito usa i due indicatori con il proprio numero: Consenso e PV.")
    y = 35*MM
    testo(c, "Consenso (torna a 10 dopo ogni elezione)", M, y, 11, True); y += 2.5*MM
    for v in range(31): cella(c, M + v % 8 * W/8, y + v//8 * 22*MM, W/8, 22*MM, str(v), v == 10, 11, colore="Dipendenza" if v % 5 == 0 else None)
    y += 4*22*MM + 10*MM
    testo(c, "Punti vittoria: non si azzerano mai (oltre 59 si riparte da 0, contando 60)", M, y, 11, True); y += 2.5*MM
    for v in range(60): cella(c, M + v % 10 * W/10, y + v//10 * 19.5*MM, W/10, 19.5*MM, str(v), v == 0, 10, colore="Economia" if v % 10 == 0 else None)

def registro(c):
    titolo(c, "Registro", "Da compilare a matita nelle Conseguenze. Un foglio basta per una partita. Segnate accanto al turno chi cambia Strategia.")
    y, h = 33*MM, 8.3*MM
    cols = [30*MM] + [20*MM]*4
    for nome, turni in (("Campagna iniziale", 2), ("Prima legislatura", 4), ("Seconda legislatura", 4), ("Terza legislatura", 4)):
        testo(c, nome, M, y, 11, True)
        testo(c, "Voti già incassati", M + 118*MM, y, 9, True); y += 2.5*MM
        righe = [["Turno", "Paura", "Rabbia", "Fiducia", "Ignoranza"]] + [[str(t)] + [""]*4 for t in range(1, turni+1)] + [["Totale"] + [""]*4]
        for j, r in enumerate(righe):
            x = M
            for w, s in zip(cols, r): cella(c, x, y + j*h, w, h, s, False, 9, colore="Grigio" if j == 0 and s == "Turno" or s == "Totale" else s if j == 0 else None, forza=.25); x += w
        alt = 6*h if turni == 4 else 4*h
        for p in range(6):
            cella(c, M + (118 + 34*(p % 2))*MM, y + p//2 * alt/3, 34*MM, alt/3, "Partito:", False, 7.5)
        y += alt + 9*MM
    assert y < PH

SCHEDA = [
 ("Il turno", ["1. Evento: effetti, Reazioni, Danno.", "2. Piazza: 2 azioni a testa, una per giro. Il premier ne fa poi una terza. Mai la stessa azione due volte nel turno.",
   "3. Governo: proposta, eventuale veto, voto, attuazione.", "4. Conseguenze.",
   "Scandali: in ogni momento di Piazza e Governo. Massimo una carta giocata a testa e un'accusa subita per turno (le archiviate non contano, le infondate sì). L'ultima finestra si chiude quando tutti passano di seguito."]),
 ("Punteggi", ["Consenso: torna a 10 dopo ogni elezione.", "Voti: decidono una sola elezione.", "Punti vittoria (PV): non si azzerano mai. Vince chi ne ha di più."]),
 ("Azioni di piazza", ["Comizio: un tema +1 o -1.", "Campagna: +1 consenso.", "Raccolta fondi: +1 moneta.",
   "Fondi neri: +4 monete, peschi un segnalino Corruzione.", "Accordo estero: +3 monete, metti coperto davanti a te uno dei tuoi segnalini Esteri, di qualunque potenza. Massimo 3 coperti. Non nella terza legislatura.", "Fare lobby (2 monete): la Dipendenza da una potenza +1 o -1.",
   "Indagine (1 moneta): guardi un segnalino coperto altrui o le riforme scartate dal governo.", "Dossier (1 moneta): peschi una carta Scandalo.",
   "Contatto (3 + Fiducia - Ignoranza monete, minimo 1): peschi 2 Contatti, ne tieni uno. Massimo 3 in mano.",
   "Assistenza (3 monete): un gruppo non Sereno migliora, +1 consenso.", "Infiltrazione (1 moneta): un gruppo peggiora; se era già Arrabbiato, protesta."]),
 ("Reazioni, in ordine", ["Insabbiare, Aiutare, Cavalcare, Incolpare. Poi si applica il Danno. Gli effetti sono sulle carte."]),
 ("Governo", ["Il premier pesca 3 riforme (4 con Stabilità 7 o più) e le mostra all'alleato.", "L'alleato ha un veto per legislatura.",
   "Voto: con più sì passa. In parità è rinviata: -1 consenso a premier, alleato e chi ha votato no. Con più no è respinta: premier e alleato -1 consenso, Stabilità -1.", "Questione di fiducia (una per legislatura, prima della trattativa): il voto del premier vale doppio. Se passa, niente Manovre. Se non passa, anche in parità, il governo cade.", "Attuata: Stabilità +1, premier e alleato +1 consenso, e +1 al partito d'opposizione che ha votato sì, solo se è l'unico.",
   "Più Sabotaggi che Sostegni: fallisce, Stabilità -1, premier e alleato -1 consenso.",
   "TV di Stato: si sposta solo con la sua riforma, e la prende il premier. Resta anche dopo le elezioni. Se chi ce l'ha è al governo, protegge anche il suo compagno di coalizione.", "L'alleato lascia: perde 2 consensi, Stabilità -3.", "Stabilità 0: chi è al governo perde 3 consensi, 1 PV a ogni partito all'opposizione, elezioni a fine turno."]),
 ("Proteste", ["Un gruppo Arrabbiato che peggiora ancora protesta subito: torna Preoccupato, Rabbia +1, Stabilità -1, il gruppo successivo peggiora (e protesta, se era già Arrabbiato)."]),
 ("Accuse", ["Prima delle prove: Magistrato amico archivia, Cronista d'inchiesta riapre.", "Fondata: l'accusato perde i consensi indicati. Se è al governo, il partner perde 1 consenso e la Stabilità cala di 2 (premier) o 1 (alleato).",
   "Infondata: l'accusato +2 consensi, l'accusatore -1. Se l'accusato è al governo, Stabilità +1. Tra premier e alleato niente bonus: l'accusatore -1, Stabilità -1.",
   "Ignoranza 5 o più: un'accusa fondata toglie 1 consenso in meno. Ignoranza 1 o meno: 1 in più. Con la TV di Stato: 2 in meno, minimo 1.",
   "Strategia: mostri la carta, incassi come Voti i punti dei turni già registrati, ne peschi un'altra e ne tieni una delle due. Rende dal turno in corso.",
   "Corruzione: sommi i valori. Se fondata perdi il numero sulla carta o il totale, se più alto, e li scarti. Se infondata tornano coperti.", "Esteri: mescoli i tuoi e l'accusatore ne scopre uno a caso (due per Doppio gioco). Se fondata perdi il numero sulla carta e scarti solo quelli. Se infondata tornano coperti."]),
 ("Conseguenze, in ordine", ["1. Evento Annunciato del turno prima.", "2. Dipendenza 4 o più: Cina, Economia +1; Russia, Immigrazione +1; USA, Ignoranza +1; Israele, Paura +1 (Economia e Immigrazione solo se sotto 4, i temi solo se sotto 3).", "3. Immigrazione 4 o più: Paura +1 e Ignoranza +1. Economia 2 o meno: Rabbia +1; 5 o più: Fiducia +1. Solo se il tema è sotto 3.",
   "4. Umori: Immigrazione 4 o più, Operai, Periferie e Provincia Sereni diventano Preoccupati; 2 o meno, lo stesso per gli Imprenditori. Economia 2 o meno, lo stesso per Giovani, Imprenditori e Pensionati; 5 o più, quei tre migliorano.",
   "5. Registrare i temi. Poi i temi a 6 scendono di 2, quelli a 4 o 5 di 1.", "6. Stabilità -1, poi PV: premier 1 (2 se ha vinto da solo), alleato 1.",
   "7. Rendite: 2 monete, 3 al premier. Massimo 4 Scandali in mano.", "8. Verificare se ci sono elezioni."]),
 ("Elezioni", ["1. Si dichiarano le coalizioni in due giri, massimo 2 partiti.", "2. Si mostra la Strategia. Corruzione ed Esteri restano coperti.",
   "3. Voti: consenso + Voti già incassati + punti della Strategia.",
   "4. Ai primi tre per Voti individuali: 6, 4, 2 PV (3, 2, 1 alle prime elezioni; 9, 6, 3 alle ultime).", "5. Governa la somma più alta. Chi ha più Voti dà il premier.", "Fine partita: ogni segnalino Estero ancora coperto dà 1 PV se la Dipendenza è 4 o 5, 2 PV se è 6.", "A pari PV vince chi ha meno Corruzione, sommando i valori."]),
]

SEZIONI = {"Il turno": "\U0001F504", "Punteggi": "\U0001F3C6", "Azioni di piazza": "REAZIONE", "Reazioni, in ordine": "\U0001F4AC", "Governo": "\U0001F3DB", "Proteste": "Rabbia",
           "Accuse": "SCANDALO", "Conseguenze, in ordine": "\u23F3", "Elezioni": "MANOVRA"}

def scheda(c):
    titolo(c, "Scheda giocatore", "Riassunto: in caso di dubbio vale il regolamento.")
    lc = (W - 8*MM) / 2
    for corpo in (10, 9.5, 9, 8.5, 8):
        ops, col, y = [], 0, 34*MM
        for tit, righe in SCHEDA:
            blocco, alto = [(11.5, True, tit, 0)], corpo * 1.6
            font(c, corpo)
            for r in righe:
                for s in acapo(c, r, lc): blocco.append((corpo, False, s, alto)); alto += corpo * 1.28
                alto += 2.5
            if y + alto > PH - 10*MM: col += 1; y = 34*MM
            ops += [(d, g, s, M + col*(lc + 8*MM), y + dy) for d, g, s, dy in blocco]
            y += alto + 9
        if col <= 1: break
    else: raise SystemExit("La scheda non entra in una pagina")
    for d, g, s, x, yy in ops:
        if g:
            tinta(c, "Grigio", .15); arrotondato(c, x - 1.5*MM, yy - 4.2*MM, lc + 3*MM, 5.8*MM, 1*MM); c.fill()
            tinta(c, "Grigio"); icona(c, SEZIONI[s], x + lc - 3*MM, yy - 1.3*MM, 4.4*MM)
        else: c.set_source_rgb(0, 0, 0)
        testo(c, s, x, yy, d, g)

def pdf(nome, pagine):
    s = cairo.PDFSurface(str(QUI / nome), PW, PH); c = cairo.Context(s)
    for p in pagine: c.set_source_rgb(0, 0, 0); p(c); c.show_page()
    s.finish(); print(nome, len(pagine), "pagine")

if __name__ == "__main__":
    pdf("tabellone.pdf", [paese, societa, punteggi, registro])
    pdf("scheda-giocatore.pdf", [scheda])
