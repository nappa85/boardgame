#!/usr/bin/env python3
"""Genera i PDF stampabili (A4, carte 63x88 mm) leggendo carte.md. Richiede pycairo.
Uso: python3 genera_carte.py"""
import re
from pathlib import Path
import cairo

QUI = Path(__file__).resolve().parent
MM = 72 / 25.4
PW, PH = 210 * MM, 297 * MM
CW, CH = 63 * MM, 88 * MM
X0, Y0 = (PW - 3 * CW) / 2, (PH - 3 * CH) / 2
T = 25 * MM                                   # lato dei segnalini
TX0, TY0 = (PW - 6 * T) / 2, 45 * MM
FONT = "Noto Sans"
GIOCATORI = 6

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
    m = {k: [] for k in ("STRATEGIA", "RIFORMA", "EVENTO", "SCANDALO", "REAZIONE", "MANOVRA")}
    for n, copie, tema in t["Strategie"]:
        m["STRATEGIA"] += [carta("STRATEGIA", "", n, [("Ogni turno maturi", f"Punti pari al livello di {tema}")])] * int(copie)
    for cod, n, eff, sab in t["Riforme"]:
        b = [("Se attuata", eff)] + ([("Se sabotata", sab)] if sab != "-" else [])
        m["RIFORMA"].append(carta("RIFORMA", "", n, b, cod))
    for cod, n, eff, danno, colpa in t["Immediati"]:
        m["EVENTO"].append(carta("EVENTO", "", n, [("Effetto sul Paese", eff),
            ("Danno", "Nessuno" if danno == "-" else danno), ("Colpa", colpa)], cod))
    for cod, n, eff in t["Annunciati"]:
        nota = "Si risolve nella fase 5 del turno successivo, senza Reazioni."
        if cod in ("E22", "E24", "E45", "E46"):
            nota += " Nessun effetto nella campagna iniziale."
        m["EVENTO"].append(carta("EVENTO", "ANNUNCIATO", n, [("Effetto", eff), ("Quando", nota)], cod))
    for sez, prova in (("Accuse sulla strategia", "Strategia: "), ("Accuse sui segnalini", "")):
        for n, copie, req, perde in t[sez]:
            m["SCANDALO"] += [carta("SCANDALO", "ACCUSA", n, [("Fondata se", prova + req),
                ("Se fondata", f"L'accusato perde {perde} consensi"),
                ("Se infondata", "L'accusato guadagna 2 consensi, tu ne perdi 1")])] * int(copie)
    for n, copie, tipo, eff in t["Azioni e risposte"]:
        m["SCANDALO"] += [carta("SCANDALO", tipo.upper(), n, [("Effetto", eff)])] * int(copie)
    reazioni = [
        ("Insabbiare", "Ignori il Danno al tuo partito. Se sei al governo, annulli anche il Danno alla Stabilità. Pesca un segnalino Corruzione."),
        ("Aiutare", "Paga 2 monete: +2 consensi. Se almeno uno aiuta, un gruppo colpito migliora. Se aiutano in due o più, Fiducia +1."),
        ("Cavalcare", "Da solo: +3 consensi. In due: +1 a testa. In tre o più: niente."),
        ("Incolpare", "Rivela a caso un segnalino del bersaglio, del tipo indicato in Colpa, e scartalo. Se è Corruzione 1 o più, o la potenza nominata: il bersaglio perde 2 consensi. Altrimenti, o se non ne ha: tu ne perdi 2, lui ne guadagna 1."),
    ]
    m["REAZIONE"] = [carta("REAZIONE", "", n, [("Effetto", e)]) for _ in range(GIOCATORI) for n, e in reazioni]
    manovre = [("Sostegno", "Conta a favore della riforma."), ("Neutrale", "Non conta."),
               ("Sabotaggio", "Se i Sabotaggi superano i Sostegni, la riforma fallisce.")]
    m["MANOVRA"] = [carta("MANOVRA", "", n, [("Attuazione", e)]) for _ in range(GIOCATORI) for n, e in manovre for _ in range(2)]
    attesi = dict(STRATEGIA=12, RIFORMA=48, EVENTO=48, SCANDALO=54, REAZIONE=24, MANOVRA=36)
    trovati = {k: len(v) for k, v in m.items()}
    if trovati != attesi:
        print("Attenzione, conteggi diversi dalla bozza 0.2:", trovati)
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
    c.set_source_rgb(.88, .88, .88); c.rectangle(x + 3*MM, y + 3*MM, CW - 6*MM, 6.5*MM); c.fill()
    c.set_source_rgb(0, 0, 0); font(c, 7.5, True)
    c.move_to(x + m, y + 7.4*MM); c.show_text(k["mazzo"] + (" · " + k["tipo"] if k["tipo"] else ""))
    if k["codice"]:
        c.move_to(x + CW - m - largo(c, k["codice"]), y + 7.4*MM); c.show_text(k["codice"])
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
    for dim, g, s, py in ops:
        font(c, dim, g); c.move_to(x + m, py); c.show_text(s)

def griglia(c, x0, y0, w, h, col, rig):
    c.set_source_rgb(.55, .55, .55); c.set_line_width(.4)
    for i in range(col + 1): c.move_to(x0 + i*w, y0 - 4*MM); c.line_to(x0 + i*w, y0 + rig*h + 4*MM)
    for j in range(rig + 1): c.move_to(x0 - 4*MM, y0 + j*h); c.line_to(x0 + col*w + 4*MM, y0 + j*h)
    c.stroke(); c.set_source_rgb(0, 0, 0)

SEGNALINI = [str(v) for v, n in ((0, 6), (1, 8), (2, 6), (3, 4)) for _ in range(n)] + \
            [p for p in ("Cina", "Russia", "USA") for _ in range(4)]

def genera(nome, retro):
    s = cairo.PDFSurface(str(QUI / nome), PW, PH); c = cairo.Context(s); pagine = 0
    for mazzo, carte in carica().items():
        for i in range(0, len(carte), 9):
            gruppo = carte[i:i+9]
            griglia(c, X0, Y0, CW, CH, 3, 3)
            for n, k in enumerate(gruppo): disegna_carta(c, k, X0 + n % 3 * CW, Y0 + n // 3 * CH)
            c.show_page(); pagine += 1
            if retro:
                c.set_source_rgb(0, 0, 0); font(c, 15, True)
                for n in range(9): centrato(c, mazzo, X0 + (n % 3 + .5) * CW, Y0 + (n // 3 + .5) * CH)
                c.show_page(); pagine += 1
    griglia(c, TX0, TY0, T, T, 6, 6)
    for n, v in enumerate(SEGNALINI):
        cx, cy = TX0 + (n % 6 + .5) * T, TY0 + (n // 6 + .5) * T
        font(c, 7); centrato(c, "Corruzione" if v.isdigit() else "Estero", cx, cy - 7*MM)
        font(c, 24 if v.isdigit() else 14, True); centrato(c, v, cx, cy + 3*MM)
    c.show_page(); pagine += 1
    if retro:
        font(c, 9, True)
        for n, v in enumerate(SEGNALINI):
            centrato(c, "CORRUZIONE" if v.isdigit() else "ESTERI", TX0 + (n % 6 + .5) * T, TY0 + (n // 6 + .5) * T)
        c.show_page(); pagine += 1
    s.finish(); print(f"{nome}: {pagine} pagine")

if __name__ == "__main__":
    genera("carte-solo-fronte.pdf", False)
    genera("carte-fronte-retro.pdf", True)
