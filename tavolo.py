#!/usr/bin/env python3
"""Tavolo per 4 giocatori veri (persone o agenti): questo programma fa da arbitro.
  python3 tavolo.py arbitro CARTELLA SEME [LEGISLATURE] [FILE_CRONACA]
  python3 tavolo.py gioca CARTELLA NOME            attende e mostra la prossima domanda
  python3 tavolo.py gioca CARTELLA NOME <<'EOF'    risponde (JSON) e attende la successiva"""
import json, os, re, select, sys, time
from pathlib import Path

ATTESA = int(os.environ.get("ATTESA", 560)); SCADENZA = int(os.environ.get("SCADENZA", 1500))

def scrivi(f, t): q = f.with_suffix(".tmp"); q.write_text(t, encoding="utf-8"); q.rename(f)

def cliente(cart, nome):
    if not (Path(cart) / nome).is_dir(): print(f"ERRORE: '{nome}' non è un giocatore di questa partita. Nomi validi: {', '.join(sorted(x.name for x in Path(cart).glob('*') if x.is_dir())) or 'nessuno, la partita non è ancora iniziata'}. Risposta non inviata."); return
    d = Path(cart) / nome; fine = time.time() + ATTESA
    testo = "" if sys.stdin.isatty() or not select.select([sys.stdin], [], [], .3)[0] else sys.stdin.read().strip()
    def ultima(): return max((int(f.stem[1:]) for f in d.glob("q*.txt")), default=0)
    n = ultima()
    if testo:
        if not n or (d / f"ok{n}.txt").exists(): print("Nessuna domanda aperta: la risposta è stata ignorata.")
        else:
            (d / f"err{n}.txt").unlink(missing_ok=True); scrivi(d / f"r{n}.txt", testo)
            while time.time() < fine:
                if (d / f"ok{n}.txt").exists(): break
                if (d / f"err{n}.txt").exists(): print("RISPOSTA NON VALIDA:", (d / f"err{n}.txt").read_text(), "\nCorreggi e rispondi di nuovo alla stessa domanda."); return
                time.sleep(.2)
    while time.time() < fine:
        n = ultima()
        if n and not (d / f"ok{n}.txt").exists(): print((d / f"q{n}.txt").read_text(encoding="utf-8")); return
        time.sleep(.3)
    print("ANCORA IN ATTESA degli altri giocatori. Riesegui lo stesso comando senza risposta.")

if len(sys.argv) > 1 and sys.argv[1] == "gioca": cliente(sys.argv[2], sys.argv[3]); sys.exit()

from simula_partita import *
from simula_partita import Partita, tipo
SEGRETO = re.compile(r" ?\*\([^*]*\)\*")
RISPOSTE = ("Querela", "Conferenza stampa")
AIUTO = """Azioni (campo "scelta"):
  comizio TEMA +1|-1 · campagna · raccolta fondi · fondi neri · estero POTENZA (massimo 3 coperti) · lobby POTENZA +1|-1 (2 monete)
  indagine NOME corruzione|esteri · indagine riforme · dossier (1) · contatto (costo variabile) · assistenza GRUPPO non Sereno (3) · infiltra GRUPPO (1; se è già Arrabbiato scoppia la protesta)
Giocate libere, prima dell'azione (poi ti viene richiesta l'azione):
  scandalo NOME_CARTA > BERSAGLIO · usa Direttore di giornale > TEMA +1, TEMA -1 · usa Agente dei servizi > NOME"""

class Tavolo(Partita):
    automi = False
    def __init__(p, seme, cart, maxleg):
        super().__init__(seme); p.maxleg = maxleg; p.cart = Path(cart); p.ind = {g: 0 for g in p.g}; p.nq = {g: 0 for g in p.g}
        p.posta = {g: [] for g in p.g}; p.note_priv = {g: [] for g in p.g}; p.chat = []; p.ult_m = []; p.saltate = Counter(); p.scelta_strat = False
        f = p.cart / "risposte.jsonl"; p.rip = {}       # partita interrotta: si rigioca con le risposte già date
        if f.exists():
            for i, l in enumerate(f.read_text(encoding="utf-8").splitlines()): j = json.loads(l); p.rip[j["g"], j["n"]] = (i, j["r"])
        for g in p.g: (p.cart / g.nome).mkdir(parents=True, exist_ok=True)
    def chi(p, s):
        for g in p.g:
            if g.nome.lower() == s.strip().lower(): return g
        raise ValueError(f"giocatore sconosciuto: {s!r}")
    # --- viste
    def stato(p, g):
        v = p.v; o = [f"Temi: {', '.join(f'{t} {v[t]}' for t in TEMI)} | Economia {v['Economia']}, Immigrazione {v['Immigrazione']} | Dipendenza: {', '.join(f'{x} {v[x]}' for x in POT)}"]
        o.append("Gruppi: " + ", ".join(f"{q} {UMORI[u]}{' (se peggiora ancora, protesta)' if u == 2 else ''}" for q, u in p.um.items()))
        if getattr(p, "reg", None): o.append("Registro: " + " | ".join(f"T{i+1} " + " ".join(f"{t[:3]}{r[t]}" for t in TEMI) for i, r in enumerate(p.reg)))
        if p.premier: o.append(f"Governo: {p.premier} premier" + (f", {p.alleato} alleato" if p.alleato else "") + f". Stabilità {p.stab}" + (" (CADUTO)" if p.caduto else ""))
        o.append(f"TV di Stato: {p.tv or 'di nessuno'}")
        for h in p.g:
            o.append(f"  {h}: consenso {h.cons}, monete {h.mon}, PV {h.pv}, Voti incassati {h.voti}, segnalini Corruzione {len(h.cor)}, Esteri {len(h.est)}, Scandali {len(h.sca)}, Contatti {len(h.con)}")
        if p.annunciati: o.append("Eventi annunciati: " + "; ".join(f"{EVE[c][1]}: {EVE[c][2]}" for _, c in p.annunciati))
        o.append(f"SEGRETO TUO — Strategia: {'da scegliere' if p.scelta_strat else f'{g.strat} ({STRAT[g.strat]}), matura dal turno {g.da + 1}'}. Corruzione: {g.cor or 'nessuna'}. Esteri: {', '.join(g.est) or 'nessuno'}. Scandali: {', '.join(g.sca) or 'nessuno'}. Contatti: {', '.join(g.con) or 'nessuno'}. Manovre: {dict(Counter(g.man))}.")
        k = [f"{h}: Corruzione {h_v}" for h in p.g if h is not g and (h_v := g.visti[h.i][:len(h.cor)])] + [f"{h}: Esteri {', '.join(g.visti_e[h.i])}" for h in p.g if h is not g and g.visti_e[h.i] and h.est]
        if k: o.append("Segnalini altrui che conosci: " + "; ".join(k))
        return "\n".join(o)
    def novita(p, g):
        r = []
        for l in p.log[p.ind[g]:]:
            for x in l.split("\n"):
                if x.startswith("|") and x.endswith("** |") and "Strategia" not in x: r.append("Spoglio (Strategia, consenso, Voti già incassati, punti della Strategia, Voti totali): " + x); continue
                if not x.strip() or x.startswith(("|", "> ", "Economia ")) or "scelte in segreto" in x: continue
                r.append(SEGRETO.sub("", x))
        p.ind[g] = len(p.log); o = "\n".join(r); m = p.posta[g] + p.note_priv[g]; p.posta[g], p.note_priv[g] = [], []
        return (f"--- COSA È SUCCESSO ---\n{o}\n" if o else "") + ("--- MESSAGGI E NOTE PER TE ---\n" + "\n".join(m) + "\n" if m else "")
    # --- domande
    def chiedi(p, dom):
        """dom: {giocatore: (testo, controllo, ripiego)}. Tutti rispondono in parallelo."""
        ap, ris, vecchie = {}, {}, []
        for g in dom:
            if (g.nome, p.nq[g] + 1) in p.rip: vecchie.append((*p.rip[g.nome, p.nq[g] + 1], g))
        for _, _, g in vecchie: p.novita(g)
        for _, j, g in sorted(vecchie, key=lambda x: x[0]):
            p.nq[g] += 1
            if j is None: ris[g] = dom[g][2]; continue
            dai, pr = p.regali(g, j); ris[g] = dom[g][1](str(j.get("scelta", "")).strip()); p.extra(g, j, dai, pr)
        for g, (t, _, _) in dom.items():
            if g in ris: continue
            p.nq[g] += 1; n = p.nq[g]
            scrivi(p.cart / g.nome / f"q{n}.txt", f"===== {g.nome.upper()} · {p.dove()} · domanda {n} =====\n{p.novita(g)}--- SITUAZIONE ---\n{p.stato(g)}\n--- DOMANDA ---\n{t}"); ap[g] = n
        t0 = time.time()
        while ap:
            for g, n in list(ap.items()):
                d = p.cart / g.nome; f = d / f"r{n}.txt"
                if f.exists():
                    s = f.read_text(encoding="utf-8"); f.unlink()
                    try:
                        try: j = json.loads(s)
                        except json.JSONDecodeError as e: raise ValueError(f"JSON non valido ({e})")
                        if not isinstance(j, dict): raise ValueError("serve un oggetto JSON")
                        dai, pr = p.regali(g, j)
                        ris[g] = dom[g][1](str(j.get("scelta", "")).strip())
                    except Exception as e: scrivi(d / f"err{n}.txt", str(e)); continue
                    p.registra(g, n, j); p.extra(g, j, dai, pr); scrivi(d / f"ok{n}.txt", "ok"); del ap[g]
                elif time.time() - t0 > SCADENZA: ris[g] = dom[g][2]; p.saltate[g.nome] += 1; p.registra(g, n, None); scrivi(d / f"ok{n}.txt", "scaduta"); del ap[g]
            time.sleep(.02)
        p.salva(); return ris
    def registra(p, g, n, j):
        with open(p.cart / "risposte.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps({"g": g.nome, "n": n, "r": j}, ensure_ascii=False) + "\n")
    def regali(p, g, j):
        dai = {p.chi(k): int(v) for k, v in (j.get("dai") or {}).items()}
        if any(v <= 0 for v in dai.values()) or g in dai or sum(dai.values()) > g.mon: raise ValueError("monete da dare non valide")
        return dai, {p.chi(k): str(v) for k, v in (j.get("privato") or {}).items()}
    def extra(p, g, j, dai, pr):
        if j.get("dico"):
            m = str(j["dico"])[:600]; p.log.append(f"- 💬 **{g}:** «{m}»")
        for h, m in pr.items(): p.posta[h].append(f"[privato da {g}] {m[:600]}"); p.log.append(f" *({g} a {h}, in privato: «{m[:600].replace('*', '')}»)*")
        for h, n in dai.items(): g.mon -= n; h.mon += n; p.log.append(f"- {g} dà {mon(n)} a {h}.")
        if j.get("penso"): p.log.append(f" *(Pensiero di {g}: {str(j['penso'])[:500].replace('*', '')})*")
    def uno(p, g, t, ctl, rip): return p.chiedi({g: (t, ctl, rip)})[g]
    def sino(p, g, t, rip=False):
        def c(s):
            if s.lower() in ("sì", "si"): return True
            if s.lower() == "no": return False
            raise ValueError('rispondi "sì" o "no"')
        return p.uno(g, t + ' (scelta: "sì" o "no")', c, rip)
    def tra(p, op, g=None):
        m = {str(o).lower(): o for o in op}
        def c(s):
            if s.lower() in m: return m[s.lower()]
            raise ValueError("scelta non ammessa; opzioni: " + ", ".join(map(str, op)))
        return c
    def dove(p): return ["Campagna iniziale", "Prima legislatura", "Seconda legislatura", "Terza legislatura"][getattr(p, "leg", 0)] + f", turno {getattr(p, 'turno', 0)}"
    def salva(p): 
        if p.file: scrivi(Path(p.file), "\n".join(p.log) + "\n")
    # --- decisioni
    def strategie(p):
        p.scelta_strat = True; m = {g: p.due_strat(g) for g in p.g}
        for g in p.g: g.strat, g.da = m[g][0], 0
        p.scelta_strat = True
        r = p.chiedi({g: (f"Scegli la tua Strategia segreta tra: {m[g][0]}, {m[g][1]}.", p.tra(m[g]), m[g][0]) for g in p.g})
        p.scelta_strat = False
        for g in p.g: g.strat = r[g]; p.mz["strat"].insert(0, m[g][1] if r[g] == m[g][0] else m[g][0])
    def ripesca(p, g, a): return p.sino(g, f"Hai pescato due Strategie uguali: {a}. Vuoi mostrarle a tutti, rimescolarle nel mazzo e pescarne altre due? Con \"no\" tieni {a}.")
    def pesca_strat(p, h):
        n, a = p.mz["strat"].pop(), h.strat
        h.strat = p.uno(h, f"Hai mostrato {a} e hai incassato i Voti maturati. Hai pescato {n}. Quale tieni? (se sono uguali, rispondi comunque)", p.tra((a, n)), a)
        p.mz["strat"].insert(0, n if h.strat == a else a); h.da = len(p.reg); return h.strat
    def reazioni(p, re_, c, colpa, tg):
        def ctl(g):
            def f(s):
                w = s.split(); a = w[0].capitalize() if w else ""
                if a == "Incolpare":
                    if colpa == "Nessuna": return [a, None]
                    h = p.chi(w[-1])
                    if h is g: raise ValueError("non puoi incolpare te")
                    return [a, h]
                if a not in ("Insabbiare", "Aiutare", "Cavalcare"): raise ValueError("Insabbiare, Aiutare, Cavalcare oppure Incolpare NOME")
                if a == "Aiutare" and g.mon < 3: raise ValueError("servono 3 monete")
                return [a, None]
            return f
        t = f"Reazione segreta all'evento «{EVE[c][1]}» (effetto già applicato). Danno: {EVE[c][3]} → bersaglio: {', '.join(map(str, tg)) or ('la Stabilità del governo' if EVE[c][3].startswith('Stab') else 'nessuno')}. Colpa: {colpa}. Aiutare costa 3 monete e dà +2 consensi, ma +1 a testa se aiutate in tre o più. Scelta: Insabbiare, Aiutare, Cavalcare oppure Incolpare NOME{' (con Colpa: nessuna non ha effetto)' if colpa == 'Nessuna' else ''}."
        return p.chiedi({g: (t, ctl(g), ["Cavalcare", None]) for g in p.g})
    def usa(p, g, carta, x):
        t = {"Procuratore compiacente": f"Il tuo Incolpare contro {x} sta fallendo.", "Cronista d'inchiesta": f"{x} ha archiviato l'accusa con un Magistrato.", "Conferenza stampa": "L'accusa contro di te è fondata.", "Querela": f"L'accusa di {x} contro di te è infondata."}[carta]
        return p.sino(g, f"{t} Usi {carta}?")
    def magistrato(p, h, g, c, ok): return p.sino(h, f"{g} ti accusa con {c}. Prima di mostrare le prove, usi Magistrato amico per archiviare? (se non lo usi, l'accusa " + (f"dipende dalla pesca a caso tra i tuoi Esteri: probabilità che sia fondata {p.prob_est(h, c):.0%})" if p.usa_esteri(c) and 'Corruzione' not in ACC_T[c][0] else f"risulterà {'FONDATA' if ok else 'INFONDATA'})"), ok)
    def scegli_contatto(p, g, k):
        if len(k) < 2: return k
        x = p.uno(g, f"Hai pescato 2 Contatti: {k[0]}, {k[1]}. Quale tieni?", p.tra(k), k[0]); return [x, k[1] if x == k[0] else k[0]]
    def scandali(p, fine=False):
        if not fine: return
        puo = lambda g: (not g.giocata and any(c not in RISPOSTE for c in g.sca)) or {"Direttore di giornale", "Agente dei servizi"} & set(g.con)
        passati = set()
        while any(puo(g) and g not in passati for g in p.g):
          for g in p.ordine():
            while g not in passati and puo(g):
                r = p.uno(g, 'Ultima finestra prima delle Conseguenze (si chiude quando tutti passano di seguito). Vuoi giocare uno Scandalo o un Contatto? Scelta: "passo", "scandalo CARTA > BERSAGLIO", "usa Direttore di giornale > TEMA +1, TEMA -1", "usa Agente dei servizi > NOME". Bersagli particolari: Cambio di agenda > "TEMA +1", "TEMA -1" o "annunciato NOME EVENTO"; Opinione volubile e Donazione misteriosa: nessun bersaglio; Memoria corta > nome dell\'Accusa.',
                          lambda s: None if s.lower() == "passo" else p.libera(g, s), None)
                if r is None: passati.add(g); break
                r(); passati.clear()
    def contatti(p): pass
    def libera(p, g, s):
        """Controlla una giocata libera e restituisce la funzione che la esegue."""
        a, _, b = s.partition(">"); a, b = a.strip(), b.strip()
        if a.lower().startswith("usa "):
            c = next((x for x in g.con if x.lower() == a[4:].strip().lower()), None)
            if c == "Agente dei servizi":
                h = p.chi(b)
                if h is g: raise ValueError("scegli un avversario")
                def f(): g.con.remove(c); p.sc["con"].append(c); p.note_priv[g].append(f"La Strategia di {h} è {h.strat}."); p.L(f"- {g} usa *Agente dei servizi* e guarda la Strategia di {h} *({h.strat})*; {p.corrompi(g)}.")
                return f
            if c == "Direttore di giornale":
                m = re.findall(r"(Paura|Rabbia|Fiducia|Ignoranza)\s*([+-])\s*1", b, re.I)
                if len(m) != 2 or m[0][0].lower() == m[1][0].lower(): raise ValueError("indica due temi diversi, es. Paura +1, Rabbia -1")
                def f(): g.con.remove(c); p.sc["con"].append(c); p.L(f"- {g} usa *Direttore di giornale*: " + ", ".join(p.muovi(t.capitalize(), int(q + '1')) for t, q in m) + f"; {p.corrompi(g)}.")
                return f
            raise ValueError("puoi usare così solo Direttore di giornale o Agente dei servizi, se li hai")
        if not a.lower().startswith("scandalo "): raise ValueError("comando non riconosciuto")
        nudo = lambda x: re.sub(r"[«»!\"' ]", "", x.lower())
        c = next((x for x in g.sca if nudo(x) == nudo(a[9:])), None)
        if not c: raise ValueError("non hai questa carta")
        if g.giocata: raise ValueError("hai già giocato uno Scandalo in questo turno")
        if c in RISPOSTE: raise ValueError("è una Risposta: ti verrà chiesta al momento giusto")
        if c in ACC_S or c in ACC_T:
            h = p.chi(b)
            if h is g or h.accusato: raise ValueError(f"{h} non è un bersaglio valido (ha già subito un'accusa in questo turno, o sei tu)")
            if c in ACC_T and not ("Corruzione" in ACC_T[c][0] and h.cor or ("Corruzione" not in ACC_T[c][0] or "Estero" in ACC_T[c][0]) and h.est): raise ValueError("non ha segnalini coperti")
            if c == "Doppio gioco" and len(h.est) < 2: raise ValueError("servono almeno 2 segnalini Esteri coperti")
            return lambda: p.accusa(g, h, c)
        if c in ("Macchina del fango", "Fonte anonima", "Talpa"):
            h = p.chi(b)
            if h is g or (c == "Talpa" and not h.sca) or (c == "Fonte anonima" and not h.ncop()): raise ValueError("bersaglio non valido")
        if c == "Cambio di agenda" and not (m := re.match(r"(Paura|Rabbia|Fiducia|Ignoranza)\s*([+-])\s*1$", b, re.I)) and not (ann := next((e for e in p.annunciati if nudo(b) == nudo("annunciato" + EVE[e[1]][1])), None)): raise ValueError('bersaglio: "TEMA +1", "TEMA -1" o "annunciato NOME EVENTO"' + (" (in attesa: " + ", ".join(EVE[e[1]][1] for e in p.annunciati) + ")" if p.annunciati else ""))
        if c == "Memoria corta" and not (x := next((y for y in p.sc["sca"] if nudo(y) == nudo(b) and (y in ACC_S or y in ACC_T)), None)): raise ValueError("indica un'Accusa negli scarti: " + ", ".join(sorted({y for y in p.sc["sca"] if y in ACC_S or y in ACC_T})))
        def f():
            g.sca.remove(c); g.giocata = True
            if c == "Macchina del fango": d = p.dado(); t = f"contro {h}, dado {d}: " + (p.dc(g, -1) if d < 3 else p.dc(h, -2))
            elif c == "Donazione misteriosa": d = p.dado(); g.mon += d; t = f"dado {d}, riceve {mon(d)}" + (f" e {p.corrompi(g)}" if d == 6 else "")
            elif c == "Fonte anonima":
                z = [("Corruzione", x) for x in h.cor] + [("Estero", e) for e in h.est]; z = p.R.sample(z, min(2, len(z)))
                for k, w in z: (g.visti[h.i].append(w) if k == "Corruzione" and len(g.visti[h.i]) < len(h.cor) else g.visti_e[h.i].add(w) if k == "Estero" else 0)
                p.note_priv[g].append(f"Fonte anonima su {h}: {z}"); t = f"guarda {len(z)} segnalini di {h} *({', '.join(f'{k} {x}' for k, x in z)})*"
            elif c == "Talpa": y = p.R.choice(h.sca); h.sca.remove(y); g.sca.append(y); p.note_priv[g].append(f"Hai preso {y}"); t = f"prende una carta a caso dalla mano di {h} *({y})*"
            elif c == "Cambio di agenda":
                if not m: e = ann; p.annunciati.remove(e); p.sc["eve"].append(e[1]); t = f"scarta l'evento annunciato {EVE[e[1]][1]}"
                else: t = p.muovi(m[1].capitalize(), int(m[2] + "1"))
            elif c == "Opinione volubile": 
                d = p.dado(); q = GRUPPI[d-1]; v = p.uno(g, f"Opinione volubile: il dado indica {q}, ora {UMORI[p.um[q]]}. Migliora o peggiora?", p.tra(("migliora", "peggiora")), "migliora")
                t = f"dado {d}, " + p.umore(q, -1 if v == "migliora" else 1)
            elif c == "Memoria corta": p.sc["sca"].remove(x); g.sca.append(x); t = f"riprende *{x}* dagli scarti"
            p.sc["sca"].append(c); p.L(f"- {g} gioca *{c}*: {t}.")
        return f
    def piazza(p): p.naz = Counter(); super().piazza()
    def azione(p, g, fatti):
        def ctl(s):
            r = p.leggi_azione(g, s, fatti)
            if r[0] == "a" and tipo(r[1]) in fatti: raise ValueError("hai già fatto questa azione in questo turno: scegline una diversa")
            return r
        rip = next(y for y in (("a", "campagna", 0), ("a", "fondi", 0), ("a", "comizio+", STRAT[g.strat])) if tipo(y[1]) not in fatti)
        while True:
            r = p.uno(g, f"Tocca a te: azione di piazza n. {p.naz[g] + 1} di {3 if g is p.premier and not p.caduto else 2}. Contatto costa {p.costo()}. Nello stesso turno non puoi ripetere un'azione{'; già fatte: ' + ', '.join(sorted(fatti)) if fatti else ''}.\n" + AIUTO, ctl, rip)
            if r[0] == "a": break
            r[1]()
        _, a, x = r; p.naz[g] += 1; fatti.add(tipo(a))
        if a == "indagine_est": g.mon -= 1 + p.intercett; e = p.R.choice(x.est); g.visti_e[x.i].add(e); t = f"Indagine sugli Esteri di {x}, paga {1 + p.intercett} *({e})*"
        elif a == "indagine_rif": g.mon -= 1 + p.intercett; t = f"Indagine sulle riforme scartate, paga {1 + p.intercett} *({', '.join(RIF[c][1] for c in p.scarti_gov)})*"
        else: t = p.esegui(g, a, x, fatti)
        if "*(" in t: p.note_priv[g].append("Risultato della tua azione: " + t)
        return t
    def leggi_azione(p, g, s, fatti):
        if s.lower().startswith(("scandalo ", "usa ")): return ("libera", p.libera(g, s))
        w = s.replace("+ 1", "+1").replace("- 1", "-1").split(); k = w[0].lower() if w else ""; ci = 1 + p.intercett
        def paga(n):
            if g.mon < n: raise ValueError(f"servono {mon(n)}, ne hai {g.mon}")
        def segno():
            if w[-1] not in ("+1", "-1"): raise ValueError("indica +1 o -1")
            return w[-1][0]
        nome = lambda l, i=1: next((y for y in l if len(w) > i and y.lower() == w[i].lower()), None)
        if k == "comizio":
            t = nome(TEMI)
            if not t: raise ValueError("tema non valido")
            return ("a", "comizio" + segno(), t)
        if k == "campagna": return ("a", "campagna", 0)
        if k in ("fondi", "raccolta", "neri"):
            r = " ".join(w).lower()
            if r in ("neri", "fondi neri"): return ("a", "neri", 0)
            if r in ("fondi", "raccolta", "raccolta fondi"): return ("a", "fondi", 0)
            raise ValueError('scrivi "raccolta fondi" oppure "fondi neri"')
        if k == "estero":
            x = nome(POT)
            if not x: raise ValueError("indica Cina, Russia, USA o Israele")
            if p.leg == p.maxleg: raise ValueError("nell'ultima legislatura non si firmano nuovi accordi")
            if len(g.est) >= 3: raise ValueError("hai già 3 accordi coperti, il massimo")
            if g.est.count(x) >= 2: raise ValueError("hai già usato i tuoi due segnalini di questa potenza")
            return ("a", "estero", x)
        if k == "lobby":
            x = nome(POT); paga(2); q = segno()
            if not x: raise ValueError("potenza non valida")
            return ("a", "lobby" + q, x)
        if k == "indagine":
            paga(ci)
            if len(w) > 1 and w[1].lower() == "riforme":
                if not p.scarti_gov: raise ValueError("nessuna riforma scartata da guardare")
                return ("a", "indagine_rif", 0)
            h = p.chi(w[1] if len(w) > 1 else ""); e = len(w) > 2 and w[2].lower().startswith("est")
            if h is g or not (h.est if e else h.cor): raise ValueError("nessun segnalino coperto di quel tipo")
            return ("a", "indagine_est" if e else "indagine", h)
        if k == "dossier": paga(1); return ("a", "dossier", 0)
        if k == "contatto":
            paga(p.costo())
            if len(g.con) >= 3: raise ValueError("hai già 3 Contatti")
            return ("a", "contatto", p.costo())
        if k in ("assistenza", "infiltra", "infiltrazione"):
            x = nome(GRUPPI); paga(3 if k == "assistenza" else 1)
            if not x: raise ValueError("gruppo non valido")
            if k == "assistenza" and not p.um[x]: raise ValueError("quel gruppo è già Sereno: l'Assistenza vale solo per un gruppo Preoccupato o Arrabbiato")
            return ("a", "assistenza" if k == "assistenza" else "infiltra", x)
        raise ValueError("azione non riconosciuta")
    def rif(p, c): return f"{RIF[c][1]} ({c}): {RIF[c][2]}" + (f" [se sabotata: {RIF[c][3]}]" if RIF[c][3] != "-" else "")
    def lascia(p, A): return p.sino(A, "Inizio fase Governo. Sei l'alleato: lasci la coalizione (-2 consensi per te, Stabilità -3)?")
    def proposta(p, P, A, m, ok):
        p.ult_m = m
        if A: p.note_priv[A].append(f"Riforme pescate da {P}: " + " / ".join(p.rif(c) for c in m))
        if not ok: return ok
        c = p.uno(P, "Riforme pescate:\n" + "\n".join("  " + p.rif(c) for c in m) + "\nQuale proponi? (scelta: il codice, es. R12). Se vuoi, commenta con \"dico\": puoi anche mentire.", p.tra(ok), ok[0])
        return [c] + [x for x in ok if x != c]
    def vuole_veto(p, A, c): return p.sino(A, f"{p.premier} vuole proporre {p.rif(c)}. Usi il tuo unico veto della legislatura?")
    def fake_news(p, u): return p.uno(u, "Fake news: hai meno consenso di tutti. Quale tema sale di 1?", p.tra(("Paura", "Rabbia")), "Rabbia")
    def scarta(p, g): return p.uno(g, f"Hai {len(g.sca)} carte Scandalo, il massimo è 4. Quale scarti? {', '.join(g.sca)}", p.tra(g.sca), g.sca[0])
    def segnalino(p, g, carta, op):
        if len(op) == 1: return op[0]
        m = {" ".join(map(str, o)) if isinstance(o, tuple) else str(o): o for o in op}
        return m[p.uno(g, f"Effetto di {p.rif(carta)}. Su quale tuo segnalino lo applichi? scelta: {', '.join(m)}.", p.tra(m), next(iter(m)))]
    def fiducia(p, P, c, si): return p.sino(P, f"Hai proposto {p.rif(c)}. Poni la QUESTIONE DI FIDUCIA (una sola per legislatura)? Il tuo voto vale doppio e, se passa, niente Manovre; se non passa, anche in parità, il governo cade.")
    def golden(p, P, pot): return p.uno(P, "Golden power: quale potenza colpisci?", p.tra(POT), pot)
    def voti(p, c, si, t):
        p.scarti_gov = [x for x in p.ult_m if x != c]; d = f"Riforma proposta: {p.rif(c)}" + (f" Potenza colpita: {t.split()[0]}." if c == "R23" else "")
        if p.fid_ora: d += f"\nQUESTIONE DI FIDUCIA: il voto di {p.premier} vale doppio; se la riforma non passa, anche in parità, il governo cade."
        def tratta(g): return lambda s: (p.libera(g, s), s)[1] if s.lower().startswith(("scandalo ", "usa ")) else s
        r = p.chiedi({g: (d + "\nTRATTATIVA prima del voto: puoi parlare (\"dico\", \"privato\") e dare monete (\"dai\"). Le promesse non vincolano. scelta: \"ok\", oppure gioca subito uno Scandalo o un Contatto (\"scandalo CARTA > BERSAGLIO\", \"usa CONTATTO > ...\").", tratta(g), "ok") for g in p.g})
        for g in p.ordine():
            if r[g].lower().startswith(("scandalo ", "usa ")):
                try: f = p.libera(g, r[g])          # un'altra giocata può averla resa impossibile
                except ValueError as e: p.note_priv[g].append(f"La tua giocata non è più possibile e la carta ti resta: {e}"); continue
                f()
        def ctl(g):
            def f(s):
                v = s.lower() in ("sì", "si")
                if not v and s.lower() != "no": raise ValueError('"sì" o "no"')
                return v
            return f
        r = p.chiedi({g: (d + "\nVOTO PALESE: sì o no? (se la riforma è attuata, chi vota sì dall'opposizione guadagna 1 consenso solo se è l'unico partito d'opposizione a farlo; in parità è rinviata e chi ha votato no perde 1 consenso, come premier e alleato)", ctl(g), False) for g in p.g})
        return {g for g in p.g if r[g]}
    def parlamentare(p, g, si, S, N): return p.sino(g, f"I voti sono {S} sì e {N} no (tu hai votato {'sì' if si else 'no'}). {"QUESTIONE DI FIDUCIA: se i sì non superano i no, il governo cade." if p.fid_ora else "Passa solo con più sì che no. In parità è rinviata (-1 consenso a premier, alleato e chi ha votato no); con più no è respinta (premier e alleato -1 consenso, Stabilità -1)."} Usi Parlamentare in vendita per aggiungere un voto dalla tua parte (peschi un segnalino Corruzione)?")
    def manovre_scelte(p, c): return p.chiedi({g: (f"Approvata: {p.rif(c)}\nATTUAZIONE SEGRETA: quale Manovra giochi? Hai {dict(Counter(g.man))}. Fallisce se i Sabotaggi sono più dei Sostegni; in parità è attuata.", p.tra(sorted(set(g.man))), "Neutrale" if "Neutrale" in g.man else g.man[0]) for g in p.g})
    def coalizioni(p, co):
        if p.leg == p.maxleg: return []
        for k in (1, 2): p.chiedi({g: (f"ELEZIONI: trattativa {k} di 2 per le coalizioni (massimo 2 partiti, vince la somma dei Voti). Parla con \"dico\" e \"privato\", o dai monete. scelta: \"ok\".", lambda s: s, "ok") for g in p.g})
        co = []
        for giro in (1, 2):
            lib = [g for g in p.g if not any(g in c for c in co)]
            if len(lib) < 2: break
            r = p.chiedi({g: (f"Dichiarazione {giro} di 2: con chi ti allei? Liberi: {', '.join(str(x) for x in lib if x is not g)}. La coalizione nasce solo se vi scegliete a vicenda. scelta: NOME o \"solo\".", (lambda g: lambda s: None if s.lower() == "solo" else p.tra([x for x in lib if x is not g])(s))(g), None) for g in lib})
            for g in lib:
                h = r[g]
                if h and r.get(h) is g and p.g.index(g) < p.g.index(h): co.append((g, h))
            p.L(f"- Dichiarazioni {giro}: " + ", ".join(f"{g} → {r[g] or 'solo'}" for g in lib) + ".")
        return co

if __name__ == "__main__":
    cart, seme = sys.argv[2], int(sys.argv[3]); p = Tavolo(seme, cart, int(sys.argv[4]) if len(sys.argv) > 4 else 3); p.file = sys.argv[5] if len(sys.argv) > 5 else None
    p.gioca(); p.salva()
    for g in p.g: p.nq[g] += 1; scrivi(p.cart / g.nome / f"q{p.nq[g]}.txt", "PARTITA FINITA\n" + p.novita(g) + "\n".join(f"{x}: {x.pv} PV" for x in p.g) + f"\nVince {p.vince}. Non servono altre risposte: scrivi ora il tuo rapporto finale.")
    print("Finita. Vince", p.vince, "| risposte scadute:", dict(p.saltate))
