#!/usr/bin/env python3
"""Simula partite a 4 giocatori applicando il regolamento e leggendo le carte da carte.md.
  python3 simula_partita.py SEME        stampa la cronaca di una partita
  python3 simula_partita.py stat N      statistiche su N partite
Le scelte sono fatte da automi semplici: verificano le regole, non sostituiscono giocatori veri."""
import os, random, re, sys
from collections import Counter
from multiprocessing import Pool
from genera_carte import tabelle, QUI

TEMI = ["Paura", "Rabbia", "Fiducia", "Ignoranza"]
POT = ["Cina", "Russia", "USA", "Israele"]
SPINTE = dict(zip(POT, ("Economia", "Immigrazione", "Ignoranza", "Paura")))
LEVA = {"Populista": ("USA", "Russia"), "Nazionalista": ("Israele", "Russia")}      # potenze utili a una strategia
GRUPPI = ["Operai", "Periferie", "Giovani", "Imprenditori", "Pensionati", "Provincia"]
UMORI = ["Sereno", "Preoccupato", "Arrabbiato"]
STRAT = {"Nazionalista": "Paura", "Populista": "Ignoranza", "Antagonista": "Rabbia", "Riformista": "Fiducia"}
CARTE = tabelle((QUI / "carte.md").read_text(encoding="utf-8"))
RIF = {r[0]: r for r in CARTE["Riforme"]}
EVE = {r[0]: r for r in CARTE["Immediati"] + CARTE["Annunciati"]}
ACC_S = {r[0]: r[2] for r in CARTE["Accuse sulla strategia"]}
ACC_T = {r[0]: (r[2], int(r[3].split(",")[0])) for r in CARTE["Accuse sui segnalini"]}
NOMI = [("Anna", "Patto Nazionale"), ("Bruno", "Ordine e Futuro"), ("Carla", "Alleanza Civica"), ("Dario", "Nuova Rotta")]

def mazzo(righe): return [r[0] for r in righe for _ in range(int(r[1]))]
def cons(n): return f"{n} consens" + ("o" if n == 1 else "i")
def mon(n): return f"{n} monet" + ("a" if n == 1 else "e")

class G:
    def __init__(s, i):
        s.i, (s.nome, s.partito) = i, NOMI[i]
        s.cons, s.mon, s.pv, s.voti = 10, 3, 0, 0
        s.cor, s.est, s.sca, s.con, s.man = [], [], [], [], []
        s.strat, s.da = None, 0
        s.sospetto = [Counter() for _ in NOMI]      # indizi sulla strategia altrui
        s.visti = [[] for _ in NOMI]                # segnalini Corruzione visti
        s.visti_e = [set() for _ in NOMI]
        s.lobby = [Counter() for _ in NOMI]         # potenze spinte dagli altri
    def ncop(s): return len(s.cor) + len(s.est)
    def __str__(s): return s.nome

def tipo(a): return a.rstrip("+-").split("_")[0]       # nello stesso turno un'azione non si ripete

class Partita:
    automi = True; maxleg = 3
    def __init__(p, seme):
        p.R = random.Random(seme); p.log = []; p.attesa = []; p.note = set(); p.st = Counter()
        p.v = {**{t: 2 for t in TEMI}, "Economia": 3, "Immigrazione": 3, **{x: 1 for x in POT}}
        p.um = {g: 0 for g in GRUPPI}; p.um["Operai"] = p.um["Periferie"] = 1
        p.stab = 0; p.premier = p.alleato = None; p.solo = False; p.caduto = False
        p.coppia = p.tv = None; p.g = [G(i) for i in range(4)]
        mk = lambda l: p.R.sample(l, len(l))
        p.mz = dict(rif=mk(list(RIF)), eve=mk(list(EVE)), strat=mk(mazzo(CARTE["Strategie"])), con=mk(mazzo(CARTE["Contatti"])),
            sca=mk(mazzo(CARTE["Accuse sulla strategia"]) + mazzo(CARTE["Accuse sui segnalini"]) + mazzo(CARTE["Azioni e risposte"])),
            cor=mk([0]*6 + [1]*8 + [2]*6 + [3]*4))
        p.sc = {k: [] for k in p.mz}
        p.annunciati = []; p.scarti_gov = []; p.intercett = p.fid_usata = p.fid_ora = False
        for g in p.g:
            g.sca = [p.pesca("sca"), p.pesca("sca")]; g.man = p.manovre()
    # --- decisioni: qui rispondono gli automi, tavolo.py le sostituisce con giocatori veri
    def reazioni(p, re_, c, colpa, tg): return re_
    def usa(p, g, carta, info): return True
    def magistrato(p, h, g, c, ok): return ok
    def scegli_contatto(p, g, k): return k
    def lascia(p, A): return p.stab <= 2 and p.turno > 1 and A.cons > p.premier.cons + 1 and p.R.random() < .5
    def proposta(p, P, A, m, ok): return ok
    def vuole_veto(p, A, c): return p.val(A, RIF[c][2]) < -1.8
    def golden(p, P, pot): return pot
    def voti(p, c, si, t): return si
    def parlamentare(p, g, si, S, N): return S == N or (N == S + 1 and not p.fid_ora) if si else S == N + 1
    def fiducia(p, P, c, si): return len(si) == 2 and (p.stab <= 2 or p.restano() <= 2) and p.R.random() < .6
    def manovre_scelte(p, c): return None
    def coalizioni(p, co): return co
    def fake_news(p, u): return "Paura" if u.strat == "Nazionalista" else "Rabbia"
    def scarta(p, g): return g.sca[0]
    def segnalino(p, g, carta, op): return op[0]
    # --- utilità
    def manovre(p): return ["Sostegno"]*2 + ["Neutrale"]*2 + ["Sabotaggio"]*2
    def L(p, t):
        p.log.append(t)
        while p.attesa: p.nota(*p.attesa.pop(0))
    def nota(p, k, t):
        if k not in p.note: p.note.add(k); p.L(f"\n> **Regola.** {t}\n")
    def pesca(p, m):
        if not p.mz[m]: p.mz[m] = p.R.sample(p.sc[m], len(p.sc[m])); p.sc[m] = []
        return p.mz[m].pop() if p.mz[m] else None
    def dado(p): return p.R.randint(1, 6)
    def muovi(p, k, d):
        a = p.v[k]; p.v[k] = max(0, min(6, a + d)); return f"{k} {a}→{p.v[k]}" if a != p.v[k] else f"{k} resta {a}"
    def umore(p, g, d=None, a=None):
        if d == 1 and p.um[g] == 2:
            p.um[g] = 1; p.st["proteste"] += 1; p.attesa.append(("prot", "La protesta è il gradino dopo Arrabbiato: scoppia subito, ogni volta che un gruppo già Arrabbiato peggiora. Il contagio può farne scoppiare un'altra."))
            return f"**protesta di {g}** (torna Preoccupato): " + ", ".join(x for x in (p.muovi("Rabbia", 1), p.ds(-1), "contagio " + p.umore(GRUPPI[(GRUPPI.index(g) + 1) % 6], 1)) if x)
        x = p.um[g]; p.um[g] = a if a is not None else max(0, min(2, x + d))
        return f"{g}: {UMORI[x]}→{UMORI[p.um[g]]}" if x != p.um[g] else f"{g} resta {UMORI[x]}"
    def dc(p, g, d):
        a = g.cons; g.cons = max(0, min(30, a + d)); return f"{g} {a}→{g.cons}"
    def togli_esteri(p, h, quali):
        for x in quali: h.est.remove(x); [y.visti_e[h.i].discard(x) for y in p.g]
    def gov(p): return [g for g in (p.premier, p.alleato) if g]
    def spinta(p, t): return p.muovi(t, 1) if p.v[t] < (3 if t in TEMI else 4) else f"{t} già a {p.v[t]}, non sale"
    def ds(p, d):
        if not p.premier or p.caduto: return ""
        a = p.stab; p.stab = max(0, min(10, a + d)); t = f"Stabilità {a}→{p.stab}"
        if p.stab == 0:
            p.caduto = True; p.st["cadute"] += 1
            t += ". **Il governo cade**: " + ", ".join(p.dc(g, -3) for g in p.gov())
            p.attesa.append(("caduta", "A Stabilità 0 ogni partito ancora al governo perde 3 consensi. Il turno si conclude senza fase Governo, senza terza azione del premier e senza PV di governo. Ogni partito all'opposizione riceve 1 PV, poi si vota."))
        return t
    def corrompi(p, g):
        x = p.pesca("cor")
        if x is None: return "nessun segnalino Corruzione disponibile"
        g.cor.append(x); p.st["cor"] += 1; return f"{g} pesca Corruzione *({x})*"
    def ordine(p):
        k = p.g.index(p.primo); return p.g[k:] + p.g[:k]
    def restano(p): return p.durata - p.turno + 1
    def costo(p): return max(1, 3 + p.v["Fiducia"] - p.v["Ignoranza"])
    # --- effetti scritti sulle carte
    def testo(p, t):
        out = []
        if "Tira il dado" in t:
            d = p.dado(); out.append(f"dado {d}")
            pre = t.split("Tira il dado")[0]
            m = [x for a, b, x in re.findall(r"(\d)-(\d): ([^.]*)", t) if int(a) <= d <= int(b)]
            t = pre + (m[0] if m else ""); p.ultimo = d
        for k, n in re.findall(r"(Paura|Rabbia|Fiducia|Ignoranza|Economia|Immigrazione|Cina|Russia|USA|Israele) ([+-]\d)", t): out.append(p.muovi(k, int(n)))
        for g, x in re.findall(r"(Operai|Periferie|Giovani|Imprenditori|Pensionati|Provincia) (migliora|peggiora|diventa)", t):
            out.append(p.umore(g, a=2) if x == "diventa" else p.umore(g, 1 if x == "peggiora" else -1)); p.colpiti.append(g)
        for n, k in ((t.count("n gruppo a caso diventa"), 9), (2*t.count("gruppi a caso peggiorano"), 1), (2*t.count("gruppi a caso migliorano"), -1)):
            for _ in range(n):
                d = p.dado(); g = GRUPPI[d-1]; p.colpiti.append(g)
                out.append(f"dado {d}, " + (p.umore(g, a=2) if k == 9 else p.umore(g, k)))
        if "na potenza a caso +1" in t:
            d = p.dado()
            while d > 4: d = p.dado()
            out.append(f"dado {d}, " + p.muovi(POT[d-1], 1))
        return out
    # --- valutazioni degli automi
    def val(p, g, t):
        """Quanto conviene a g il testo di una riforma."""
        r = min(3, p.restano()); u = 0
        for k, n in re.findall(r"(Paura|Rabbia|Fiducia|Ignoranza|Economia|Immigrazione|Cina|Russia|USA|Israele) ([+-]\d)", t):
            n = int(n)
            if k == STRAT[g.strat]: u += .9*n*r
            elif k in TEMI: u -= .15*n*r
            elif k in g.est: u += 1.2*n
            elif k in LEVA.get(g.strat, ()): u += .5*n
            elif k == "Economia": u += .3*n*(1 if g.strat != "Antagonista" else -1)
            elif k == "Immigrazione": u += .4*n*(1 if g.strat in ("Nazionalista", "Populista") else -.5)
        if "TV di Stato" in t and p.tv is not p.premier: u += 1.2 if g is p.premier else .5 if g is p.alleato else -.7
        s = .5 if g in p.gov() else -.3
        return u + s*(t.count("migliora") - t.count("peggiora")) + p.R.uniform(-.3, .3)
    def crede(p, g, h):
        c = g.sospetto[h.i]; tot = sum(c.values()) + 2.4
        s, n = max(((s, c[STRAT[s]]) for s in STRAT if s != "?"), key=lambda x: x[1]); return s, (n + .6)/tot
    def atteso(p, g, h):
        v = g.visti[h.i][:len(h.cor)]; return sum(v) + 1.33*(len(h.cor) - len(v))
    # --- accuse
    def perdita(p, n): return max(0, n - 1) if p.v["Ignoranza"] >= 5 else n + 1 if p.v["Ignoranza"] <= 1 else n
    def verita(p, h, c):
        if c in ACC_S: return h.strat == ACC_S[c], 3
        req, n = ACC_T[c]; tot = sum(h.cor); pot = set(h.est)
        if "Corruzione" in req: ok = tot >= int(re.search(r"\d", req)[0]) and ("Estero" not in req or bool(pot)); n = max(n, tot)
        else: ok = p.prob_est(h, c) >= .5
        return ok, n
    def usa_esteri(p, c): return c in ACC_T and ("Corruzione" not in ACC_T[c][0] or "Estero" in ACC_T[c][0])
    def prob_est(p, h, c):
        """Probabilità che la pesca a caso tra gli Esteri di h dia ragione all'accusa."""
        req, e = ACC_T[c][0], h.est
        if "potenze diverse" in req:
            k = [(a, b) for i, a in enumerate(e) for b in e[i+1:]]; return sum(a != b for a, b in k)/len(k) if k else 0
        return sum(x in req for x in e)/len(e) if e else 0
    def pesca_est(p, h, c, ok):
        """Pesca a caso i segnalini Esteri della prova: restituisce i segnalini scoperti e l'esito."""
        req = ACC_T[c][0]; q = p.R.sample(h.est, min(len(h.est), 2 if "potenze diverse" in req else 1))
        if "Corruzione" in req: return q, ok
        return q, len(set(q)) == 2 if "potenze diverse" in req else bool(q) and q[0] in req
    def accusa(p, g, h, c):
        p.st["accuse"] += 1; g.sca.remove(c); p.sc["sca"].append(c); g.giocata = True
        ok, n = p.verita(h, c)
        t = f"**Scandalo.** {g} accusa {h}: *{c}*. "
        prosegue = True
        if "Magistrato amico" in h.con and p.magistrato(h, g, c, ok):
            h.con.remove("Magistrato amico"); p.sc["con"].append("Magistrato amico"); p.st["magistrati"] += 1
            t += f"{h} gioca *Magistrato amico* ({p.corrompi(h)}): "
            cr = next((x for x in p.g if x is not h and "Cronista d'inchiesta" in x.con and p.usa(x, "Cronista d'inchiesta", h)), None)
            if cr:
                cr.con.remove("Cronista d'inchiesta"); p.sc["con"].append("Cronista d'inchiesta"); p.st["cronisti"] += 1
                t += f"ma {cr} gioca *Cronista d'inchiesta* e l'accusa prosegue. "; ok, n = p.verita(h, c)
            else: prosegue = False; t += "accusa archiviata, nessuna prova mostrata."; p.st["archiviate"] += 1
        if not prosegue:
            p.L("- " + t)
            p.nota("archivio", "L'accusa archiviata non dice a nessuno se fosse fondata e non conta nel limite: un altro giocatore può accusare lo stesso partito in questo turno. Chi ha accusato ha comunque speso la sua carta del turno.")
            return
        pe = []
        if p.usa_esteri(c): pe, ok = p.pesca_est(h, c, ok)
        h.accusato = True; p.st["fondate" if ok else "infondate"] += 1
        if c in ACC_S: t += f"Mostra la Strategia: *{h.strat}*. "
        else:
            pr = []
            if "Corruzione" in ACC_T[c][0]: pr.append(f"Corruzione {' + '.join(map(str, h.cor)) or 'nessuna'} (totale {sum(h.cor)})")
            if "Corruzione" not in ACC_T[c][0] or "Estero" in ACC_T[c][0]: pr.append("Esteri " + (", ".join(pe) + f" (a caso su {len(h.est)})" if pe else "nessuno"))
            t += "Mostra " + " e ".join(pr) + ". "
        if ok:
            k = p.perdita(n); extra = f" ({n} {'+' if k > n else '-'} 1 per l'Ignoranza)" if k != n else ""
            if p.protetto(h): k = max(min(k, 1), k - 2); extra += ", ridotti dalla TV di Stato"; p.st["tv_usata"] += 1; p.attesa.append(("tv", "Chi controlla la TV di Stato perde 2 consensi in meno per un'accusa fondata, ma sempre almeno 1. Finché è al governo, vale anche per il suo compagno di coalizione. La Stabilità cala lo stesso."))
            if "Conferenza stampa" in h.sca and p.usa(h, "Conferenza stampa", g): h.sca.remove("Conferenza stampa"); p.sc["sca"].append("Conferenza stampa"); k = max(0, k-2); extra += ", 2 in meno per *Conferenza stampa*"
            t += f"**Fondata**, perde {cons(k)}{extra}: {p.dc(h, -k)}"
            if h in p.gov() and not p.caduto:
                for x in p.gov():
                    if x is not h: t += f"; {p.dc(x, -1)}"
                t += "; " + p.ds(-2 if h is p.premier else -1)
            if c in ACC_T:
                if "Corruzione" in ACC_T[c][0]: p.sc["cor"] += h.cor; h.cor = []; [x.visti[h.i].clear() for x in p.g]
                if "Corruzione" not in ACC_T[c][0] or "Estero" in ACC_T[c][0]:
                    p.togli_esteri(h, pe)
        else:
            if g in p.gov() and h in p.gov():
                t += f"**Infondata**, tra alleati: {p.dc(g, -1)}"; h.accusato = False
                if not p.caduto: t += "; " + p.ds(-1)
                p.attesa.append(("alleati", "Tra premier e alleato un'accusa infondata non dà consensi all'accusato e toglie 1 Stabilità al governo. Non conta nel limite: gli altri possono ancora accusare lo stesso partito in questo turno."))
            else:
                t += f"**Infondata**: {p.dc(h, 2)}, {p.dc(g, -1)}"
                if h in p.gov() and not p.caduto: t += "; " + p.ds(1)
            if "Querela" in h.sca and p.usa(h, "Querela", g): h.sca.remove("Querela"); p.sc["sca"].append("Querela"); t += f"; {h} gioca *Querela*: {p.dc(g, -2)}"
            if c in ACC_T:
                for x in p.g:
                    if "Corruzione" in ACC_T[c][0]: x.visti[h.i] = list(h.cor)
                    x.visti_e[h.i] |= set(pe)
        p.L("- " + t + ".")
        if ok and c in ACC_T and "Corruzione" in ACC_T[c][0]: p.nota("corr", "Nelle accuse di corruzione fondate si perde il numero sulla carta o il totale dei segnalini, se è più alto. Poi i segnalini si scartano. Se l'accusa è infondata tornano coperti.")
        if ok and c in ACC_T and "Corruzione" not in ACC_T[c][0]: p.nota("est", "In un'accusa fondata sugli Esteri si scoprono e si scartano solo i segnalini pescati a caso: tornano tra quelli personali e non daranno PV a fine partita. Gli altri restano coperti.")
        if c in ACC_S:
            m = p.matura(h); h.voti += m; v = h.strat; w = p.pesca_strat(h)
            p.L(f"  - {h} incassa {m} Voti dai turni già registrati, pesca una Strategia e ne tiene una *({v} → {w})*.")
            p.nota("strat", "La nuova Strategia rende dal turno in corso, perché il registro di questo turno non è ancora stato scritto. Gli altri non sanno se è cambiata.")
            for x in p.g: x.sospetto[h.i] = Counter({STRAT[v]: .8})
    def protetto(p, h): return p.tv is not None and (h is p.tv or h in p.gov() and p.tv in p.gov() and not p.caduto)
    def matura(p, g): return sum(r[STRAT[g.strat]] for r in p.reg[g.da:])
    def pesca_strat(p, h):
        n = p.mz["strat"].pop(); a = h.strat
        h.strat = max((a, n), key=lambda s: p.v[STRAT[s]] + p.R.uniform(0, 1)); p.mz["strat"].insert(0, n if h.strat == a else a)
        h.da = len(p.reg); return h.strat
    def scandali(p, fine=False):
        for g in p.ordine():
            if g.giocata: continue
            best = None
            for c in set(g.sca):
                for h in p.g:
                    if h is g or h.accusato: continue
                    if c in ACC_S: s, q = p.crede(g, h); q = q if s == ACC_S[c] else 0; n = 3
                    elif c in ACC_T:
                        req, n = ACC_T[c]; a = p.atteso(g, h); ne = len(h.est)
                        if "Corruzione" in req:
                            k = int(re.search(r"\d", req)[0]); q = 0 if not h.cor else min(.95, max(0, .5 + (a - k)/3)); n = max(n, a)
                            if "Estero" in req: q *= ne > 0
                        elif "potenze diverse" in req: q = 0 if ne < 2 else .55 + .1*(ne > 2) + .15*(len(g.visti_e[h.i]) > 1 or len(g.lobby[h.i]) > 1)
                        else: x = next(x for x in POT if x in req); v = x in g.visti_e[h.i]; a = len(g.visti_e[h.i]); q = 0 if not ne else (v + max(0, ne - max(a, v))*min(.85, .33 + .25*g.lobby[h.i][x]))/ne
                    else: continue
                    if h is p.alleato and g is p.premier or h is p.premier and g is p.alleato: q -= .25
                    u = q*n - (1-q)*3 + .1*(h.cons - 10)
                    if q > .5 and u > .4 and (not best or u > best[0]): best = (u, h, c)
            if best and (fine or p.R.random() < .5): p.accusa(g, best[1], best[2]); continue
            if fine: p.azione_scandalo(g)
    def azione_scandalo(p, g):
        for c in list(g.sca):
            t = None; h = max((x for x in p.g if x is not g), key=lambda x: x.cons + x.pv)
            if c == "Macchina del fango":
                d = p.dado(); t = f"contro {h}, dado {d}: " + (p.dc(g, -1) if d < 3 else p.dc(h, -2))
            elif c == "Donazione misteriosa":
                d = p.dado(); g.mon += d; t = f"dado {d}, riceve {mon(d)}" + (f" e {p.corrompi(g)}" if d == 6 else "")
            elif c == "Fonte anonima" and h.cor:
                g.visti[h.i] = p.R.sample(h.cor, min(2, len(h.cor))); t = f"guarda {len(g.visti[h.i])} segnalin{"o" if len(g.visti[h.i]) == 1 else "i"} di {h} *({', '.join(map(str, g.visti[h.i]))})*"
            elif c == "Cambio di agenda": t = p.muovi(STRAT[g.strat], 1)
            elif c == "Opinione volubile":
                d = p.dado(); t = f"dado {d}, " + p.umore(GRUPPI[d-1], -1 if g in p.gov() else 1)
            elif c == "Talpa" and h.sca: x = p.R.choice(h.sca); h.sca.remove(x); g.sca.append(x); t = f"prende una carta a caso dalla mano di {h}"
            if t:
                g.sca.remove(c); p.sc["sca"].append(c); g.giocata = True; p.L(f"- {g} gioca *{c}*: {t}."); return
    # --- fase 1
    def evento(p):
        c = p.pesca("eve")
        while len(EVE[c]) == 3:
            p.annunciati.append((p.turno_ass + 1, c)); p.L(f"- Annunciato per il prossimo turno: **{EVE[c][1]}** ({c}).")
            p.nota("ann", "Un evento Annunciato si mette da parte e se ne pesca subito un altro. Si risolverà nelle Conseguenze del turno successivo, senza Reazioni.")
            c = p.pesca("eve")
        p.sc["eve"].append(c); _, n, eff, danno, colpa = EVE[c]; p.colpiti = []; p.ultimo = None
        p.L(f"- **{n}** ({c}). Effetto: {eff}. Danno: {'nessuno' if danno == '-' else danno}. Colpa: {colpa}.")
        out = p.testo(eff.split(";")[0] if c == "E20" else eff)
        lo, hi = min(x.cons for x in p.g), max(x.cons for x in p.g)
        if c == "E05":
            out += [p.umore(g, -1) for g in GRUPPI if p.um[g] == 2]; out.append(p.ds(1))
        if c == "E20": u = next(x for x in p.ordine() if x.cons == lo); out.append(f"{u} sceglie: " + p.muovi(p.fake_news(u), 1))
        if c == "E34" and p.ultimo > 3: out += [p.dc(x, 2) for x in p.g if x.cons == lo]
        out = [o for o in out if o]
        if out: p.L("  - " + "; ".join(out) + ".")
        # chi è nel mirino del Danno
        num = int(m[1]) if (m := re.search(r"-(\d) consens", danno)) else 0
        tg = []
        if danno.startswith("Ogni partito al governo"): tg = p.gov() or [x for x in p.g if x.cons == hi]
        elif "più consenso" in danno: tg = [x for x in p.g if x.cons == hi] if c != "E34" or p.ultimo < 4 else []
        elif "2 o più segnalini Esteri" in danno: tg = [x for x in p.g if len(x.est) >= 2]
        elif "più segnalini Esteri" in danno: mx = max(len(x.est) for x in p.g); tg = [x for x in p.g if mx and len(x.est) == mx]
        elif "più segnalini coperti" in danno: mx = max(x.ncop() for x in p.g); tg = [x for x in p.g if mx and x.ncop() == mx]
        elif "Un partito a caso" in danno: tg = [p.g[p.R.randrange(4)]]; p.L(f"  - Sorteggio del bersaglio: {tg[0]}.")
        stab = danno.startswith("Stabilità")
        # reazioni
        re_ = {}
        for g in p.g:
            v = {"Cavalcare": 1.0, "Aiutare": 1.5 if g.mon >= 5 else (.6 if g.mon >= 3 else -9), "Insabbiare": -1 + (num if g in tg else 0) + (1.5 if stab and g in p.gov() and not p.caduto else 0), "Incolpare": -9}
            bers = [h for h in p.g if h is not g and not (h in p.gov() and g in p.gov())]
            def forza(h):
                if colpa in POT: return -2 + 5*(colpa in g.visti_e[h.i]) + (1.2 if h.est else 0)
                return -2 if not h.cor else -.5 + 1.3*(p.atteso(g, h)/len(h.cor)) 
            if colpa != "Nessuna":
                h = max(bers, key=forza); v["Incolpare"] = forza(h) + .1*(h.cons-10); bb = h
                if "Procuratore compiacente" in g.con: v["Incolpare"] = max(v["Incolpare"], 1.6)
                re_[g] = [None, bb]
            else: re_[g] = [None, None]
            re_[g][0] = max(v, key=lambda k: v[k] + p.R.uniform(0, 1.1))
        re_ = p.reazioni(re_, c, colpa, tg)
        p.L("  - Reazioni: " + ", ".join(f"{g} *{r[0]}*" for g, r in re_.items()) + ".")
        ins = [g for g in p.ordine() if re_[g][0] == "Insabbiare"]; aiu = [g for g in p.ordine() if re_[g][0] == "Aiutare"]; cav = [g for g in p.ordine() if re_[g][0] == "Cavalcare"]
        for g in p.g: p.st[re_[g][0]] += 1
        for g in ins: p.L(f"  - Insabbiare: {p.corrompi(g)}.")
        if aiu:
            for g in aiu: g.mon -= 3
            t = "; ".join(f"{g} paga 3, {p.dc(g, 1 if len(aiu) > 2 else 2)}" for g in aiu)
            if p.colpiti: t += "; " + p.umore(max(p.colpiti, key=lambda x: p.um[x]), -1)
            p.L(f"  - Aiutare{', in tre o più' if len(aiu) > 2 else ''}: {t}.")
        if cav: p.L("  - Cavalcare" + {1: ", da solo: " , 2: ", in due: "}.get(len(cav), ", in troppi: nessun effetto") + ("; ".join(p.dc(g, 3 if len(cav) == 1 else 1) for g in cav) if len(cav) < 3 else "") + ".")
        for g in p.ordine():
            if re_[g][0] == "Incolpare":
                if colpa == "Nessuna": p.L(f"  - Incolpare: {g}, nessun effetto.")
                else: p.incolpa(g, re_[g][1], colpa)
        colp = [x for x in tg if x not in ins]; salvi = [x for x in tg if x in ins]
        if stab and p.premier and not p.caduto:
            p.L("  - Danno: " + ("annullato da " + " e ".join(map(str, [x for x in p.gov() if x in ins])) if any(x in ins for x in p.gov()) else p.ds(-1)) + ".")
        elif danno != "-" and not stab:
            t = []
            for x in colp:
                if c == "E33":
                    if x.ncop(): e, bad = p.rivela(x); t.append(f"{x} rivela {e}" + (f", {p.dc(x, -3)}" if bad else ""))
                    else: t.append(f"{x} non ha segnalini")
                else:
                    t.append(p.dc(x, -num))
                    if c == "E10": t.append(f"rivela {p.rivela(x)[0]}" if x.ncop() else "non ha più segnalini da rivelare")
            t += [f"{x} evita il danno" for x in salvi]
            p.L("  - Danno: " + ("; ".join(t) or "non colpisce nessuno") + ".")
            if not p.premier and danno.startswith("Ogni"): p.nota("camp", "Nella campagna iniziale non c'è un governo: il Danno al governo colpisce chi ha più consenso prima delle Reazioni, e in parità tutti i pari merito.")
    def rivela(p, x):
        k = p.R.randrange(x.ncop())
        if k < len(x.cor):
            n = x.cor.pop(k); p.sc["cor"].append(n); [y.visti[x.i].clear() for y in p.g]; return f"Corruzione {n}, scartata", n > 0
        e = x.est[k - len(x.cor)]; p.togli_esteri(x, [e]); return f"{e}, scartata", True
    def incolpa(p, g, h, colpa):
        t = f"  - Incolpare: {g} contro {h}. "; ok = False
        if colpa in POT:
            if h.est:
                e = p.R.choice(h.est); ok = e == colpa; t += f"Rivela {e}: "; [x.visti_e[h.i].add(e) for x in p.g]
                if ok: p.togli_esteri(h, [e])
            else: t += "Nessun segnalino Estero: "
            n = 3
        elif h.cor:
            k = p.R.randrange(len(h.cor)); x = h.cor[k]; ok = x > 0; n = 1 + x; t += f"Rivela Corruzione {x}: "
            if ok: h.cor.pop(k); p.sc["cor"].append(x); [y.visti[h.i].clear() for y in p.g]
        else: t += "Nessun segnalino Corruzione: "
        p.st["colpa_ok" if ok else "colpa_no"] += 1
        if ok: t += f"riesce, {p.dc(h, -n)}"
        elif "Procuratore compiacente" in g.con and p.usa(g, "Procuratore compiacente", h):
            g.con.remove("Procuratore compiacente"); p.sc["con"].append("Procuratore compiacente"); p.st["procuratori"] += 1
            t += f"fallisce, ma {g} gioca *Procuratore compiacente* e fabbrica le prove: {p.dc(h, -2)}; {p.corrompi(g)}"
        else: t += f"fallisce, {p.dc(g, -2)}, {p.dc(h, 1)}"
        p.L(t + ".")
        p.nota("colpa", "Con Corruzione si perde 1 + il valore rivelato, con la potenza nominata 3. Se fallisce, l'accusatore perde 2 e il bersaglio guadagna 1.")
    # --- fase 2
    def piazza(p):
        fatti = {g: set() for g in p.g}
        giri = [(g, k) for k in range(2) for g in p.ordine()] + ([(p.premier, 2)] if p.premier and not p.caduto else [])
        righe = {}
        for g, k in giri:
            if k == 2 and p.caduto: continue
            n = len(p.log); a = p.azione(g, fatti[g]); p.L(f"- {g}: {a}.")
            p.scandali()
    def azione(p, g, fatti):
        r = p.restano(); mio = STRAT[g.strat]; o = []; dopo = p.leg < p.maxleg or r > 1
        if p.v[mio] < 6: o.append((.95*min(r, 3) - .15*g.fatti_mio, "comizio+", mio))
        for h in p.g:
            if h is g: continue
            s, q = p.crede(g, h); t = STRAT[s]
            if t != mio and p.v[t] > 2: o.append((.55*q*min(r, 3) + .06*(h.cons - 10), "comizio-", t))
        o.append((1.0 + .15*(r == 1), "campagna", 0))
        bis = max(0, 5 - g.mon)
        o.append((.28*bis if dopo else -1, "fondi", 0))
        o.append((.5*bis - .25*sum(g.cor) + .2 if dopo else -1, "neri", 0))
        mie = set(g.est); x = [y for y in POT if g.est.count(y) < 2]
        if x and len(g.est) < 3 and p.leg < p.maxleg: b = max(x, key=lambda y: p.v[y] + 1.5*(y in mie) + p.R.uniform(0, 1.5)); o.append((.35*bis + .25*p.v[b] - .5*len(g.est), "estero", b))
        if g.mon >= 2:
            for b in mie:
                if p.v[b] < 6: o.append((.5 + .35*g.est.count(b)*p.leg, "lobby+", b))
            for h in p.g:
                if h is not g:
                    for b in POT:
                        c_ = 1 if b in g.visti_e[h.i] else .3*g.lobby[h.i][b]
                        if b not in mie and c_ and p.v[b] in (4, 5): o.append((1.6*c_ + .06*(h.cons - 10), "lobby-", b))
        if g.mon >= 1 and len(g.sca) < 4: o.append((1.5 - .4*len(g.sca), "dossier", 0))
        c = p.costo()
        if g.mon >= c and len(g.con) < 3: o.append((1.3 + .3*sum(g.cor) - .15*c - .6*len(g.con), "contatto", c))
        ci = 1 + p.intercett
        z = [h for h in p.g if h is not g and len(h.cor) > len(g.visti[h.i])]
        if g.mon >= ci and z: h = max(z, key=lambda h: len(h.cor)); o.append((.5 + .3*len(h.cor), "indagine", h))
        w = [q for q in GRUPPI if p.um[q] > 0]
        if g.mon >= 3 and w: o.append((1.3 + .7*(g in p.gov()) - .4*(g.strat == "Antagonista"), "assistenza", max(w, key=lambda q: p.um[q])))
        if g.mon >= 1 and g.strat == "Antagonista" or (g.mon >= 1 and p.premier and g not in p.gov()): o.append((1.1, "infiltra", max(GRUPPI, key=lambda q: p.um[q] + p.R.random())))
        o = [y for y in o if tipo(y[1]) not in fatti]
        u, a, x = max(o, key=lambda y: y[0] + p.R.uniform(0, .9)); return p.esegui(g, a, x, fatti)
    def esegui(p, g, a, x, fatti):
        fatti.add(tipo(a)); p.st["az_" + a] += 1; mio = STRAT[g.strat]
        if a[:7] == "comizio":
            d = 1 if a[-1] == "+" else -1; g.fatti_mio += x == mio and d > 0
            for h in p.g: h.sospetto[g.i][x] += .8 if d > 0 else -.3 if h.sospetto[g.i][x] > .3 else 0
            return "Comizio, " + p.muovi(x, d)
        if a == "campagna": return "Campagna, " + p.dc(g, 1)
        if a[:5] == "lobby":
            g.mon -= 2; d = 1 if a[-1] == "+" else -1
            if d > 0:
                for h in p.g: h.lobby[g.i][x] += 1
            t = f"Fare lobby, paga 2; {p.muovi(x, d)}"
            p.attesa.append(("lobby", "La lobby è pubblica: tutti vedono quale potenza viene spinta, non il motivo. Come ogni azione, si fa al massimo una volta per turno."))
            return t
        if a == "fondi": g.mon += 1; return "Raccolta fondi, +1 moneta"
        if a == "neri": g.mon += 4; return f"Fondi neri, +4 monete; {p.corrompi(g)}"
        if a == "estero":
            g.mon += 3; g.est.append(x); p.st["est"] += 1; p.attesa.append(("accordo", "Il segnalino è uno dei sei personali e va coperto davanti a sé: gli altri sanno quanti accordi hai, non con chi. Resta anche dopo le elezioni, finché qualcuno non lo scopre. Se ne possono avere al massimo 3 coperti. Nella terza legislatura non si firma più.")); return f"Accordo estero, +3 monete e un segnalino Estero *({x})*"
        if a == "dossier": g.mon -= 1; k = p.pesca("sca"); g.sca += [k] if k else []; return f"Dossier, paga 1 e pesca uno Scandalo *({k})*"
        if a == "contatto":
            g.mon -= x; t = f"Coltiva un contatto, paga {x} (3 + Fiducia {p.v['Fiducia']} - Ignoranza {p.v['Ignoranza']})"
            k = [y for y in (p.pesca("con"), p.pesca("con")) if y]
            pr = {"Magistrato amico": 2 + sum(g.cor), "Cronista d'inchiesta": 2.2, "Parlamentare in vendita": 2.5 if p.premier else 1, "Procuratore compiacente": 2, "Direttore di giornale": 2.4, "Agente dei servizi": 2}
            if k: k.sort(key=lambda y: -pr[y]); k = p.scegli_contatto(g, k); g.con.append(k[0]); p.mz["con"][:0] = k[1:]; p.st["contatti"] += 1; t += f"; ne tiene uno *({k[0]})*"
            return t
        if a == "indagine":
            g.mon -= 1 + p.intercett; resto = Counter(x.cor) - Counter(g.visti[x.i]); k = p.R.choice(list(resto.elements()) or x.cor); g.visti[x.i].append(k); return f"Indagine su {x}, paga {1 + p.intercett} e vede un segnalino *(Corruzione {k})*"
        if a == "assistenza": g.mon -= 3; return f"Assistenza, paga 3; {p.umore(x, -1)}; {p.dc(g, 1)}"
        g.mon -= 1
        return "Infiltrazione, paga 1; " + p.umore(x, 1)
    def contatti(p):
        for g in p.ordine():
            if "Direttore di giornale" in g.con and p.v[STRAT[g.strat]] < 6:
                g.con.remove("Direttore di giornale"); p.sc["con"].append("Direttore di giornale"); t = STRAT[g.strat]
                k = max((x for x in TEMI if x != t), key=lambda x: p.v[x])
                p.L(f"- {g} usa *Direttore di giornale*: {p.muovi(t, 1)}, {p.muovi(k, -1)}; {p.corrompi(g)}.")
            if "Agente dei servizi" in g.con and any(c in ACC_S for c in g.sca) and not g.giocata:
                h = max((x for x in p.g if x is not g), key=lambda x: x.cons); g.con.remove("Agente dei servizi"); p.sc["con"].append("Agente dei servizi")
                g.sospetto[h.i] = Counter({STRAT[h.strat]: 9}); p.L(f"- {g} usa *Agente dei servizi* e guarda la Strategia di {h} *({h.strat})*; {p.corrompi(g)}.")
    # --- fase 3
    def governo(p):
        P, A = p.premier, p.alleato
        if A and p.lascia(A):
            p.alleato = None; p.uscito = A; p.st["rotture"] += 1; p.L(f"- {A} lascia la coalizione: {p.dc(A, -2)}; {p.ds(-3)}."); A = None
            if p.caduto: return
        n = 4 if p.stab >= 7 else 3; m = [p.pesca("rif") for _ in range(n)]
        p.L(f"- {P} pesca {n} riforme" + (f" e le mostra a{'d' if A.nome == 'Anna' else ''} {A}" if A else "") + f" *({', '.join(RIF[c][1] for c in m)})*.")
        ok = sorted(m, key=lambda c: -p.val(P, RIF[c][2]))
        ok = p.proposta(P, A, m, ok)
        if ok and A and not p.veto and p.vuole_veto(A, ok[0]):
            p.veto = True; p.st["veti"] += 1; p.L(f"  - {P} vuole *{RIF[ok[0]][1]}*, ma {A} usa il suo unico veto della legislatura."); ok = p.proposta(P, A, m, ok[1:])
        if not ok: p.sc["rif"] += m; p.L(f"  - Nessuna proposta possibile: {p.ds(-1)}."); return
        c = ok[0]; _, nome, eff, sab = RIF[c]; t = eff; pot = None; p.sc["rif"] += m
        if c == "R23":
            pot = max(POT, key=lambda x: p.v[x] - 5*(x in P.est)); pot = p.golden(P, pot); t = f"{pot} -2, Economia -1"
        p.L(f"- Proposta: **{nome}** ({c})" + (f", contro {pot}" if pot else "") + f". Effetto: {eff}." + (f" Se sabotata: {sab}." if sab != "-" else ""))
        u = {g: p.val(g, t) for g in p.g}
        si = {g for g in p.g if g is P or g is A or u[g] > .2}
        fid = p.fid_ora = not p.fid_usata and p.fiducia(P, c, si)
        if fid:
            p.fid_usata = True; p.st["fiducie"] += 1; p.L(f"  - **Questione di fiducia.** Il voto di {P} vale doppio: se la riforma non passa, il governo cade.")
            p.nota("fiducia", "La questione di fiducia si pone una volta per legislatura, prima della trattativa. Se passa non si giocano Manovre. Se non passa, anche solo in parità, il governo cade.")
        if len(si) < 3 and not fid and p.automi:
            z = [g for g in p.g if g not in si and u[g] > -1.6]
            if z and P.mon >= 2: h = max(z, key=lambda g: u[g]); P.mon -= 2; h.mon += 2; si.add(h); p.st["comprati"] += 1; p.L(f"  - {P} offre 2 monete a{"d" if h.nome == "Anna" else ""} {h} per il suo voto. {h} accetta."); p.nota("scambio", "Gli scambi di monete sono liberi. La promessa non è vincolante: incassate le monete, si può votare come si vuole.")
        si = p.voti(c, si, t)
        S, N = len(si) + (fid and P in si), 4 - len(si) + (fid and P not in si)
        p.L(f"  - Voto palese: sì {', '.join(map(str, [g for g in p.g if g in si]))}; {'no ' + ', '.join(map(str, [g for g in p.g if g not in si])) if N else 'nessun no'}.")
        for g in p.ordine():
            if "Parlamentare in vendita" in g.con and p.parlamentare(g, g in si, S, N):
                g.con.remove("Parlamentare in vendita"); p.sc["con"].append("Parlamentare in vendita"); p.st["parlamentari"] += 1
                if g in si: S += 1
                else: N += 1
                p.L(f"  - {g} gioca *Parlamentare in vendita*, un voto in più: {S} a {N}; {p.corrompi(g)}.")
        if fid and S <= N: p.st["fid_perse"] += 1; p.L(f"  - {S} a {N}: **fiducia negata**. {p.ds(-p.stab) or "Il governo era già caduto"}."); return
        if S == N: p.st["rinviate"] += 1; p.L(f"  - {S} a {N}: **rinviata**, la Stabilità non cala. {"; ".join(p.dc(g, -1) for g in p.g if g in p.gov() or g not in si)}."); p.nota("parita", "In parità la riforma non passa, e perdono 1 consenso a testa premier, alleato e chi ha votato no. La Stabilità non cala. Per approvarla serve un voto in più, comprato, promesso o ottenuto con la questione di fiducia."); return
        if S < N:
            p.st["respinte"] += 1; p.L(f"  - {S} a {N}: **respinta**. {"; ".join(x for x in [p.ds(-1)] + [p.dc(g, -1) for g in p.gov()] if x)}."); p.nota("respinta", "Con più no che sì la riforma è respinta: toglie Stabilità e consenso come una riforma sabotata, e non si giocano Manovre."); return
        p.colpiti = []
        if not fid:
            mv = {}; scelte = p.manovre_scelte(c)
            for g in p.g:
                q = "Sostegno" if g in p.gov() and u[g] > -1.5 or u[g] > 1 else "Sabotaggio" if u[g] < -.6 or (g not in p.gov() and p.R.random() < .3) else "Neutrale"
                if q not in g.man: q = "Neutrale" if "Neutrale" in g.man else p.R.choice(g.man)
                if scelte: q = scelte[g]
                g.man.remove(q); mv[g] = q
            k = Counter(mv.values()); so, sb = k["Sostegno"], k["Sabotaggio"]
            p.L(f"  - Approvata {S} a {N}. Manovre mescolate: {so} Sostegno, {k['Neutrale']} Neutrale, {sb} Sabotaggio *({', '.join(f'{g} {q}' for g, q in mv.items())})*.")
            if sb > so:
                p.st["sabotate"] += 1; o = p.testo(sab) if sab != "-" else []
                p.L(f"  - Sabotaggi superiori ai Sostegni: **fallisce**. " + "; ".join([p.ds(-1)] + [p.dc(g, -1) for g in p.gov()] + o) + "."); return
        else: p.L(f"  - Fiducia accordata, {S} a {N}: niente Manovre.")
        p.st["attuate"] += 1; opp = [g for g in p.g if g in si and g not in p.gov()]; p.st[f"opp_si_{len(opp)}"] += 1
        o = [p.ds(1)] + [p.dc(g, 1) for g in p.g if g in p.gov() or [g] == opp] + p.testo(t.split(";")[0] if c == "R30" else "Cina -1, Russia -1, USA -1, Israele -1, Economia -1" if c == "R28" else t.replace("Stabilità +1", "").replace("premier -2", ""))
        if c == "R37": o.append(p.ds(1))
        if c == "R10": P.mon = max(0, P.mon - 2); o.append(f"{P} perde 2 monete")
        if c in ("R18", "R19", "R33"):
            o.append(f"{P} aveva già la TV di Stato" if p.tv is P else f"{P} prende la TV di Stato" + (f", tolta a {p.tv}" if p.tv else "")); p.st["tv_presa"] += p.tv is not P; p.st["tv_tolta"] += p.tv not in (None, P); p.tv = P
        if c == "R29": P.voti += 3; o.append(f"{P} +3 Voti")
        if c == "R07": p.intercett = True; o.append("le Indagini costano 1 in più fino alle elezioni")
        if c == "R08":
            for g in p.g:
                if g.cor: x = p.segnalino(g, "R08", sorted(g.cor)); [y.visti[g.i].append(x) for y in p.g if y is not g and x not in y.visti[g.i]]; o.append(f"{g} mostra Corruzione {x}")
                else: o.append(p.dc(g, 1))
        if c == "R09":
            for g in p.g:
                if g.cor and (x := p.segnalino(g, "R09", sorted(g.cor, reverse=True) + ["nessuno"])) != "nessuno": g.cor.remove(x); p.sc["cor"].append(x); [y.visti[g.i].clear() for y in p.g]; o.append(f"{g} scarta un segnalino *({x})*")
        if c == "R30":
            if P.cor: x = p.segnalino(P, "R30", sorted(P.cor, reverse=True)); P.cor.remove(x); p.sc["cor"].append(x); [y.visti[P.i].clear() for y in p.g]; o.append(f"{P} mostra e scarta Corruzione {x}")
            else: o.append(p.ds(1))
        if c == "R24":
            for g in p.g:
                k = sorted(set(g.est), key=lambda y: p.v[y])
                if not k: continue
                fa, x = p.segnalino(g, "R24", [("scarta", k[0]), ("mostra", k[-1])] if p.v[k[0]] < 4 else [("mostra", k[-1])]) if p.automi else p.segnalino(g, "R24", [(a, y) for a in ("scarta", "mostra") for y in k])
                if fa == "scarta": g.est.remove(x); o.append(f"{g} scarta un segnalino Estero senza mostrarlo *({x})*")
                else: o.append(f"{g} mostra {x} e lo ricopre"); [y.visti_e[g.i].add(x) for y in p.g]
        if c == "R47":
            for g in p.g:
                if g.ncop() < 3: continue
                x = p.segnalino(g, "R47", sorted(g.cor, reverse=True) + sorted(set(g.est)))
                if x in POT: p.togli_esteri(g, [x])
                else: g.cor.remove(x); p.sc["cor"].append(x); [y.visti[g.i].clear() for y in p.g]
                o.append(f"{g} mostra e scarta {'' if x in POT else 'Corruzione '}{x}")
        p.L("  - **Attuata**. " + "; ".join(x for x in o if x) + ".")
        p.nota("attuata", "A riforma attuata, Stabilità +1 e +1 consenso a premier e alleato. Poi si applica l'effetto della carta.")
    # --- fase 4
    def conseguenze(p):
        for q, c in [a for a in p.annunciati if a[0] <= p.turno_ass]:
            p.annunciati.remove((q, c)); p.sc["eve"].append(c); v = p.v; o = []; G_ = lambda d: [p.dc(g, d) for g in p.gov()]
            soglia = lambda k: 1 if v[k] <= 1 else -1 if v[k] >= 4 else 0
            if c in ("E21", "E23"):
                f = (lambda g: len(g.est)) if c == "E21" else (lambda g: len(g.cor)); mx = max(map(f, p.g)); o = [p.dc(g, -2) for g in p.g if mx and f(g) == mx]
            elif c == "E22": o = [p.ds(-1 if v["Economia"] <= 2 else 1)] if v["Economia"] <= 2 or v["Economia"] >= 4 else []
            elif c == "E45": o = [p.ds(soglia("Rabbia"))] if soglia("Rabbia") else []
            elif c in ("E24", "E46"): d = soglia("Ignoranza" if c == "E24" else "Paura"); o = G_(2*d) if d else []
            elif c == "E47": g = p.g[p.R.randrange(4)]; o = [f"sorteggio: {p.dc(g, -min(3, len(g.cor)))}"]
            elif c == "E48": d = p.dado(); o = [f"dado {d}" + (", nessun effetto" if d < 3 else "")] + ([p.umore("Provincia", 1)] if d in (3, 4) else [p.umore("Provincia", a=2), p.muovi("Economia", -1)] if d > 4 else [])
            p.L(f"- Evento Annunciato, **{EVE[c][1]}**: " + ("; ".join(x for x in o if x) or "nessun effetto") + ".")
        o = [f"{x} a {p.v[x]}: {p.spinta(k)}" for x, k in SPINTE.items() if p.v[x] >= 4]
        if o: p.L("- Potenze: " + "; ".join(o) + "."); p.st["potenze"] += len(o)
        o = []
        if p.v["Immigrazione"] >= 4: o.append(f"Immigrazione {p.v['Immigrazione']}: {p.spinta('Paura')}, {p.spinta('Ignoranza')}")
        if p.v["Economia"] <= 2: o.append(f"Economia {p.v['Economia']}: {p.spinta('Rabbia')}")
        if p.v["Economia"] >= 5: o.append(f"Economia {p.v['Economia']}: {p.spinta('Fiducia')}")
        if o: p.L("- Condizioni: " + "; ".join(o) + ".")
        o = []
        def tocca(nome, gruppi, d):
            r = [p.umore(q, d) for q in gruppi if (p.um[q] == 0 if d > 0 else p.um[q] > 0)]
            if r: o.append(f"{nome} {p.v[nome]}: " + ", ".join(r))
        if p.v["Immigrazione"] >= 4: tocca("Immigrazione", ("Operai", "Periferie", "Provincia"), 1)
        if p.v["Immigrazione"] <= 2: tocca("Immigrazione", ("Imprenditori",), 1)
        if p.v["Economia"] <= 2: tocca("Economia", ("Giovani", "Imprenditori", "Pensionati"), 1)
        if p.v["Economia"] >= 5: tocca("Economia", ("Giovani", "Imprenditori", "Pensionati"), -1)
        if o: p.L("- Umori: " + "; ".join(o) + "."); p.nota("umori", "Economia e Immigrazione portano i gruppi Sereni al massimo a Preoccupati: da sole non fanno scoppiare proteste. L'Economia a 5 o più calma invece di un livello.")
        p.reg.append({t: p.v[t] for t in TEMI}); p.L("- Registro: " + ", ".join(f"{t} {p.v[t]}" for t in TEMI) + ".")
        p.st["alti"] += sum(p.v[t] >= 5 for t in TEMI)/4
        o = [p.muovi(t, -2 if p.v[t] == 6 else -1) for t in TEMI if p.v[t] >= 4]
        if o: p.L("- L'attenzione cala: " + ", ".join(o) + "."); p.nota("cala", "Prima si scrive il registro, poi i temi a 6 scendono di 2 e quelli a 4 o 5 di 1. La Strategia matura il livello registrato, non quello dopo il calo.")
        if p.premier:
            if not p.caduto: p.L(f"- Fine turno: {p.ds(-1)}.")
            if not p.caduto:
                n = 2 if p.solo else 1; p.premier.pv += n; t = f"{p.premier} +{n}"; p.st["turni_gov"] += 1
                if p.alleato: p.alleato.pv += 1; t += f", {p.alleato} +1"
                p.L(f"- PV di governo: {t}.")
            else:
                o = [g for g in p.g if g not in p.gov() and g is not p.uscito]
                for g in o: g.pv += 1
                p.L("- Governo caduto, PV all'opposizione: " + ", ".join(f"{g} +1" for g in o) + ".")
        for g in p.g:
            g.mon += 3 if g is p.premier and not p.caduto else 2
            while len(g.sca) > 4: x = p.scarta(g); g.sca.remove(x); p.sc["sca"].append(x)
    def tabella(p):
        p.L("\n| Partito | Consenso | Monete | PV | Corruzione | Esteri | Scandali | Contatti |\n|---|---|---|---|---|---|---|---|")
        for g in p.g:
            r = " (premier)" if g is p.premier else " (alleato)" if g is p.alleato else ""
            p.L(f"| {g}{r} | {g.cons} | {g.mon} | {g.pv} | {len(g.cor)} *({'+'.join(map(str, g.cor)) or '-'})* | {len(g.est)} *({', '.join(g.est) or '-'})* | {len(g.sca)} | {len(g.con)} |")
        a = ", ".join(f"{q} {UMORI[u]}" for q, u in p.um.items() if u) or "tutti Sereni"
        p.L(f"\nEconomia {p.v['Economia']}, Immigrazione {p.v['Immigrazione']}, Dipendenza: " + ", ".join(f"{x} {p.v[x]}" for x in POT) + (f". Stabilità {p.stab}" if p.premier else "") + f". Gruppi: {a}." + (f" TV di Stato: {p.tv}." if p.tv else ""))
    # --- elezioni
    def elezioni(p):
        p.L("\n### Elezioni\n"); O = p.ordine(); stima = {g: g.cons + g.voti + 9 for g in p.g}; co = []; lib = list(O)
        a = lib.pop(0)
        for tent in (.85, .7) if p.leg < p.maxleg else ():
            if len(lib) == 0: break
            b = min(lib, key=lambda g: stima[g] + p.R.uniform(-5, 5))
            if p.R.random() < tent: co.append((a, b)); lib.remove(b)
            if lib: a = lib.pop(0)
        co = p.coalizioni(co)
        if p.leg == p.maxleg: p.L("- Ultime elezioni: niente coalizioni, contano solo i Voti individuali.")
        else: p.L("- Coalizioni dichiarate prima dello spoglio: " + ("; ".join(f"{a} con {b}" for a, b in co) or "nessuna") + ".")
        if p.leg < p.maxleg: p.nota("coal", "Le coalizioni si dichiarano prima di scoprire le carte e sono vincolanti. Massimo 2 partiti.")
        p.L("\n| Partito | Strategia | Consenso | Già incassati | Strategia (turni registrati) | **Voti** |\n|---|---|---|---|---|---|")
        V = {}
        for g in p.g:
            m = p.matura(g); s = " + ".join(str(r[STRAT[g.strat]]) for r in p.reg[g.da:]) or "0"
            V[g] = g.cons + g.voti + m
            p.st["punti_" + g.strat] += m; p.st["volte_" + g.strat] += 1
            p.L(f"| {g} | {g.strat} | {g.cons} | {g.voti} | {STRAT[g.strat]}: {s} = {m} | **{V[g]}** |")
        k = {g: (V[g], g.cons, g.mon, p.R.random()) for g in p.g}; cl = sorted(p.g, key=lambda g: k[g], reverse=True)
        premi = (3, 2, 1) if not p.leg else (9, 6, 3) if p.leg == p.maxleg else (6, 4, 2)
        for g, n in zip(cl, premi): g.pv += n
        p.ultime = cl
        p.L(f"\n- PV per Voti individuali: {cl[0]} +{premi[0]}, {cl[1]} +{premi[1]}, {cl[2]} +{premi[2]}.")
        sq = co + [(g,) for g in p.g if not any(g in c for c in co)]
        w = max(sq, key=lambda c: tuple(sum(k[g][i] for g in c) for i in range(4))); w = sorted(w, key=lambda g: k[g], reverse=True)
        if p.leg < p.maxleg: p.L("- Somme: " + "; ".join(f"{' e '.join(map(str, c))} {sum(V[g] for g in c)}" for c in sorted(sq, key=lambda c: -sum(V[g] for g in c))) + ".")
        p.st["primo_opp"] += cl[0] not in w; p.st["elezioni"] += 1
        if p.leg == p.maxleg: p.premier = p.alleato = None; return
        p.premier, p.alleato = w[0], w[1] if len(w) > 1 else None; p.solo = len(w) == 1; p.st["gov_solo"] += p.solo; p.st["governi"] += 1
        cp = frozenset(w); p.stab = 5 if len(w) == 2 and cp == p.coppia else 6; p.coppia = cp; p.caduto = p.veto = p.intercett = p.fid_usata = p.fid_ora = False; p.primo = p.premier
        if p.leg == 0: p.primi_gov = w[0]
        p.L(f"- **Governo:** {p.premier} premier" + (f", {p.alleato} alleato" if p.alleato else ", da solo") + f". Stabilità iniziale {p.stab}.")
        if cl[0] not in w: p.nota("primo", f"{cl[0]} ha più Voti di tutti e riceve {premi[0]} PV, ma va all'opposizione: i PV seguono i Voti individuali, il governo la somma della coalizione.")
        for g in p.g:
            g.cons, g.voti = 10, 0
            g.man = p.manovre(); p.mz["strat"].append(g.strat)
            g.sospetto = [Counter() for _ in p.g]
        p.R.shuffle(p.mz["strat"]); p.strategie()
        p.L("- Consenso di nuovo a 10, Voti azzerati, Manovre riprese, nuove Strategie *(" + ", ".join(f"{g} {g.strat}" for g in p.g) + ")*. Restano PV, monete, Corruzione, Esteri, Scandali e Contatti.")
    def due_strat(p, g):
        m = p.mz["strat"]; a, b = m.pop(), m.pop()
        while a == b and p.ripesca(g, a):
            m += [a, b]; p.R.shuffle(m); p.st["ripescate"] += 1; p.L(f"- {g} ha pescato due Strategie uguali: le mostra ({a}), le rimescola e ne pesca altre due."); a, b = m.pop(), m.pop()
        return a, b
    def ripesca(p, g, a): return p.v[STRAT[a]] < 4
    def strategie(p):
        for g in p.g: a, b = p.due_strat(g); g.strat = max((a, b), key=lambda s: p.v[STRAT[s]] + p.R.uniform(0, 1.5)); p.mz["strat"].insert(0, b if g.strat == a else a); g.da = 0
    def gioca(p):
        p.strategie(); p.turno_ass = 0; p.primo = p.R.choice(p.g)
        p.L("### Preparazione\n\n- Ognuno ha 10 consensi, 3 monete, 2 Scandali, 4 Reazioni e 6 Manovre.\n- Strategie scelte in segreto: *" + ", ".join(f"{g} {g.strat}" for g in p.g) + f"*.\n- Primo giocatore sorteggiato: {p.primo}.")
        for p.leg in range(p.maxleg + 1):
            p.reg = []; p.durata = 2 if p.leg == 0 else 4; p.L("\n## " + ["Campagna iniziale", "Prima legislatura", "Seconda legislatura", "Terza legislatura"][p.leg])
            for g in p.g: g.fatti_mio = 0
            for p.turno in range(1, p.durata + 1):
                p.turno_ass += 1; p.L(f"\n### Turno {p.turno}\n"); p.st["turni"] += 1
                if p.leg == 0 and p.turno == 2: p.primo = p.g[(p.g.index(p.primo) + 1) % 4]
                p.uscito = None
                for g in p.g: g.giocata = g.accusato = False
                p.L("**Evento**\n"); p.evento(); p.L("\n**Piazza**\n"); p.piazza(); p.contatti(); p.scandali()
                if p.premier and not p.caduto: p.L("\n**Governo**\n"); p.governo()
                p.scandali(True); p.L("\n**Conseguenze**\n"); p.conseguenze(); p.tabella()
                if p.caduto: break
            for g in p.g: p.st["mon_fine"] += g.mon; p.st["cor_fine"] += sum(g.cor)
            for x in p.v: p.st["livello_" + x] += p.v[x]/4
            p.elezioni()
        p.L("\n### Accordi esteri\n\n- Dipendenza finale: " + ", ".join(f"{x} {p.v[x]}" for x in POT) + ".")
        for g in p.g:
            n = sum(max(0, p.v[x]//2 - 1) for x in g.est); g.pv += n; p.st["pv_est"] += n; p.st["est_fine"] += len(g.est)
            if g.est: p.L(f"- {g} mostra {', '.join(g.est)}: +{n} PV.")
        p.nota("pvest", "A fine partita ogni accordo mai scoperto vale 1 PV se la Dipendenza da quella potenza è 4 o 5, 2 PV se è 6, niente se è più bassa.")
        k = lambda g: (g.pv, -sum(g.cor), -p.ultime.index(g)); cl = sorted(p.g, key=k, reverse=True); p.vince = cl[0]
        p.L("\n## Fine della partita\n\n| Partito | PV | Corruzione finale |\n|---|---|---|")
        for g in cl: p.L(f"| {g} | {g.pv} | {sum(g.cor)} |")
        p.L(f"\n**Vince {cl[0]}**" + ("" if cl[1].pv != cl[0].pv else ", per il minor valore di Corruzione" if sum(cl[1].cor) != sum(cl[0].cor) else ", per il piazzamento alle ultime elezioni") + ".")
        return p

def una(i):
    q = Partita(i).gioca(); o = sorted((g.pv for g in q.g), reverse=True)
    return dict(q.st), q.vince is q.primi_gov, o[0] - o[1]

def statistiche(n):
    with Pool(max(1, (os.cpu_count() or 2) // 2)) as pool: ris = pool.map(una, range(n), chunksize=10)
    s = Counter()
    for r in ris: s.update(r[0])
    return s, sum(r[1] for r in ris) / n, sum(r[2] for r in ris) / n

if __name__ == "__main__":
    if sys.argv[1] == "stat":
        n = int(sys.argv[2]); s, pg, mg = statistiche(n)
        for k in sorted(s): print(f"{k:28}{s[k]/n:8.2f}")
        for t in STRAT: print(f"{t:14} punti medi per elezione {s['punti_'+t]/max(1, s['volte_'+t]):.1f}, scelta {s['volte_'+t]/n/16:.0%}")
        print(f"primo premier vince la partita: {pg:.0%}; distacco medio {mg:.1f} PV")
    else: print("\n".join(Partita(int(sys.argv[1])).gioca().log))
