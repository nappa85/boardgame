#!/usr/bin/env python3
"""Genera i PDF stampabili (A4, carte 63x88 mm) leggendo carte.md. Richiede pycairo e il font Noto Sans.
Uso: python3 genera_carte.py"""
import math, re
from pathlib import Path
import cairo
from simboli import SIMBOLI

QUI = Path(__file__).resolve().parent
MM = 72 / 25.4
PW, PH = 210 * MM, 297 * MM
CW, CH = 63 * MM, 88 * MM
X0, Y0 = (PW - 3 * CW) / 2, (PH - 3 * CH) / 2
T = 25 * MM                                   # lato dei segnalini
TY0 = 45 * MM
FONT = "Noto Sans"
GIOCATORI = 6

# grafica: un colore scuro e un simbolo per mazzo, leggibili anche in bianco e nero
COLORI = dict(STRATEGIA="5B3A8C", RIFORMA="1F4E8C", EVENTO="A84A0C", SCANDALO="A3182B", CONTATTO="0F6B62", REAZIONE="4A6B1E", MANOVRA="44505C",
    Corruzione="7A5A10", Esteri="1F4E8C", Paura="5B3A8C", Rabbia="A3182B", Fiducia="1F6E4A", Ignoranza="A84A0C", Economia="7A5A10", Immigrazione="0F6B62", Dipendenza="1F4E8C", TV="5B3A8C", Grigio="44505C")
ICONE = dict(STRATEGIA="\U0001F3AD", RIFORMA="\U0001F4DC", EVENTO="\u26A1", SCANDALO="\U0001F4F0", CONTATTO="\U0001F4DE", REAZIONE="\U0001F4E3", MANOVRA="\U0001F5F3",
    Corruzione="\U0001F4B0", Esteri="\U0001F310", Paura="\U0001F631", Rabbia="\U0001F525", Fiducia="\U0001F91D", Ignoranza="\U0001F648", Economia="\U0001F4C8", Immigrazione="\U0001F6A2",
    TV="\U0001F4FA", Nazionalista="\U0001F631", Antagonista="\U0001F525", Riformista="\U0001F91D", Populista="\U0001F648",
    Insabbiare="\U0001F9F9", Aiutare="\U0001F6DF", Cavalcare="\U0001F40E", Incolpare="\U0001F449", Sostegno="\U0001F44D", Neutrale="\u270B", Sabotaggio="\U0001F4A3")

GRUPPI = dict(Operai="\U0001F3ED", Periferie="\U0001F3E2", Giovani="\U0001F393", Imprenditori="\U0001F4BC", Pensionati="\U0001F475", Provincia="\U0001F33E")
PARTITI = ["1F4E8C", "A3182B", "1F6E4A", "A84A0C", "5B3A8C", "3A3A3A"]     # un colore per giocatore, più il numero
ICONE.update(GRUPPI, Stabilità="\U0001F3DB", Consenso="\U0001F4E3", PV="\U0001F3C6")
COLORI.update({f"P{i+1}": v for i, v in enumerate(PARTITI)}, Stabilità=COLORI["Grigio"], **{g: COLORI["Grigio"] for g in GRUPPI}, **{p: COLORI["Esteri"] for p in ("Cina", "Russia", "USA", "Israele")})

def tinta(c, nome, forza=1):
    """Colore pieno (1) o schiarito verso il bianco."""
    c.set_source_rgb(*(1 - forza * (1 - int(COLORI[nome][i:i+2], 16) / 255) for i in (0, 2, 4)))

def icona(c, nome, cx, cy, dim):
    """Simbolo centrato in (cx, cy), nel colore corrente. Il lato maggiore misura dim."""
    ops = [(o, [tuple(map(int, q.split(","))) for q in v.split()]) for o, v in re.findall(r"([MLCZ])([^MLCZ]*)", SIMBOLI[ICONE.get(nome, nome)])]
    punti = [q for _, v in ops for q in v]; x0, y0 = map(min, zip(*punti)); x1, y1 = map(max, zip(*punti)); s = dim / max(x1 - x0, y1 - y0)
    c.new_path()
    for o, v in ops:
        v = [z for x, y in v for z in (cx + (x - (x0 + x1) / 2) * s, cy + (y - (y0 + y1) / 2) * s)]
        dict(M=c.move_to, L=c.line_to, C=c.curve_to, Z=c.close_path)[o](*v)
    c.fill()

def arrotondato(c, x, y, w, h, r):
    c.new_path()
    for cx, cy, a in ((x + w - r, y + r, -1), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2)):
        c.arc(cx, cy, r, a * math.pi / 2, (a + 1) * math.pi / 2)
    c.close_path()

def tabelle(testo):
    """Restituisce {titolo sezione: [righe]} per ogni tabella."""
    out, titolo = {}, None
    for riga in testo.splitlines():
        if riga.startswith("#"):
            titolo = re.sub(r"\s*\(.*", "", riga.lstrip("# "))
        elif riga.startswith("|") and not riga.startswith("|---"):
            out.setdefault(titolo, []).append([c.strip() for c in riga.strip("|").split("|")])
    return {k: v[1:] for k, v in out.items()}

def carta(mazzo, tipo, titolo, blocchi, codice=""):
    return dict(mazzo=mazzo, tipo=tipo, titolo=titolo, blocchi=blocchi, codice=codice)

def carica():
    t = tabelle((QUI / "carte.md").read_text(encoding="utf-8"))
    m = {k: [] for k in ("STRATEGIA", "RIFORMA", "EVENTO", "SCANDALO", "CONTATTO", "REAZIONE", "MANOVRA")}
    for n, copie, tema in t["Strategie"]:
        m["STRATEGIA"] += [carta("STRATEGIA", "", n, [("Ogni turno maturi", f"Punti pari al livello di {tema}")])] * int(copie)
    for cod, n, eff, sab in t["Riforme"]:
        b = [("Se attuata", eff)] + ([("Se sabotata", sab)] if sab != "-" else [])
        m["RIFORMA"].append(carta("RIFORMA", "", n, b, cod))
    for cod, n, eff, danno, colpa in t["Immediati"]:
        m["EVENTO"].append(carta("EVENTO", "", n, [("Effetto sul Paese", eff),
            ("Danno", "Nessuno" if danno == "-" else danno), ("Colpa", colpa)], cod))
    for cod, n, eff in t["Annunciati"]:
        nota = "Si risolve nelle Conseguenze del turno successivo, senza Reazioni."
        if cod in ("E22", "E24", "E45", "E46"):
            nota += " Nessun effetto nella campagna iniziale."
        m["EVENTO"].append(carta("EVENTO", "ANNUNCIATO", n, [("Effetto", eff), ("Quando", nota)], cod))
    for sez, prova in (("Accuse sulla strategia", "Strategia: "), ("Accuse sui segnalini", "")):
        for n, copie, req, perde in t[sez]:
            m["SCANDALO"] += [carta("SCANDALO", "ACCUSA", n, [("Fondata se", prova + req),
                ("Se fondata", "L'accusato perde " + re.sub(r"^(\d+)", r"\1 consensi", perde)),
                ("Se infondata", "L'accusato guadagna 2 consensi, tu ne perdi 1")])] * int(copie)
    for n, copie, tipo, eff in t["Azioni e risposte"]:
        m["SCANDALO"] += [carta("SCANDALO", tipo.upper(), n, [("Effetto", eff)])] * int(copie)
    for n, copie, quando, eff, corr in t["Contatti"]:
        m["CONTATTO"] += [carta("CONTATTO", "", n, [("Quando", quando), ("Effetto", eff), ("Corruzione", corr)])] * int(copie)
    reazioni = [
        ("Insabbiare", "Ignori qualunque Danno di questo evento che colpirebbe te, al governo o all'opposizione. Se sei al governo, annulli anche il Danno alla Stabilità. Pesca un segnalino Corruzione."),
        ("Aiutare", "Paga 3 monete: +2 consensi, oppure +1 a testa se aiutate in tre o più. Se almeno uno aiuta, un gruppo colpito dall'evento migliora, una volta sola."),
        ("Cavalcare", "Da solo: +3 consensi. In due: +1 a testa. In tre o più: niente."),
        ("Incolpare", "Rivela a caso un segnalino coperto del bersaglio, del tipo indicato in Colpa. Corruzione 1 o più: perde 1 + il valore in consensi e lo scarta. Potenza nominata: ne perde 3 e lo scarta. Altrimenti, o se non ne ha: tu ne perdi 2, il bersaglio ne guadagna 1."),
    ]
    m["REAZIONE"] = [carta("REAZIONE", "", n, [("Effetto", e)]) for _ in range(GIOCATORI) for n, e in reazioni]
    manovre = [("Sostegno", "Conta a favore della riforma."), ("Neutrale", "Non conta."),
               ("Sabotaggio", "Se i Sabotaggi sono più dei Sostegni, la riforma fallisce.")]
    m["MANOVRA"] = [carta("MANOVRA", "", n, [("Attuazione", e)]) for _ in range(GIOCATORI) for n, e in manovre for _ in range(2)]
    attesi = dict(STRATEGIA=12, RIFORMA=48, EVENTO=57, SCANDALO=56, CONTATTO=24, REAZIONE=24, MANOVRA=36)
    trovati = {k: len(v) for k, v in m.items()}
    if trovati != attesi:
        print("Attenzione, conteggi diversi dalla bozza 0.22:", trovati)
    return m

def tipografia(s):
    s = re.sub(r"(\d)-(\d)", "\\1\u2013\\2", s)
    return re.sub(r" ([-+])(\d)", lambda x: "\u00a0" + ("\u2212" if x[1] == "-" else "+") + x[2], s)

def font(c, dim, grassetto=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if grassetto else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(dim)

def largo(c, s): return c.text_extents(s).x_advance

def acapo(c, s, larg):
    righe = [""]
    for p in tipografia(s).split(" "):
        prova = (righe[-1] + " " + p).strip(" ")
        if largo(c, prova) <= larg or not righe[-1]: righe[-1] = prova
        else: righe.append(p)
    assert all(largo(c, r) <= larg for r in righe), f"Parola troppo larga: {s}"
    return righe

def centrato(c, s, cx, y):
    c.move_to(cx - largo(c, s) / 2, y); c.show_text(s)

def disegna_carta(c, k, x, y):
    m, larg = 5 * MM, CW - 10 * MM
    bx, by, bw, bh = x + 2.5*MM, y + 2.5*MM, CW - 5*MM, CH - 5*MM
    tinta(c, k["mazzo"]); c.save(); arrotondato(c, bx, by, bw, bh, 3*MM); c.clip(); c.rectangle(bx, by, bw, 7.5*MM); c.fill(); c.restore()
    c.set_line_width(1); arrotondato(c, bx, by, bw, bh, 3*MM); c.stroke()
    c.set_source_rgb(1, 1, 1); icona(c, k["mazzo"], x + 7*MM, y + 6.25*MM, 12); font(c, 7.5, True)
    c.move_to(x + 10.5*MM, y + 7.2*MM); c.show_text(k["mazzo"] + (" · " + k["tipo"] if k["tipo"] else ""))
    if k["codice"]:
        c.move_to(x + CW - m - largo(c, k["codice"]), y + 7.2*MM); c.show_text(k["codice"])
    fondo = y + CH - 5*MM
    for corpo in (10, 9.5, 9, 8.5, 8, 7.5):    # riduce il testo finché entra
        ops, yy = [], y + 16*MM
        font(c, 13, True)
        for r in acapo(c, k["titolo"], larg): ops.append((13, True, r, yy)); yy += 16
        yy += 5
        for et, testo in k["blocchi"]:
            ops.append((7, True, et.upper(), yy)); yy += corpo * 1.3
            font(c, corpo)
            for r in acapo(c, testo, larg): ops.append((corpo, False, r, yy)); yy += corpo * 1.3
            yy += 6
        if max(o[3] for o in ops) <= fondo: break
    else: raise SystemExit(f"Testo troppo lungo: {k['titolo']}")
    libero = y + CH - 5*MM - max(o[3] for o in ops); lato = min(24*MM, libero - 6*MM)
    if lato > 9*MM: tinta(c, k["mazzo"], .3); icona(c, k["titolo"] if k["titolo"] in ICONE else k["mazzo"], x + CW/2, y + CH - 5*MM - libero/2 + 1*MM, lato)
    for dim, g, s, py in ops:
        if dim == 7: tinta(c, k["mazzo"])
        else: c.set_source_rgb(0, 0, 0)
        font(c, dim, g); c.move_to(x + m, py); c.show_text(s)

def dorso(c, nome, scritta, cx, cy, w, h, dim):
    """Uguale per tutto il mazzo. La cornice sta lontana dal taglio: tollera un fronte-retro poco allineato."""
    x, y = cx - w/2, cy - h/2
    tinta(c, nome, .1); arrotondato(c, x, y, w, h, w*.06); c.fill()
    tinta(c, nome); c.set_line_width(1.6); arrotondato(c, x, y, w, h, w*.06); c.stroke()
    c.set_line_width(.5); arrotondato(c, x + 1.2*MM, y + 1.2*MM, w - 2.4*MM, h - 2.4*MM, w*.05); c.stroke()
    icona(c, nome, cx, cy - h*.07, w*.5); font(c, dim, True); centrato(c, scritta, cx, cy + h*.32)

def griglia(c, x0, y0, w, h, col, rig):
    c.set_source_rgb(.55, .55, .55); c.set_line_width(.4)
    for i in range(col + 1): c.move_to(x0 + i*w, y0 - 4*MM); c.line_to(x0 + i*w, y0 + rig*h + 4*MM)
    for j in range(rig + 1): c.move_to(x0 - 4*MM, y0 + j*h); c.line_to(x0 + col*w + 4*MM, y0 + j*h)
    c.stroke(); c.set_source_rgb(0, 0, 0)

# un foglio per tipo; in quello degli Esteri ogni riga è la dotazione di un giocatore
SEGNALINI = [("Corruzione", [str(v) for v, n in ((0, 6), (1, 8), (2, 6), (3, 4)) for _ in range(n)]),
             ("Esteri", [p for _ in range(GIOCATORI) for p in ("Cina", "Russia", "USA", "Israele") for _ in range(2)])]

def segnalino_tv(c, taglio=True):
    """Uno solo, più grande, uguale sulle due facce: sta sempre scoperto. È centrato, quindi fronte e retro combaciano."""
    l = 40*MM; x, y = (PW - l) / 2, TY0 + 4*T + 20*MM
    if taglio: griglia(c, x, y, l, l, 1, 1)
    dorso(c, "TV", "TV DI STATO", PW / 2, y + l/2, l - 5*MM, l - 5*MM, 11)

def moneta(c, v, cx, cy):
    r = 8.5*MM; c.new_path(); tinta(c, "Economia", .12 if v == 1 else .45); c.arc(cx, cy, r, 0, 2*math.pi); c.fill()
    tinta(c, "Economia"); c.set_line_width(1.4); c.arc(cx, cy, r, 0, 2*math.pi); c.stroke()
    c.set_line_width(.5); c.arc(cx, cy, r - 1.1*MM, 0, 2*math.pi); c.stroke()
    c.set_source_rgb(0, 0, 0); font(c, 22, True); centrato(c, str(v), cx, cy + 2*MM)
    font(c, 5); centrato(c, "moneta" if v == 1 else "monete", cx, cy + 5*MM)

def indicatore(c, k, cx, cy):
    """k: nome di un tracciato o di un gruppo, oppure (numero del giocatore, tracciato)."""
    l = 11.5*MM; giocatore = isinstance(k, tuple); nome = k[1] if giocatore else k
    tinta(c, f"P{k[0]}" if giocatore else nome); arrotondato(c, cx - l/2, cy - l/2, l, l, 2*MM); c.fill(); c.set_source_rgb(1, 1, 1)
    if giocatore: font(c, 15, True); centrato(c, str(k[0]), cx - 2.6*MM, cy + 1.4*MM); icona(c, nome, cx + 2.4*MM, cy - .6*MM, 5*MM)
    else: icona(c, nome if nome in ICONE else "Esteri", cx, cy - 1.2*MM, 6*MM)
    font(c, 4.8, True); font(c, min(4.8, 4.8 * (l - 1.4*MM) / largo(c, nome)), True); centrato(c, nome, cx, cy + 4.4*MM)

def monete_e_indicatori(c, retro=False):
    """Pezzi uguali sulle due facce. Il retro ha le righe a rovescio, così ogni pezzo combacia con il suo fronte."""
    l, y = 20*MM, 22*MM
    gruppi = [("Monete: 45 da 1 e 18 da 5", l, 9, [1]*45 + [5]*18, moneta),
              ("Il Paese: un indicatore per tracciato", 14*MM, 11, ["Paura", "Rabbia", "Fiducia", "Ignoranza", "Economia", "Immigrazione", "Cina", "Russia", "USA", "Israele", "Stabilità"], indicatore),
              ("La società: un indicatore per gruppo", 14*MM, 6, list(GRUPPI), indicatore),
              ("Punteggi: due indicatori per giocatore", 14*MM, 12, [(i + 1, t) for i in range(GIOCATORI) for t in ("Consenso", "PV")], indicatore)]
    for scritta, l, col, pezzi, disegna in gruppi:
        rig = len(pezzi) // col; x = (PW - col*l) / 2
        if not retro:
            c.set_source_rgb(0, 0, 0); font(c, 9); centrato(c, scritta, PW/2, y - 5*MM); griglia(c, x, y, l, l, col, rig)
        for n, k in enumerate(pezzi):
            j = col - 1 - n % col if retro else n % col
            disegna(c, k, x + (j + .5)*l, y + (n // col + .5)*l)
        y += rig*l + 14*MM
    assert y - 14*MM < PH - 8*MM

def genera(nome, retro, mazzi=None, segnalini=True):
    s = cairo.PDFSurface(str(QUI / nome), PW, PH); c = cairo.Context(s); pagine = 0
    for mazzo, carte in (mazzi or carica()).items():
        for i in range(0, len(carte), 9):
            gruppo = carte[i:i+9]
            griglia(c, X0, Y0, CW, CH, 3, 3)
            for n, k in enumerate(gruppo): disegna_carta(c, k, X0 + n % 3 * CW, Y0 + n // 3 * CH)
            c.show_page(); pagine += 1
            if retro:
                for n in range(9): dorso(c, mazzo, mazzo, X0 + (n % 3 + .5) * CW, Y0 + (n // 3 + .5) * CH, CW - 9*MM, CH - 9*MM, 15)
                c.show_page(); pagine += 1
    if not segnalini:
        s.finish(); print(f"{nome}: {pagine} pagine"); return
    for tipo, valori in SEGNALINI:
        col, l = (8, 23*MM) if tipo == "Esteri" else (6, T); tx = (PW - col * l) / 2
        c.set_source_rgb(0, 0, 0)
        if tipo == "Esteri": font(c, 9); centrato(c, "Una riga per ogni giocatore: 2 Cina, 2 Russia, 2 USA, 2 Israele.", PW / 2, TY0 - 8*MM)
        griglia(c, tx, TY0, l, l, col, len(valori) // col)
        for n, v in enumerate(valori):
            cx, cy = tx + (n % col + .5) * l, TY0 + (n // col + .5) * l
            tinta(c, tipo); c.set_line_width(1); arrotondato(c, cx - l/2 + 2*MM, cy - l/2 + 2*MM, l - 4*MM, l - 4*MM, 2*MM); c.stroke()
            icona(c, tipo, cx, cy - 4.5*MM, 6.5*MM); font(c, 6); centrato(c, "Corruzione" if v.isdigit() else "Estero", cx, cy + l/2 - 3.5*MM)
            c.set_source_rgb(0, 0, 0); font(c, 21 if v.isdigit() else 13, True); centrato(c, v, cx, cy + 5*MM)
        if tipo == "Corruzione": segnalino_tv(c)
        c.show_page(); pagine += 1
        if retro:
            for n in range(len(valori)): dorso(c, tipo, tipo.upper(), tx + (n % col + .5) * l, TY0 + (n // col + .5) * l, l - 5*MM, l - 5*MM, 6.5)
            if tipo == "Corruzione": segnalino_tv(c, False)
            c.show_page(); pagine += 1
    for r in (False, True)[:1 + retro]: monete_e_indicatori(c, r); c.show_page(); pagine += 1
    s.finish(); print(f"{nome}: {pagine} pagine")

if __name__ == "__main__":
    genera("carte-solo-fronte.pdf", False)
    genera("carte-fronte-retro.pdf", True)
