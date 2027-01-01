#!/usr/bin/env python3
"""Genera tabellone.pdf (3 fogli + registro), scheda-giocatore.pdf e schema-turno.pdf (turno ed elezioni), in A4.
Uso: python3 genera_tabellone.py"""
import math
import cairo
from genera_carte import MM, PW, PH, QUI, font, largo, acapo, centrato, tinta, icona, arrotondato, ICONE, GRUPPI, COLORI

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

# --- schema del turno: un percorso da seguire con una moneta
def dentro(c, s, x, y, larg, dim=8.5, g=False):
    """Testo su una riga, con controllo che non esca dallo spazio previsto."""
    font(c, dim, g); assert largo(c, s) <= larg + .5, (s, largo(c, s) / MM, larg / MM)
    testo(c, s, x, y, dim, g)

def riquadro(c, x, y, w, h, colore, forza=.12, bordo=.8):
    tinta(c, colore, forza); arrotondato(c, x, y, w, h, 1.5*MM); c.fill()
    tinta(c, colore); c.set_line_width(bordo); arrotondato(c, x, y, w, h, 1.5*MM); c.stroke(); c.set_source_rgb(0, 0, 0)

def scatola(c, x, y, w, h, colore, tit, righe=(), forza=.12, dim=8):
    riquadro(c, x, y, w, h, colore, forza)
    dentro(c, tit, x + 2*MM, y + 4.6*MM, w - 3*MM, 9, True)
    for i, r in enumerate(righe): dentro(c, r, x + 2*MM, y + (8.6 + 3.7*i)*MM, w - 3*MM, dim)
    assert y + (8.6 + 3.7*(len(righe) - 1))*MM <= y + h or not righe, tit

def casella(c, n, x, y, colore):
    """Casella numerata su cui appoggiare la moneta che segna il passo."""
    c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(x, y, 5*MM, 0, 7); c.fill_preserve(); tinta(c, colore); c.set_line_width(1.6); c.stroke()
    font(c, 13, True); centrato(c, str(n), x, y + 1.7*MM); c.set_source_rgb(0, 0, 0)

def fascia(c, y, h, colore, simbolo, nome):
    """Una fase: etichetta verticale a sinistra, sfondo chiaro. Restituisce la x del contenuto."""
    riquadro(c, M, y, W, h, colore, .06)
    tinta(c, colore); arrotondato(c, M, y, 11*MM, h, 1.5*MM); c.fill(); c.set_source_rgb(1, 1, 1)
    icona(c, simbolo, M + 5.5*MM, y + 6*MM, 7*MM)
    c.save(); c.translate(M + 7.2*MM, y + h - 3*MM); c.rotate(-math.pi/2); dim = 12.5
    while font(c, dim, True) or largo(c, nome) > h - 14*MM: dim -= .5
    dentro(c, nome, 0, 0, h - 14*MM, dim, True); c.restore()
    c.set_source_rgb(0, 0, 0); return M + 14*MM

def gettone(c, x, y, nome, scritta, segno=None):
    """Simbolo, scritta e (facoltativo) effetto in grassetto. Restituisce la x finale."""
    tinta(c, nome if nome in COLORI else "Grigio"); icona(c, nome, x + 2.2*MM, y - 1.1*MM, 4.2*MM); x += 5.2*MM
    for s, g in ((scritta, False), (segno, True)):
        if s: testo(c, s, x, y, 8.5, g); x += largo(c, s) + 1.2*MM
    c.set_source_rgb(0, 0, 0); return x + 1.5*MM

def frecciolina(c, x, y):
    c.set_source_rgb(0, 0, 0); freccia(c, x, y, x + 2*MM, y); return x + 6*MM

def turno(c):
    titolo(c, "Il turno, passo per passo", "Una moneta segna il turno qui sotto, un'altra avanza di casella in casella nelle Conseguenze. Nella campagna si salta il Governo.")
    # calendario
    y, x, cw = 28*MM, M, 10.2*MM
    for nome, n in (("Campagna", 2), ("1ª legislatura", 4), ("2ª legislatura", 4), ("3ª legislatura", 4)):
        testo(c, nome, x, y + 2.5*MM, 8, True)
        for t in range(n): cella(c, x + t*cw, y + 4*MM, cw, 8*MM, colore="Grigio", forza=.1); font(c, 11, True); centrato(c, str(t + 1), x + (t + .5)*cw, y + 9.5*MM)
        x += n*cw; tinta(c, "MANOVRA"); icona(c, "MANOVRA", x + 4.3*MM, y + 8*MM, 6*MM); c.set_source_rgb(0, 0, 0); x += 10.4*MM
    assert x <= M + W + 2*MM, (x - M - W) / MM
    # 1 evento
    y = 43*MM; h = 27*MM; x = fascia(c, y, h, "EVENTO", "EVENTO", "Evento")
    w = (W - 16*MM - 3*5*MM) / 4
    for i, (t, r) in enumerate((("Pesca", ("Annunciato? Da parte", "scoperto: vale al turno", "dopo. Pescane un altro.")), ("Effetti", ("Applicali al Paese.", "Poi stabilite chi è il", "bersaglio del Danno.")),
            ("Reazioni", ("Coperte, poi insieme:", "Insabbiare, Aiutare,", "Cavalcare, Incolpare.")), ("Danno", ("Al bersaglio, se non", "ha insabbiato. In parità,", "a tutti i pari merito.")))):
        bx = x + i*(w + 5*MM); scatola(c, bx, y + 3*MM, w, h - 6*MM, "EVENTO", t, r)
        if i < 3: freccia(c, bx + w + .6*MM, y + h/2, bx + w + 2*MM, y + h/2)
    # 2 piazza
    y += h + 2*MM; h = 23*MM; x = fascia(c, y, h, "REAZIONE", "REAZIONE", "Piazza")
    for i, (t, r) in enumerate((("1° giro", ("Un'azione a testa,", "dal primo giocatore.")), ("2° giro", ("Un'altra azione", "a testa.")), ("Premier", ("Da solo, una", "terza azione.")), ("Mai due volte", ("la stessa azione", "nello stesso turno.")))):
        bx = x + i*(w + 5*MM); scatola(c, bx, y + 3*MM, w, 14*MM, "REAZIONE" if i < 3 else "Rabbia", t, r)
        if i < 2: freccia(c, bx + w + .6*MM, y + 10*MM, bx + w + 2*MM, y + 10*MM)
    dentro(c, "Da qui alla fine del Governo: Scandali (uno giocato e un'accusa subita a testa) e Contatti, in ogni momento.", x, y + 20.8*MM, W - 16*MM, 8)
    # 3 governo
    y += h + 2*MM; h = 62*MM; x = fascia(c, y, h, "RIFORMA", "RIFORMA", "Governo")
    for i, (t, r) in enumerate((("Alleato", ("Resta o lascia?", "Lascia: -2 consensi,", "Stabilità -3.")), ("Proposta", ("Pesca 3 riforme (4 con", "Stabilità 7+), mostrale", "all'alleato, proponi 1.")),
            ("Veto?", ("Dell'alleato, una volta", "per legislatura: se ne", "propone un'altra.")), ("Fiducia?", ("Una per legislatura. Voto", "del premier doppio. Se", "non passa: governo giù.")))):
        bx = x + i*(w + 5*MM); scatola(c, bx, y + 3*MM, w, 18.5*MM, "RIFORMA", t, r, dim=7.6)
        if i < 3: freccia(c, bx + w + .6*MM, y + 12*MM, bx + w + 2*MM, y + 12*MM)
    tinta(c, "RIFORMA"); font(c, 9.5, True); centrato(c, "VOTO PALESE, tutti insieme", x + (W - 16*MM)/2, y + 26*MM); c.set_source_rgb(0, 0, 0)
    w3 = (W - 16*MM - 6*MM) / 3
    for i, (t, r, k) in enumerate((("Più sì: Manovre", ("Una a testa, coperta. Con la", "fiducia niente Manovre: attuata."), "Fiducia"), ("Parità: rinviata", ("-1 consenso a premier, alleato", "e a chi ha votato no."), "Economia"), ("Più no: respinta", ("-1 consenso a premier e alleato,", "Stabilità -1."), "Rabbia"))):
        scatola(c, x + i*(w3 + 3*MM), y + 28*MM, w3, 14*MM, k, t, r, dim=7.8)
    freccia(c, x + 8*MM, y + 42.6*MM, x + 8*MM, y + 43.2*MM)
    w2 = (W - 16*MM - 3*MM) / 2
    scatola(c, x, y + 46*MM, w2, 9.8*MM, "Fiducia", "Attuata: Stabilità +1, premier e alleato +1", ("+1 anche all'unico partito d'opposizione che ha votato sì.",), dim=7.8)
    scatola(c, x + w2 + 3*MM, y + 46*MM, w2, 9.8*MM, "Rabbia", "Più Sabotaggi che Sostegni: fallita", ("Stabilità -1, premier e alleato -1 consenso.",), dim=7.8)
    dentro(c, "Ultima finestra: ancora Scandali o Contatti? Si chiude quando tutti passano di seguito.", x, y + 59.6*MM, W - 16*MM, 8, True)
    # 4 conseguenze
    y += h + 2*MM; h = PH - 7*MM - y; x = fascia(c, y, h, "Grigio", "\u23F3", "Conseguenze (fine turno)")
    alt = [9, 12.5, 12.5, 25, 20, 12.5, 9, 9]; gap = (h - sum(alt)*MM) / 9; assert gap > .4*MM, gap / MM
    yy = y + gap; cx, tx = x + 5*MM, x + 13*MM; larg = M + W - 3*MM - tx; centri = []
    def passo(n, tit, colore="Grigio", forza=0):
        nonlocal yy
        a = alt[n-1]*MM; y0 = yy; centri.append(y0 + a/2)
        if forza: riquadro(c, tx - 2*MM, y0, larg + 3*MM, a, colore, forza, 1.6)
        dentro(c, tit, tx, y0 + 4.6*MM, larg, 9.5, True); yy += a + gap; return y0
    def fila(y0, pezzi):
        px = tx
        for p in pezzi: px = frecciolina(c, px, y0 - 1.1*MM) if p == ">" else gettone(c, px, y0, *p)
        assert px <= M + W, (pezzi, (px - M - W) / MM)
    def coppia(y0, a, b):     # due regole sulla stessa riga, incolonnate
        for px, pezzi in ((tx, a), (tx + 82*MM, b)):
            for p in pezzi: px = frecciolina(c, px, y0 - 1.1*MM) if p == ">" else gettone(c, px, y0, *p)
            assert px <= (tx + 82*MM if pezzi is a else M + W), (pezzi, px / MM)
    y0 = passo(1, "Evento Annunciato"); dentro(c, "Se ce n'è uno dal turno prima, risolvetelo ora.", tx + 40*MM, y0 + 4.6*MM, larg - 40*MM)
    y0 = passo(2, "Potenze con Dipendenza 4 o più")
    dentro(c, "Economia e Immigrazione solo se sotto 4, i temi solo se sotto 3.", tx + 62*MM, y0 + 4.6*MM, larg - 62*MM, 7.8)
    px = tx
    for pot, e in (("Cina", "Economia"), ("Russia", "Immigrazione"), ("USA", "Ignoranza"), ("Israele", "Paura")):
        testo(c, pot, px, y0 + 10.4*MM, 8.5); px = gettone(c, frecciolina(c, px + largo(c, pot) + .6*MM, y0 + 9.3*MM), y0 + 10.4*MM, e, {"Immigrazione": "Immigr."}.get(e, e), "+1")
    assert px <= M + W, (px - M - W) / MM
    y0 = passo(3, "Condizioni"); dentro(c, "Ogni +1 solo se quel tema è sotto 3.", tx + 62*MM, y0 + 4.6*MM, larg - 62*MM, 7.8)
    fila(y0 + 10.4*MM, [("Immigrazione", "4-6"), ">", ("Paura", "Paura", "+1"), ("Ignoranza", "Ignoranza", "+1")])
    px = tx + 71*MM
    for a, b in (("0-2", "Rabbia"), ("5-6", "Fiducia")):
        px = gettone(c, frecciolina(c, gettone(c, px, y0 + 10.4*MM, "Economia", a), y0 + 9.3*MM), y0 + 10.4*MM, b, b, "+1") + 3*MM
    assert px <= M + W, (px - M - W) / MM
    y0 = passo(4, "Umori"); dentro(c, "Da Sereno a Preoccupato. Mai oltre: niente proteste da qui.", tx + 62*MM, y0 + 4.6*MM, larg - 62*MM, 7.8)
    G3 = [("Giovani", "Giovani"), ("Imprenditori", "Imprenditori"), ("Pensionati", "Pensionati")]
    for k, (cond, val, gr, su) in enumerate((("Immigrazione", "4-6", [("Operai", "Operai"), ("Periferie", "Periferie"), ("Provincia", "Provincia")], 0), ("Immigrazione", "0-2", [("Imprenditori", "Imprenditori")], 0), ("Economia", "0-2", G3, 0), ("Economia", "5-6", G3, 1))):
        yk = y0 + (9.8 + 4.7*k)*MM; gettone(c, tx, yk, cond, f"{cond} {val}"); px = frecciolina(c, tx + 36*MM, yk - 1.1*MM)
        tinta(c, "Fiducia" if su else "Economia"); icona(c, FACCE[0] if su else FACCE[1], px + 2*MM, yk - 1.1*MM, 3.8*MM); px += 5.5*MM
        for p in gr: px = gettone(c, px, yk, *p)
        if su: testo(c, "migliorano", px, yk, 8.5, True); px += largo(c, "migliorano")
        assert px <= M + W - 1*MM, px
    y0 = passo(5, "I TEMI CALANO, a ogni turno: prima segnateli sul registro, poi abbassateli", "Rabbia", .12)
    px = tx
    for t in ("Paura", "Rabbia", "Fiducia", "Ignoranza"): tinta(c, t); icona(c, t, px + 4*MM, y0 + 12*MM, 7.5*MM); px += 10.5*MM
    px += 4*MM
    for a, b in ((6, 4), (5, 4), (4, 3)):
        for v, q in ((a, px), (b, px + 16*MM)): c.set_source_rgb(1, 1, 1); c.rectangle(q, y0 + 7.5*MM, 9*MM, 9*MM); c.fill(); cella(c, q, y0 + 7.5*MM, 9*MM, 9*MM); font(c, 14, True); centrato(c, str(v), q + 4.5*MM, y0 + 13.8*MM)
        freccia(c, px + 10*MM, y0 + 12*MM, px + 12.5*MM, y0 + 12*MM); px += 31*MM
    dentro(c, "Da 0 a 3: fermi.", tx, y0 + 18.7*MM, larg, 7.8)
    y0 = passo(6, "Stabilità -1, poi i PV"); testo(c, "Governo in carica: premier 1 PV (2 se ha vinto da solo), alleato 1.", tx, y0 + 8.6*MM, 8); dentro(c, "Governo caduto in questo turno: 1 PV a ogni partito all'opposizione, niente al governo.", tx, y0 + 12*MM, larg, 8)
    y0 = passo(7, "Rendite"); dentro(c, "2 monete a testa, 3 al premier. Massimo 4 Scandali in mano.", tx + 40*MM, y0 + 4.6*MM, larg - 40*MM)
    y0 = passo(8, "Elezioni?"); dentro(c, "Ultimo turno, o governo caduto: schema Elezioni. Altrimenti, nuovo turno.", tx + 40*MM, y0 + 4.6*MM, larg - 40*MM)
    tinta(c, "Grigio"); c.set_line_width(1.6); c.move_to(cx, centri[0]); c.line_to(cx, centri[-1]); c.stroke()
    for n, yc in enumerate(centri): casella(c, n + 1, cx, yc, "Rabbia" if n == 4 else "Grigio")

def elezioni(c):
    titolo(c, "Le elezioni, passo per passo", "Dopo il 2° turno della campagna, il 4° di ogni legislatura, o quando il governo cade.")
    y = 30*MM
    def blocco(nome, colore, simbolo, passi, alt):
        nonlocal y
        h = (sum(alt) + 4)*MM; x = fascia(c, y, h, colore, simbolo, nome); cx, tx = x + 5*MM, x + 13*MM; yy = y + 2*MM; centri = []
        for (tit, righe), a in zip(passi, alt):
            dentro(c, tit, tx, yy + 5*MM, M + W - 3*MM - tx, 10.5, True)
            for i, r in enumerate(righe): dentro(c, r, tx, yy + (9.6 + 4.2*i)*MM, M + W - 3*MM - tx, 9)
            centri.append(yy + a*MM/2); yy += a*MM
        tinta(c, colore); c.set_line_width(1.6); c.move_to(cx, centri[0]); c.line_to(cx, centri[-1]); c.stroke()
        for n, yc in enumerate(centri): casella(c, n + 1, cx, yc, colore)
        y0 = y; y += h + 4*MM; return y0, tx
    y0, tx = blocco("Elezioni", "Dipendenza", "MANOVRA", [
        ("Coalizioni, massimo 2 partiti", ("Trattativa di 3 minuti, poi due giri di scelte segrete rivelate insieme: vale chi si è scelto a vicenda.", "Alle ultime elezioni si salta: niente coalizioni.")),
        ("Tutti mostrano la Strategia", ("I segnalini Corruzione ed Esteri restano coperti.",)),
        ("Contate i Voti di ciascuno", ()),
        ("Classifica per Voti individuali: PV solo ai primi tre", ("I Voti non diventano PV: servono solo a fare la classifica e a scegliere il governo.",)),
        ("Nasce il governo", ("Somma di Voti più alta, coalizione o partito solo. Dei due, chi ha più Voti è il premier.", "In ogni parità: più consenso, poi più monete, poi sorteggio. Alle ultime elezioni: passate a «Fine».")),
    ], [17, 13, 24, 40, 17])
    # somma dei voti
    yv = y0 + 2*MM + 30*MM; w = 41*MM
    for i, (t, r, k) in enumerate((("Consenso", "dal tabellone", "Dipendenza"), ("Voti incassati", "strategie già mostrate", "Economia"), ("Strategia", "somma del suo tema sul registro", "Paura"))):
        bx = tx + i*(w + 8*MM) ; ww = w if i < 2 else 52*MM
        scatola(c, bx, yv + 8*MM, ww, 12*MM, k, t, (r,))
        if i < 2: font(c, 16, True); centrato(c, "+", bx + w + 4*MM, yv + 16*MM)
    # podio
    yp = y0 + 2*MM + 54*MM + 12*MM
    for j, r in enumerate((("", "1°", "2°", "3°", "dal 4°"), ("Prime elezioni", "3", "2", "1", "0"), ("Dopo 1ª e 2ª legislatura", "6", "4", "2", "0"), ("Ultime elezioni", "9", "6", "3", "0"))):
        px = tx
        for i, s in enumerate(r):
            ww = 50*MM if i == 0 else 22*MM
            if i or j: cella(c, px, yp + j*6.4*MM, ww, 6.4*MM, colore="Grigio" if j == 0 else "Economia" if i == 1 else None); font(c, 10, i > 0); centrato(c, s, px + ww/2, yp + (j*6.4 + 4.5)*MM)
            px += ww
    blocco("Si riparte", "Fiducia", "\U0001F504", [
        ("Consenso di tutti a 10, Voti a 0", ()), ("Registro: nuova tabella", ()), ("Tutti riprendono le 6 Manovre", ()),
        ("Strategie: rimescolatele, pescatene 2, tenetene 1", ("Se sono uguali potete mostrarle e ripescare.",)),
        ("Stabilità a 6", ("A 5 se governa la stessa coppia di prima, anche a ruoli invertiti. Il premier è il primo giocatore.",)),
    ], [11, 11, 11, 13, 13])
    riquadro(c, M, y - 1*MM, W, 13*MM, "Grigio", .1); dentro(c, "Non toccate:", M + 3*MM, y + 4*MM, W, 9.5, True)
    dentro(c, "PV, monete, Corruzione, accordi Esteri, Scandali e Contatti in mano, TV di Stato, temi, condizioni, Dipendenza e umori.", M + 3*MM, y + 8.8*MM, W - 5*MM, 8.3); y += 16*MM
    h = 30*MM; x = fascia(c, y, h, "Economia", "\U0001F3C6", "Fine")
    for i, (r, g) in enumerate((("Dopo le ultime elezioni", True), ("1. Assegnate i PV delle elezioni.", False), ("2. Mostrate gli accordi Esteri coperti. Ognuno vale 1 PV se la Dipendenza è 4 o 5, 2 PV se è 6, altrimenti niente.", False),
            ("3. Vince chi ha più PV. In parità: meno Corruzione, poi il piazzamento alle ultime elezioni.", False))): dentro(c, r, x, y + (6.5 + 6*i)*MM, W - 16*MM, 10.5 if g else 8.6, g)
    y += h + 3*MM; h = 19*MM; riquadro(c, M, y, W, h, "Dipendenza", .08); dentro(c, "Gli altri PV, fuori dalle elezioni", M + 3*MM, y + 5*MM, W, 9.5, True)
    for i, r in enumerate(("A ogni turno di governo: premier 1 (2 se ha vinto da solo), alleato 1.", "Quando il governo cade: 1 a ogni partito all'opposizione, tranne l'alleato che se n'è andato in quel turno.")): dentro(c, r, M + 3*MM, y + (10 + 5*i)*MM, W - 5*MM, 8.6)
    assert y + h <= PH - 7*MM, (y + h - PH) / MM

def pdf(nome, pagine):
    s = cairo.PDFSurface(str(QUI / nome), PW, PH); c = cairo.Context(s)
    for p in pagine: c.set_source_rgb(0, 0, 0); p(c); c.show_page()
    s.finish(); print(nome, len(pagine), "pagine")

if __name__ == "__main__":
    pdf("tabellone.pdf", [paese, societa, punteggi, registro])
    pdf("scheda-giocatore.pdf", [scheda])
    pdf("schema-turno.pdf", [turno, elezioni])
