#!/usr/bin/env python3
"""Genera tabellone.pdf (3 fogli + registro) e scheda-giocatore.pdf, in A4.
Uso: python3 genera_tabellone.py"""
import cairo
from genera_carte import MM, PW, PH, QUI, font, largo, acapo, centrato

M = 12 * MM
W = PW - 2 * M

def testo(c, s, x, y, dim=9, g=False):
    font(c, dim, g); c.move_to(x, y); c.show_text(s)

def cella(c, x, y, w, h, s="", inizio=False, dim=13):
    if inizio: c.set_source_rgb(.85, .85, .85); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(.3, .3, .3); c.set_line_width(1.8 if inizio else .6); c.rectangle(x, y, w, h); c.stroke()
    c.set_source_rgb(0, 0, 0)
    if s: testo(c, s, x + 1.5*MM, y + dim * .8 + 1.5*MM, dim, True)

def titolo(c, s, nota=""):
    testo(c, s, M, 19*MM, 18, True)
    if nota:
        font(c, 8.5); assert largo(c, nota) <= W, nota
        testo(c, nota, M, 25*MM, 8.5)

def paese(c):
    titolo(c, "Il Paese", "Le caselle grigie indicano i valori iniziali. Servono 10 indicatori.")
    y = 34*MM
    sezioni = [
        ("Temi", 2, [("Paura", "Nazionalista"), ("Rabbia", "Antagonista"), ("Fiducia", "Riformista"), ("Ignoranza", "Populista")]),
        ("Condizioni (effetti nella fase 5)", 3, [("Economia", "0-2: Rabbia +1 | 5-6: Fiducia +1"), ("Immigrazione", "4-6: Paura +1")]),
        ("Dipendenza", 1, [("Cina", ""), ("Russia", ""), ("USA", "")]),
    ]
    cw, ch, et = 19.5*MM, 16.5*MM, W - 7*19.5*MM
    for nome, inizio, righe in sezioni:
        testo(c, nome, M, y, 11, True); y += 2.5*MM
        for r, nota in righe:
            testo(c, r, M, y + 7*MM, 12, True)
            for i, n in enumerate(nota.split(" | ")): testo(c, n, M, y + (11 + 3.5*i)*MM, 7.5)
            for v in range(7): cella(c, M + et + v*cw, y, cw, ch, str(v), v == inizio)
            y += ch
        y += 8*MM
    testo(c, "Stabilità del governo (5 se la stessa coppia è confermata)", M, y, 11, True); y += 2.5*MM
    for v in range(11): cella(c, M + v*W/11, y, W/11, ch, str(v), v == 6)
    testo(c, "0: il governo cade. 7 o più: il premier pesca 4 riforme.", M, y + ch + 5*MM, 8.5)
    assert y + ch + 6*MM < PH - 8*MM

def freccia(c, x1, y1, x2, y2):
    c.set_line_width(2); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1); a = 2.5*MM
    c.move_to(x2 + dx*a, y2 + dy*a); c.line_to(x2 - dy*a*.8, y2 + dx*a*.8); c.line_to(x2 + dy*a*.8, y2 - dx*a*.8); c.close_path(); c.fill()

def societa(c):
    titolo(c, "La società", "Le frecce indicano chi viene contagiato da una protesta. Il numero serve per i sorteggi con il dado.")
    bw, bh, gx, gy = 81*MM, 66*MM, W - 162*MM, 13*MM
    pos = [(0, 0), (1, 0), (1, 1), (1, 2), (0, 2), (0, 1)]
    nomi = ["Operai", "Periferie", "Giovani", "Imprenditori", "Pensionati", "Provincia"]
    xy = [(M + a*(bw + gx), 33*MM + b*(bh + gy)) for a, b in pos]
    for n, (nome, (x, y)) in enumerate(zip(nomi, xy)):
        cella(c, x, y, bw, bh)
        testo(c, f"{n+1}  {nome}", x + 4*MM, y + 9*MM, 15, True)
        iniziale = 1 if nome in ("Operai", "Periferie") else 0
        for i, u in enumerate(("Sereno", "Preoccupato", "Arrabbiato")):
            cella(c, x + (3 + 25*i)*MM, y + 14*MM, 25*MM, 25*MM, u, i == iniziale, 8.5)
        cella(c, x + 3*MM, y + 43*MM, 75*MM, 19*MM, "Segnalino Protesta", False, 8.5)
    s = 2*MM
    freccia(c, M + bw + s, xy[0][1] + bh/2, M + bw + gx - 2*s, xy[0][1] + bh/2)
    freccia(c, M + bw + gx - s, xy[3][1] + bh/2, M + bw + 2*s, xy[3][1] + bh/2)
    for a in (1, 2): freccia(c, xy[a][0] + bw/2, xy[a][1] + bh + s, xy[a][0] + bw/2, xy[a+1][1] - 2*s)
    for a, b in ((4, 5), (5, 0)): freccia(c, xy[a][0] + bw/2, xy[a][1] - s, xy[a][0] + bw/2, xy[b][1] + bh + 2*s)

def punteggi(c):
    titolo(c, "Punteggi", "Ogni partito usa due segnalini del proprio colore, uno per tracciato.")
    y = 35*MM
    testo(c, "Consenso (torna a 10 dopo ogni elezione)", M, y, 11, True); y += 2.5*MM
    for v in range(31): cella(c, M + v % 8 * W/8, y + v//8 * 22*MM, W/8, 22*MM, str(v), v == 10, 11)
    y += 4*22*MM + 10*MM
    testo(c, "Punti vittoria (oltre 59 si riparte da 0, contando 60)", M, y, 11, True); y += 2.5*MM
    for v in range(60): cella(c, M + v % 10 * W/10, y + v//10 * 19.5*MM, W/10, 19.5*MM, str(v), v == 0, 10)

def registro(c):
    titolo(c, "Registro", "Da compilare a matita nella fase 5. Un foglio basta per una partita. Segnate accanto al turno chi cambia Strategia.")
    y, h = 33*MM, 8.3*MM
    cols = [30*MM] + [20*MM]*4
    for nome, turni in (("Campagna iniziale", 2), ("Prima legislatura", 4), ("Seconda legislatura", 4), ("Terza legislatura", 4)):
        testo(c, nome, M, y, 11, True)
        testo(c, "Punti elettorali già incassati", M + 118*MM, y, 9, True); y += 2.5*MM
        righe = [["Turno", "Paura", "Rabbia", "Fiducia", "Ignoranza"]] + [[str(t)] + [""]*4 for t in range(1, turni+1)] + [["Totale"] + [""]*4]
        for j, r in enumerate(righe):
            x = M
            for w, s in zip(cols, r): cella(c, x, y + j*h, w, h, s, j == 0, 9); x += w
        alt = 6*h if turni == 4 else 4*h
        for p in range(6):
            cella(c, M + (118 + 34*(p % 2))*MM, y + p//2 * alt/3, 34*MM, alt/3, "Partito:", False, 7.5)
        y += alt + 9*MM
    assert y < PH

SCHEDA = [
 ("Il turno", ["1. Evento: effetti, Reazioni, Danno.", "2. Piazza: 2 azioni a testa, una per giro. Il premier ne fa poi una terza.",
   "3. Governo: proposta, eventuale veto, voto, attuazione.", "4. Scandali: massimo una carta a testa, il premier per ultimo. Ogni partito subisce al massimo un'accusa per turno.",
   "5. Conseguenze."]),
 ("Azioni di piazza", ["Comizio: un tema +1 o -1. Mai due volte lo stesso tema nel turno.", "Campagna: +1 consenso.", "Raccolta fondi: +2 monete.",
   "Fondi neri: +4 monete, peschi un segnalino Corruzione.", "Accordo estero: +4 monete, scegli in segreto un segnalino Estero.",
   "Indagine (1 moneta): guardi un segnalino coperto altrui o le riforme scartate dal governo.", "Dossier (1 moneta): peschi una carta Scandalo.",
   "Assistenza (2 monete): un gruppo migliora, +1 consenso.", "Infiltrazione (1 moneta): un gruppo peggiora; se era già Arrabbiato, +1 consenso."]),
 ("Reazioni, in ordine", ["Insabbiare, Aiutare, Cavalcare, Incolpare. Poi si applica il Danno. Gli effetti sono sulle carte."]),
 ("Governo", ["Il premier pesca 3 riforme (4 con Stabilità 7 o più) e le mostra all'alleato.", "L'alleato ha un veto per legislatura.",
   "Voto in parità o contrario: respinta, Stabilità -1.", "Attuata: Stabilità +1, premier e alleato +1 consenso.",
   "Più Sabotaggi che Sostegni: fallisce, Stabilità -1, premier e alleato -1 consenso.",
   "L'alleato lascia: perde 2 consensi, Stabilità -3.", "Stabilità 0: chi è al governo perde 3 consensi, elezioni a fine turno."]),
 ("Accuse", ["Fondata: l'accusato perde i consensi indicati. Se è al governo, il partner perde 1 consenso e la Stabilità cala di 2 (premier) o 1 (alleato).",
   "Infondata: l'accusato +2 consensi, l'accusatore -1. Se l'accusato è al governo, Stabilità +1.",
   "Ignoranza 5 o più: un'accusa fondata toglie 1 consenso in meno. Ignoranza 1 o meno: 1 in più.",
   "Accusa sulla Strategia: mostri la carta, incassi i punti dei turni già registrati, ne peschi un'altra e ne tieni una delle due. Rende dal turno in corso.",
   "Accusa sui segnalini: mostri tutti quelli del tipo indicato, poi li scarti."]),
 ("Conseguenze, in ordine", ["1. Evento Annunciato del turno prima.", "2. Immigrazione 4 o più: Paura +1. Economia 2 o meno: Rabbia +1; 5 o più: Fiducia +1.",
   "3. Proteste: ogni gruppo Arrabbiato con segnalino dà Rabbia +1 e Stabilità -1, contagia il successivo e torna Preoccupato. Poi segnalino agli altri Arrabbiati.",
   "4. Almeno 4 gruppi Sereni: Stabilità +1.", "5. Registrare i temi.", "6. Stabilità -1, poi PV: premier 2 (3 se ha vinto da solo), alleato 1.",
   "7. Rendite: 2 monete, 3 al premier. Massimo 4 Scandali in mano.", "8. Verificare se ci sono elezioni."]),
 ("Elezioni", ["1. Si dichiarano le coalizioni, massimo 2 partiti.", "2. Si mostrano Strategia e segnalini Esteri.",
   "3. Totale: consenso + punti già incassati + punti della Strategia + Dipendenza di ogni potenza che hai (una volta ciascuna).",
   "4. PV individuali: 6, 4, 2.", "5. Governa la somma più alta. Il totale maggiore dà il premier."]),
]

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
    for d, g, s, x, yy in ops: testo(c, s, x, yy, d, g)

def pdf(nome, pagine):
    s = cairo.PDFSurface(str(QUI / nome), PW, PH); c = cairo.Context(s)
    for p in pagine: c.set_source_rgb(0, 0, 0); p(c); c.show_page()
    s.finish(); print(nome, len(pagine), "pagine")

if __name__ == "__main__":
    pdf("tabellone.pdf", [paese, societa, punteggi, registro])
    pdf("scheda-giocatore.pdf", [scheda])
