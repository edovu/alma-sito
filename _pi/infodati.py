#!/usr/bin/env python3
"""Infodati: il report di un giorno di Alma (cacce, fughe, cacciatori, level up), costruito al momento.

Legge in sola lettura il database del kit alma-stats (alma_stats.db, scritto dal bot con AlmaStats.log
nello stesso punto in cui manda i messaggi nel canale di log). Solo libreria standard.

Ascolta su 127.0.0.1:8092; nginx inoltra /infodati/ a questo servizio.
  GET /infodati/               elenco dei giorni con dati
  GET /infodati/oggi           il giorno di oggi (ora italiana)
  GET /infodati/AAAA-MM-GG     il report di quel giorno (oggi: si aggiorna da solo ogni minuto)

Impostazioni (variabili d'ambiente):
  ALMA_STATS_DB     percorso di alma_stats.db                       (predefinito /var/lib/alma-stats/alma_stats.db)
  INFODATI_PORT     porta                                           (predefinita 8092)
  INFODATI_NOMI     tutti | nessuno: nomi dei giocatori nel report  (predefinito tutti)

Prova da terminale, senza server:  python3 infodati.py 2026-12-14 > prova.html
"""
import html, json, os, re, sqlite3, statistics, sys, threading, time
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

try:
    from zoneinfo import ZoneInfo
    ROMA = ZoneInfo("Europe/Rome")
except Exception:  # manca il pacchetto tzdata
    ROMA = timezone(timedelta(hours=1))

DB = os.environ.get("ALMA_STATS_DB", "/var/lib/alma-stats/alma_stats.db")
HOST, PORT = "127.0.0.1", int(os.environ.get("INFODATI_PORT", "8092"))
NOMI = os.environ.get("INFODATI_NOMI", "tutti").strip().lower()
BASE = "/infodati/"
MOSTRI_PER_CICLO = 100
EVENTI_NASCOSTI = ("Backup",)          # tipi di evento che non compaiono (troppi e poco utili)
GIORNI = ("lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica")
MESI = ("gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre")
E = html.escape


# ---------------------------------------------------------------- formati
def nf(x, dec=0):
    if x is None:
        return "–"
    s = f"{x:,.{dec}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return s


def pct(x, dec=1):
    return "–" if x is None else nf(x, dec) + "%"


def ora(ts):
    return datetime.fromtimestamp(ts, ROMA).strftime("%H:%M")


def durata(s):
    if s is None:
        return "–"
    s = int(s)
    return f"{s // 60} min {s % 60:02d} s" if s >= 60 else f"{s} s"


def pl(n, uno, tanti):
    return f"{n} {uno if n == 1 else tanti}"


def pos(c, n):
    return f"ciclo {c} #{n}"


def titolo_giorno(g):
    return f"{GIORNI[g.weekday()]} {g.day} {MESI[g.month - 1]} {g.year}"


def limiti(g):
    i = datetime(g.year, g.month, g.day, tzinfo=ROMA)
    f = i + timedelta(days=1)
    f = datetime(f.year, f.month, f.day, tzinfo=ROMA)          # cambio dell'ora legale
    return int(i.timestamp()), int(f.timestamp())


def oggi():
    return datetime.now(ROMA).date()


class Nomi:
    """Con INFODATI_NOMI=nessuno i giocatori diventano «Cacciatore 1, 2…» (in ordine di danno del giorno)."""
    def __init__(self, ordine):
        self.m = {n: (n if NOMI != "nessuno" else f"Cacciatore {i + 1}") for i, n in enumerate(ordine)}

    def __call__(self, n):
        return E(self.m.get(n, n if NOMI != "nessuno" else "un cacciatore"))


# ---------------------------------------------------------------- dati
def connetti():
    c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True, timeout=10)
    c.row_factory = sqlite3.Row
    return c


def giorni_con_dati(con):
    out = defaultdict(lambda: dict(uccisioni=0, fughe=0, ultimo=None))
    for r in con.execute("select ts, ciclo, numero, esito from cacce where not evocato order by ts, id"):
        g = datetime.fromtimestamp(r["ts"], ROMA).date(); d = out[g]
        d["uccisioni"] += r["esito"] == "uccisione"; d["fughe"] += r["esito"] == "fuga"; d["ultimo"] = (r["ciclo"], r["numero"])
    gioc = defaultdict(set)
    for r in con.execute("select ts, giocatore from attacchi"):
        gioc[datetime.fromtimestamp(r[0], ROMA).date()].add(r[1])
    for g in out:
        out[g]["giocatori"] = len(gioc.get(g, ()))
    return dict(sorted(out.items(), reverse=True))


def dati_giorno(con, g):
    da, al = limiti(g)
    cacce = [dict(r) for r in con.execute("select * from cacce where ts>=? and ts<? order by ts, id", (da, al))]
    evocati = [h for h in cacce if h["evocato"]]
    cacce = [h for h in cacce if not h["evocato"]]
    ids = {h["id"] for h in cacce}
    att = defaultdict(list)
    for r in con.execute("select * from attacchi where ts>=? and ts<? + 3600 order by ts, id", (da, al)):
        if r["caccia_id"] in ids:
            att[r["caccia_id"]].append(dict(r))
    premi = [dict(r) for r in con.execute("select * from ricompense where ts>=? and ts<? order by ts, id", (da, al))]
    eventi = [dict(r) for r in con.execute("select * from eventi where ts>=? and ts<? order by ts, id", (da, al))
              if r["tipo"] not in EVENTI_NASCOSTI]
    errori = con.execute("select count(*) from grezzi where tipo='errore' and ts>=? and ts<?", (da, al)).fetchone()[0]
    prima = con.execute("select ciclo, numero from cacce where not evocato and ts<? order by ts desc, id desc limit 1", (da,)).fetchone()
    ultimo_dato = con.execute("select max(ts) from grezzi").fetchone()[0]
    record_prima = con.execute("select max(posizione) from cacce where not evocato and ts<?", (da,)).fetchone()[0]
    return dict(g=g, da=da, al=al, cacce=cacce, evocati=evocati, att=att, premi=premi, eventi=eventi, errori=errori,
                prima=tuple(prima) if prima else None, ultimo_dato=ultimo_dato, record_prima=record_prima,
                livelli=level_up(con, da, al), con=con)


SOLO_LIVELLI = "coalesce(json_extract(dettagli, '$.tipo'), 'livello') = 'livello'"


def equipaggiamento(con, al, chi):
    """Per ogni cacciatore attivo nel giorno (chi: {nome: id Discord o None}) l'ultima istantanea dell'equipaggiamento
    prima della fine del giorno: righe build con dettagli.tipo = 'equip' e dettagli.pezzi = [{slot, nome, set, tier}]."""
    out = {}
    for n, u in chi.items():
        r = None
        if u:
            r = con.execute("select dettagli from build where json_extract(dettagli, '$.tipo')='equip' and json_extract(dettagli, '$.utente') in (?, ?) "
                            "and ts<? order by ts desc, id desc limit 1", (u, int(u) if str(u).isdigit() else u, al)).fetchone()
        if not r:
            r = con.execute("select dettagli from build where json_extract(dettagli, '$.tipo')='equip' and giocatore=? and ts<? "
                            "order by ts desc, id desc limit 1", (n, al)).fetchone()
        if r:
            try:
                d = json.loads(r[0])
                out[n] = [x for x in d.get("pezzi") or [] if isinstance(x, dict) and x.get("nome")]
            except (ValueError, TypeError):
                pass
    return out


def level_up(con, da, al):
    """Salite di livello del giorno, dalla tabella build: il bot chiama AlmaStats.build(nome, livello, utente=<id Discord>)
    a ogni salita. Il cacciatore si riconosce dall'id Discord (dettagli.utente), che collega anche il nome a quello
    degli attacchi (attacchi.utente); senza id, dal nome. Livello di partenza: l'ultimo prima del giorno, se c'è,
    altrimenti il primo del giorno meno 1."""
    q = ("select ts, giocatore, livello, json_extract(dettagli, '$.utente') as u from build "
         f"where livello is not null and {SOLO_LIVELLI} and ts>=? and ts<? order by ts, id")
    out = {}
    for r in con.execute(q, (da, al)):
        u = str(r["u"]) if r["u"] is not None else None
        k = ("u", u) if u else ("n", r["giocatore"])
        if k not in out:
            if u:
                p = con.execute(f"select livello from build where livello is not null and {SOLO_LIVELLI} and json_extract(dettagli, '$.utente') in (?, ?) "
                                "and ts<? order by ts desc, id desc limit 1", (u, int(u) if u.isdigit() else u, da)).fetchone()
                nome = con.execute("select giocatore from attacchi where utente=? order by ts desc, id desc limit 1", (u,)).fetchone()
            else:
                p = con.execute(f"select livello from build where giocatore=? and livello is not null and {SOLO_LIVELLI} and ts<? order by ts desc, id desc limit 1",
                                (r["giocatore"], da)).fetchone()
                nome = None
            out[k] = dict(nome=nome[0] if nome else r["giocatore"], da=p[0] if p else r["livello"] - 1, a=r["livello"], ts=r["ts"])
        out[k]["a"] = max(out[k]["a"], r["livello"]); out[k]["ts"] = r["ts"]
    return {v["nome"]: v for v in out.values() if v["a"] > v["da"]}


def ultimi_giorni(con, g, n=14):
    """Uccisioni e fughe degli n giorni fino a g compreso: [(giorno, uccisioni, fughe)]."""
    da, _ = limiti(g - timedelta(days=n - 1)); _, al = limiti(g)
    c = defaultdict(lambda: [0, 0])
    for r in con.execute("select ts, esito from cacce where not evocato and ts>=? and ts<? and esito in ('uccisione','fuga')", (da, al)):
        c[datetime.fromtimestamp(r["ts"], ROMA).date()][r["esito"] == "fuga"] += 1
    return [(g - timedelta(days=i), *c[g - timedelta(days=i)]) for i in range(n - 1, -1, -1)]


def riassunto(D):
    """I numeri del giorno, anche per il confronto con il giorno prima."""
    cacce, att = D["cacce"], D["att"]
    k = [h for h in cacce if h["esito"] == "uccisione"]; f = [h for h in cacce if h["esito"] == "fuga"]
    cacciatori_k = [len({a["giocatore"] for a in att[h["id"]]}) for h in k]
    attivi = {a["giocatore"] for v in att.values() for a in v}
    return dict(uccisioni=len(k), fughe=len(f), interrotte=sum(h["esito"] == "interrotta" for h in cacce),
                in_corso=next((h for h in reversed(cacce) if h["esito"] == "in corso"), None),
                fughe_su_100=round(100 * len(f) / (len(k) + len(f)), 1) if k or f else None,
                posizioni_perse=sum(h["posizioni_perse"] for h in f),
                cacciatori_medi=round(statistics.fmean(cacciatori_k), 1) if cacciatori_k else None,
                attivi=len(attivi), durata=statistics.median([h["fine"] - h["ts"] for h in k if h["fine"]]) if k else None,
                danno=sum(a["danno"] for v in att.values() for a in v),
                record=max(cacce, key=lambda h: h["posizione"]) if cacce else None)


# ---------------------------------------------------------------- grafici (SVG fatti qui, senza librerie)
def asse_ore(w, h, m, x):
    s = []
    for o in range(0, 25, 3):
        X = x(o * 3600)
        s.append(f'<line x1="{X:.1f}" x2="{X:.1f}" y1="{m}" y2="{h - 22}" class="griglia"/>'
                 f'<text x="{X:.1f}" y="{h - 6}" text-anchor="middle" class="asse">{o:02d}:00</text>')
    return "".join(s)


def patch_del_giorno(D):
    """Eventi "Patch X.Y" del giorno, ognuno con il confronto con la versione precedente ("0.11.6 → 0.11.7")."""
    out = []
    for e in D["eventi"]:
        if not e["tipo"].startswith("Patch "):
            continue
        v = e["tipo"][6:].strip()
        r = D["con"].execute("select tipo from eventi where tipo like 'Patch %' and tipo<>? and ts<? order by ts desc, id desc limit 1",
                             (e["tipo"], e["ts"])).fetchone()
        out.append(dict(e, versione=v, confronto=f'{r[0][6:].strip()} → {v}' if r else v))
    return out


def grafico_posizione(D):
    cacce = D["cacce"]
    if not cacce:
        return ""
    W, H, ML, MR, MT = 760, 260, 70, 12, 12
    t0 = D["da"]; x = lambda ts: ML + (ts - t0) / 86400 * (W - ML - MR)
    pv = [h["posizione"] for h in cacce] + ([(D["prima"][0] - 1) * MOSTRI_PER_CICLO + D["prima"][1]] if D["prima"] else [])
    lo, hi = min(pv), max(pv); lo, hi = (lo - 1, hi + 1) if hi - lo < 4 else (lo, hi)
    y = lambda p: MT + (hi - p) / (hi - lo) * (H - MT - 28)
    s = [f'<svg viewBox="0 0 {W} {H}" class="graf" role="img" aria-label="Posizione della gilda durante il giorno">', asse_ore(W, H, MT, x)]
    passo = max(1, round((hi - lo) / 5))
    for p in range(lo, hi + 1, passo):
        c, n = (p - 1) // MOSTRI_PER_CICLO + 1, (p - 1) % MOSTRI_PER_CICLO + 1
        s.append(f'<line x1="{ML}" x2="{W - MR}" y1="{y(p):.1f}" y2="{y(p):.1f}" class="griglia"/><text x="{ML - 6}" y="{y(p) + 4:.1f}" text-anchor="end" class="asse">C{c} #{n}</text>')
    p0 = (D["prima"][0] - 1) * MOSTRI_PER_CICLO + D["prima"][1] if D["prima"] else cacce[0]["posizione"]
    s.append(f'<line x1="{ML}" x2="{W - MR}" y1="{y(p0):.1f}" y2="{y(p0):.1f}" class="partenza"><title>Partenza del giorno: {pos((p0 - 1) // MOSTRI_PER_CICLO + 1, (p0 - 1) % MOSTRI_PER_CICLO + 1)}</title></line>'
             f'<text x="{W - MR - 4}" y="{y(p0) - 5:.1f}" text-anchor="end" class="asse">partenza</text>')
    ultimo_x, riga = -999, 0
    for e in patch_del_giorno(D):
        X = x(e["ts"]); dx, ancora = (4, "start") if X < W - MR - 110 else (-4, "end")
        riga = riga + 1 if X - ultimo_x < 130 else 0; ultimo_x = X
        s.append(f'<line x1="{X:.1f}" x2="{X:.1f}" y1="{MT}" y2="{H - 28}" class="patch"><title>{ora(e["ts"])} · patch {E(e["confronto"])}'
                 + (f': {E(e["testo"])}' if e["testo"] else "") + '</title></line>'
                 f'<text x="{X + dx:.1f}" y="{H - 34 - 13 * riga}" text-anchor="{ancora}" class="asse pv">{E(e["confronto"])}</text>')
    punti = " ".join(f'{x(h["ts"]):.1f},{y(h["posizione"]):.1f}' for h in cacce)
    s.append(f'<polyline points="{punti}" class="linea"/>')
    for h in cacce:
        if h["esito"] == "fuga":
            s.append(f'<circle cx="{x(h["ts"]):.1f}" cy="{y(h["posizione"]):.1f}" r="4.5" class="fuga"><title>{ora(h["ts"])} · fuga di {E(h["mostro"])} ({pos(h["ciclo"], h["numero"])}), −{h["posizioni_perse"]} posizioni</title></circle>')
    rec = max(cacce, key=lambda h: (h["posizione"], -h["ts"]))
    X, Y = x(rec["ts"]), y(rec["posizione"])
    s.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="6" class="record"><title>Record del giorno: {pos(rec["ciclo"], rec["numero"])} alle {ora(rec["ts"])}</title></circle>'
             + (f'<text x="{X - 10:.1f}" y="{max(Y + 4, MT + 10):.1f}" text-anchor="end" class="asse rec">record {pos(rec["ciclo"], rec["numero"])}</text>' if X > ML + 140 else
              f'<text x="{X + 10:.1f}" y="{max(Y + 4, MT + 10):.1f}" class="asse rec">record {pos(rec["ciclo"], rec["numero"])}</text>'))
    s.append("</svg>")
    return "".join(s)


def grafico_giorni(G, g):
    """Uccisioni e fughe degli ultimi giorni, il giorno del report evidenziato."""
    if not any(a + b for _, a, b in G):
        return ""
    W, H, ML, MR, MT = 380, 200, 34, 8, 12
    mx = max(a + b for _, a, b in G) or 1
    bw = (W - ML - MR) / len(G); y = lambda v: MT + (1 - v / mx) * (H - MT - 28)
    s = [f'<svg viewBox="0 0 {W} {H}" class="graf piccolo" role="img" aria-label="Uccisioni e fughe per giorno">']
    for v in sorted({0, mx // 2, mx}):
        s.append(f'<line x1="{ML}" x2="{W - MR}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="griglia"/><text x="{ML - 5}" y="{y(v) + 4:.1f}" text-anchor="end" class="asse">{v}</text>')
    for i, (d, a, b) in enumerate(G):
        X = ML + i * bw; 
        if d == g:
            s.append(f'<rect x="{X:.1f}" y="{MT}" width="{bw:.1f}" height="{y(0) - MT:.1f}" class="sel"/>')
        t = f'{GIORNI[d.weekday()][:3]} {d.day}/{d.month} · {pl(a, "uccisione", "uccisioni")}, {pl(b, "fuga", "fughe")}'
        if a:
            s.append(f'<rect x="{X + 2:.1f}" y="{y(a):.1f}" width="{bw - 4:.1f}" height="{y(0) - y(a):.1f}" class="b-ucc"><title>{t}</title></rect>')
        if b:
            s.append(f'<rect x="{X + 2:.1f}" y="{y(a + b):.1f}" width="{bw - 4:.1f}" height="{y(a) - y(a + b):.1f}" class="b-fuga"><title>{t}</title></rect>')
        if (len(G) - 1 - i) % 2 == 0 or d == g:
            s.append(f'<text x="{X + bw / 2:.1f}" y="{H - 6}" text-anchor="middle" class="asse{" rec" if d == g else ""}">{d.day}/{d.month}</text>')
    s.append("</svg>")
    return "".join(s)


def grafico_ore(D):
    per = defaultdict(lambda: [0, 0])
    for h in D["cacce"]:
        o = datetime.fromtimestamp(h["ts"], ROMA).hour
        if h["esito"] == "uccisione":
            per[o][0] += 1
        elif h["esito"] == "fuga":
            per[o][1] += 1
    if not per:
        return ""
    W, H, ML, MR, MT = 760, 200, 40, 12, 12
    mx = max(a + b for a, b in per.values()) or 1
    bw = (W - ML - MR) / 24; y = lambda v: MT + (1 - v / mx) * (H - MT - 28)
    s = [f'<svg viewBox="0 0 {W} {H}" class="graf" role="img" aria-label="Uccisioni e fughe per ora">']
    for v in sorted({0, mx // 2, mx}):
        s.append(f'<line x1="{ML}" x2="{W - MR}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="griglia"/><text x="{ML - 6}" y="{y(v) + 4:.1f}" text-anchor="end" class="asse">{v}</text>')
    for o in range(24):
        X = ML + o * bw; a, b = per.get(o, (0, 0))
        if a:
            s.append(f'<rect x="{X + 2:.1f}" y="{y(a):.1f}" width="{bw - 4:.1f}" height="{y(0) - y(a):.1f}" class="b-ucc"><title>{o:02d}:00–{o:02d}:59 · {a} uccision{"e" if a == 1 else "i"}</title></rect>')
        if b:
            s.append(f'<rect x="{X + 2:.1f}" y="{y(a + b):.1f}" width="{bw - 4:.1f}" height="{y(a) - y(a + b):.1f}" class="b-fuga"><title>{o:02d}:00–{o:02d}:59 · {b} fug{"a" if b == 1 else "he"}</title></rect>')
        if o % 3 == 0:
            s.append(f'<text x="{X:.1f}" y="{H - 6}" text-anchor="middle" class="asse">{o:02d}:00</text>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------- pagine
CSS = """
:root{color-scheme:light dark;--bg:#f6eedc;--fg:#2a2118;--mu:#6b5235;--li:#d9c7a3;--pa:#efe3c8;--ac:#9a5416;--ok:#3a8a5b;--ko:#b4472a;--li2:#2b6f6b;--ti:#6b3f12}
@media(prefers-color-scheme:dark){:root{--bg:#15100b;--fg:#f1e6cf;--mu:#b19d80;--li:#4a3926;--pa:#251c13;--ac:#e0a944;--ok:#5cc08e;--ko:#e0674a;--li2:#4fb3ad;--ti:#f5cf7a}}
h1,h2,h3,header b{font-family:Cinzel,'Trajan Pro',Georgia,serif;letter-spacing:.02em;color:var(--ti)}header{background:linear-gradient(180deg,#2a1c0f,#18110b);border-bottom:1px solid #4a3926;max-width:none!important;padding-left:max(1rem,calc(50% - 29rem))!important;padding-right:max(1rem,calc(50% - 29rem))!important}header b{color:#f5cf7a}header a{color:#c9a46a}.carta,.lato{background:linear-gradient(180deg,var(--pa),var(--bg))}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 Barlow,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
header,main{max-width:60rem;margin:auto;padding:.7rem 1rem}header{display:flex;flex-wrap:wrap;gap:.3rem 1.1rem;align-items:baseline;border-bottom:1px solid var(--li)}
header b{margin-right:auto}a{color:var(--ac)}h1{font-size:1.6rem;line-height:1.2;margin:1rem 0 .2rem}h2{font-size:1.15rem;margin:2rem 0 .4rem}
.sub{color:var(--mu);margin:0 0 1rem}.nav{display:flex;gap:1rem;flex-wrap:wrap;margin:.4rem 0 1rem}.live{color:var(--ok);font-weight:600}
.carte{display:grid;grid-template-columns:repeat(auto-fill,minmax(10.5rem,1fr));gap:.6rem}.carta{background:var(--pa);border:1px solid var(--li);border-radius:8px;padding:.55rem .75rem}
.carta .n{font-size:1.45rem;font-weight:700;line-height:1.2}.carta .t{font-size:.8rem;color:var(--mu)}.carta .d{font-size:.78rem;color:var(--mu)}
.su{color:var(--ok)}.giu{color:var(--ko)}p.testo{max-width:46rem}
.tab{overflow-x:auto}table{border-collapse:collapse;font-size:.85rem;margin:.4rem 0}th,td{text-align:right;padding:.28rem .6rem;border-bottom:1px solid var(--li);white-space:nowrap}
th{color:var(--mu);font-weight:600}th:first-child,td:first-child,td.l,th.l{text-align:left}tbody tr:nth-child(even){background:var(--pa)}
.graf{width:100%;min-width:520px;height:auto;display:block}.griglia{stroke:var(--li);stroke-width:1}.asse{fill:var(--mu);font-size:11px}
.linea{fill:none;stroke:var(--li2);stroke-width:2;stroke-linejoin:round}.fuga{fill:var(--ko);stroke:var(--bg);stroke-width:1.5}
.partenza{stroke:var(--mu);stroke-width:1.5}.record{fill:var(--ac);stroke:var(--bg);stroke-width:2}.rec{fill:var(--ac);font-weight:700}
.patch{stroke:var(--ok);stroke-width:5;opacity:.22}.pv{fill:var(--ok);font-weight:600}
.sel{fill:var(--ac);opacity:.12}.graf.piccolo{min-width:300px}
.riga{display:grid;grid-template-columns:minmax(0,2fr) minmax(14rem,1fr);gap:1rem;align-items:start}
.due{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:1rem;align-items:start}
.barra{display:grid;grid-template-columns:9rem 1fr 3.2rem;align-items:center;gap:.5rem;margin:.22rem 0;font-size:.85rem}
.barra .lbl{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.barra .b{height:.9rem;background:var(--li2);border-radius:3px;min-width:2px}.barra .v{color:var(--mu);text-align:right}
.lato{background:var(--pa);border:1px solid var(--li);border-radius:8px;padding:.6rem .85rem;font-size:.9rem}.lato p{margin:.2rem 0 .55rem}.lato p:last-child{margin-bottom:0}
.lato h3{font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--mu);margin:0 0 .3rem}
.riga>*,.due>*{min-width:0}@media(max-width:52rem){.riga,.due{grid-template-columns:1fr}}.b-ucc{fill:var(--ok)}.b-fuga{fill:var(--ko)}
.leg{font-size:.8rem;color:var(--mu)}.leg i{display:inline-block;width:.8rem;height:.8rem;border-radius:2px;margin:0 .3rem 0 .8rem;vertical-align:-1px}
.e-ok{color:var(--ok)}.e-ko{color:var(--ko)}.nota{font-size:.8rem;color:var(--mu)}details summary{cursor:pointer;color:var(--ac);margin:.4rem 0}
"""


def pagina(titolo, corpo, aggiorna=False):
    return (f'<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'{"<meta http-equiv=refresh content=60>" if aggiorna else ""}<meta name="robots" content="noindex">'
            f'<title>{E(titolo)} · Infodati · Alma</title><style>{CSS}</style></head><body>'
            f'<header><b>Alma · Infodati</b><a href="/">Home</a><a href="/wiki/">Codex</a><a href="/forgia/">Forgia</a><a href="{BASE}">Tutti i giorni</a></header>'
            f'<main>{corpo}</main></body></html>')


def tabella(intest, righe, sx=1):
    th = "".join(f'<th{" class=l" if i < sx else ""}>{h}</th>' for i, h in enumerate(intest))
    tr = "".join("<tr>" + "".join(f'<td{" class=l" if i < sx else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in righe)
    return f'<div class="tab"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def carta(numero, testo, dett=""):
    return f'<div class="carta"><div class="n">{numero}</div><div class="t">{testo}</div>{f"<div class=d>{dett}</div>" if dett else ""}</div>'


def confronto(oggi_v, ieri_v, meglio_se_alto=True, dec=0, suff=""):
    if oggi_v is None or ieri_v is None:
        return ""
    d = oggi_v - ieri_v
    if abs(d) < 10 ** -dec / 2:
        return "come il giorno prima"
    buono = (d > 0) == meglio_se_alto
    return f'<span class="{"su" if buono else "giu"}">{"+" if d > 0 else "−"}{nf(abs(d), dec)}{suff}</span> sul giorno prima'


def report(con, g):
    D = dati_giorno(con, g); R = riassunto(D)
    ieri = riassunto(dati_giorno(con, g - timedelta(days=1)))
    att, cacce = D["att"], D["cacce"]
    vivo = g == oggi()
    # giocatori, in ordine di danno
    P = defaultdict(lambda: dict(cacce=set(), attacchi=0, danno=0, critici=0, armi=Counter(), xp=0, zenny=0, quasi_soli=0))
    for h in cacce:
        dh = Counter()
        for a in att[h["id"]]:
            p = P[a["giocatore"]]; p["cacce"].add(h["id"]); p["attacchi"] += 1; p["danno"] += a["danno"]; p["critici"] += a["critico"]
            p["armi"][a["arma"] or a["tipo_arma"]] += 1; dh[a["giocatore"]] += a["danno"]
        if h["esito"] == "uccisione" and dh:
            n, v = dh.most_common(1)[0]
            if v >= .95 * sum(dh.values()):
                P[n]["quasi_soli"] += 1
    for r in D["premi"]:
        if r["giocatore"] in P or r["giocatore"]:
            P[r["giocatore"]]["xp"] += r["xp"] or 0; P[r["giocatore"]]["zenny"] += r["zenny"] or 0
    ordine = sorted(P, key=lambda n: -P[n]["danno"]); N = Nomi(ordine)
    tot = R["danno"] or 1

    s = [f'<h1>{titolo_giorno(g).capitalize()}</h1>']
    prec, succ = g - timedelta(days=1), g + timedelta(days=1)
    s.append(f'<div class="nav"><a href="{BASE}{prec.isoformat()}">← {prec.day} {MESI[prec.month - 1]}</a>'
             + (f'<a href="{BASE}{succ.isoformat()}">{succ.day} {MESI[succ.month - 1]} →</a>' if succ <= oggi() else "")
             + (f'<a href="{BASE}oggi">Oggi</a>' if not vivo else "") + '</div>')
    if vivo:
        s.append(f'<p class="sub"><span class="live">● In corso.</span> Dati fino alle {ora(D["ultimo_dato"]) if D["ultimo_dato"] else "–"}; la pagina si aggiorna da sola ogni minuto.</p>')
    else:
        s.append('<p class="sub">Report del giorno intero, dalle 00:00 alle 24:00 (ora italiana).</p>')
    if not cacce:
        s.append('<p class="testo">In questo giorno non ci sono cacce registrate.</p>' + (
            f'<p class="nota">I dati registrati arrivano fino al {datetime.fromtimestamp(D["ultimo_dato"], ROMA).strftime("%d/%m/%Y %H:%M")}.</p>' if D["ultimo_dato"] else ""))
        return pagina(titolo_giorno(g), "".join(s), vivo)

    # in breve, a parole
    inizio = D["prima"] or (cacce[0]["ciclo"], cacce[0]["numero"]); fine = (cacce[-1]["ciclo"], cacce[-1]["numero"])
    dp = ((fine[0] - 1) * MOSTRI_PER_CICLO + fine[1]) - ((inizio[0] - 1) * MOSTRI_PER_CICLO + inizio[1])
    frasi = [f'La gilda è {"partita" if not vivo else "partita"} dal <b>{pos(*inizio)}</b> ed {"è arrivata" if not vivo else "ora è"} al <b>{pos(*fine)}</b>'
             f' ({"+" if dp >= 0 else "−"}{pl(abs(dp), "posizione", "posizioni")}), con <b>{R["uccisioni"]}</b> {"uccisione" if R["uccisioni"] == 1 else "uccisioni"} e <b>{R["fughe"]}</b> {"fuga" if R["fughe"] == 1 else "fughe"}.']
    salti = [e for e in D["eventi"] if e["tipo"] == "Salto"]
    for e in salti:
        frasi.append(f'Alle {ora(e["ts"])} c\'è stato un salto: {E(e["testo"][:1].lower() + e["testo"][1:])}.')
    if R["record"] and (R["record"]["ciclo"], R["record"]["numero"]) != fine:
        frasi.append(f'Il punto più lontano del giorno è stato il {pos(R["record"]["ciclo"], R["record"]["numero"])}.')
    if ordine:
        p0 = P[ordine[0]]
        frasi.append(f'Il danno più alto è di <b>{N(ordine[0])}</b> ({pct(100 * p0["danno"] / tot)} del totale, {pl(len(p0["cacce"]), "caccia", "cacce")})'
                     + (f'; {pl(p0["quasi_soli"], "uccisione", "uccisioni")} quasi da solo' if p0["quasi_soli"] else "") + ".")
    peggio = Counter((h["ciclo"], h["numero"], h["mostro"]) for h in cacce if h["esito"] == "fuga").most_common(1)
    if peggio and peggio[0][1] > 1:
        (c, n, m), v = peggio[0]
        frasi.append(f'Il mostro più duro è stato <b>{E(m)}</b> ({pos(c, n)}): {v} fughe.')
    if R["in_corso"] and vivo:
        h = R["in_corso"]
        frasi.append(f'Adesso c\'è <b>{E(h["mostro"])}</b> ({pos(h["ciclo"], h["numero"])}, {nf(h["hp"])} HP), apparso alle {ora(h["ts"])}.')
    s.append(f'<p class="testo">{" ".join(frasi)}</p>')
    rec = R["record"]; nuovo_rec = D["record_prima"] is not None and rec["posizione"] > D["record_prima"]

    s.append('<div class="carte">' + "".join([
        carta(R["uccisioni"], "uccisioni", confronto(R["uccisioni"], ieri["uccisioni"])),
        carta(R["fughe"], "fughe", f'{pct(R["fughe_su_100"])} delle cacce · {confronto(R["fughe_su_100"], ieri["fughe_su_100"], False, 1, " punti")}' if R["fughe_su_100"] is not None else ""),
        carta(R["posizioni_perse"], "posizioni perse nelle fughe"),
        carta(R["attivi"], "cacciatori attivi", confronto(R["attivi"], ieri["attivi"])),
        carta(nf(R["cacciatori_medi"], 1), "cacciatori per uccisione", confronto(R["cacciatori_medi"], ieri["cacciatori_medi"], True, 1)),
        carta(durata(R["durata"]), "durata tipica di un'uccisione", "valore centrale"),
        carta(nf(R["danno"]), "danno totale"),
        carta(len(D["evocati"]), "mostri evocati", "esclusi dai numeri"),
        carta(pos(rec["ciclo"], rec["numero"]), "record del giorno", f'alle {ora(rec["ts"])}' + (' · <span class="su">record di sempre</span>' if nuovo_rec else "")),
        carta(sum(v["a"] - v["da"] for v in D["livelli"].values()), "level up", pl(len(D["livelli"]), "cacciatore", "cacciatori") if D["livelli"] else "nessuno registrato"),
    ]) + "</div>")

    # posizione: grafico e, a fianco, l'analisi a parole
    a = []
    pi_ = (inizio[0] - 1) * MOSTRI_PER_CICLO + inizio[1]
    a.append(f'<p>Partenza dal <b>{pos(*inizio)}</b> (linea sottile), {"ora" if vivo else "fine giornata"} al <b>{pos(*fine)}</b>: '
             + (f'<span class="su">+{pl(dp, "posizione", "posizioni")}</span>' if dp > 0 else f'<span class="giu">−{pl(-dp, "posizione", "posizioni")}</span>' if dp < 0 else "stessa posizione") + '.</p>')
    sopra = rec["posizione"] - pi_
    a.append(f'<p><b>Record del giorno</b>: {pos(rec["ciclo"], rec["numero"])} alle {ora(rec["ts"])}'
             + (f', {pl(sopra, "posizione", "posizioni")} sopra la partenza' if sopra > 0 else "")
             + ('. <span class="su">È anche il record di sempre</span>' + (f' (prima: {pos((D["record_prima"] - 1) // MOSTRI_PER_CICLO + 1, (D["record_prima"] - 1) % MOSTRI_PER_CICLO + 1)})' if D["record_prima"] else "")
                if nuovo_rec else (f'; il record di sempre è {pos((D["record_prima"] - 1) // MOSTRI_PER_CICLO + 1, (D["record_prima"] - 1) % MOSTRI_PER_CICLO + 1)}, {pl(D["record_prima"] - rec["posizione"], "posizione", "posizioni")} più avanti' if D["record_prima"] else ""))
             + '.</p>')
    fu = [h for h in cacce if h["esito"] == "fuga"]
    if fu:
        g_ = max(fu, key=lambda h: h["posizioni_perse"])
        a.append(f'<p>{pl(len(fu), "fuga", "fughe")} hanno fatto perdere <b>{pl(R["posizioni_perse"], "posizione", "posizioni")}</b>'
                 + (f'; la più pesante alle {ora(g_["ts"])}: {E(g_["mostro"])}, −{g_["posizioni_perse"]}' if g_["posizioni_perse"] else "") + '.</p>')
    else:
        a.append('<p>Nessuna fuga: la gilda non ha mai perso terreno.</p>')
    perora = Counter(datetime.fromtimestamp(h["ts"], ROMA).hour for h in cacce if h["esito"] == "uccisione")
    ore_att = len({datetime.fromtimestamp(h["ts"], ROMA).hour for h in cacce})
    if R["uccisioni"] and ore_att:
        a.append(f'<p>Ritmo: {nf(R["uccisioni"] / ore_att, 1)} uccisioni per ora di gioco ({pl(ore_att, "ora", "ore")} con almeno una caccia).</p>')
    s.append('<h2>Dove è arrivata la gilda</h2><div class="riga"><div><div class="tab">' + grafico_posizione(D) + '</div>'
             + '<p class="leg"><i style="background:var(--li2)"></i>posizione (ciclo e mostro)<i style="background:var(--ko);border-radius:50%"></i>fuga'
             + '<i style="background:var(--ac);border-radius:50%"></i>record del giorno<i style="background:var(--mu);height:3px;vertical-align:3px"></i>partenza'
             + ('<i style="background:var(--ok);opacity:.35;width:5px"></i>patch' if patch_del_giorno(D) else '') + '</p></div>'
             + '<div class="lato"><h3>In breve</h3>' + "".join(a) + '</div></div>')

    # cacce per ora e per giorno, con l'analisi
    G = ultimi_giorni(con, g)
    a = []
    if perora:
        o, n = perora.most_common(1)[0]
        a.append(f'<p>L\'ora più attiva: <b>{o:02d}:00–{o:02d}:59</b>, con {pl(n, "uccisione", "uccisioni")}.</p>')
    ore = sorted({datetime.fromtimestamp(h["ts"], ROMA).hour for h in cacce})
    buchi = [(x0 + 1, x1) for x0, x1 in zip(ore, ore[1:]) if x1 - x0 > 2]
    if buchi:
        b0, b1 = max(buchi, key=lambda t: t[1] - t[0])
        a.append(f'<p>La pausa più lunga: nessuna caccia dalle {b0:02d}:00 alle {b1:02d}:00.</p>')
    passati = [(d, k, f) for d, k, f in G[:-1] if k + f]
    if passati:
        med = statistics.fmean(k for _, k, _ in passati)
        a.append(f'<p>Negli altri giorni (ultime due settimane) la media è di <b>{nf(med, 1)}</b> uccisioni al giorno: '
                 + f'questo giorno è <span class="{"su" if R["uccisioni"] >= med else "giu"}">{"sopra" if R["uccisioni"] >= med else "sotto"}</span>'
                 + f' ({R["uccisioni"]}{" finora" if vivo else ""}).</p>')
        best = max(G, key=lambda t: t[1])
        if best[0] == g and len(passati) > 1:
            a.append('<p>È il giorno con più uccisioni delle ultime due settimane.</p>')
        fpast = [100 * f / (k + f) for _, k, f in passati]
        if R["fughe_su_100"] is not None and fpast:
            mf = statistics.fmean(fpast)
            a.append(f'<p>Fughe: {pct(R["fughe_su_100"])} delle cacce, contro una media del {pct(mf)}.</p>')
    s.append('<div class="due"><div><h2>Cacce per ora</h2><div class="tab">' + grafico_ore(D) + '</div></div>'
             + '<div><h2>Cacce per giorno</h2><div class="tab">' + grafico_giorni(G, g) + '</div></div></div>'
             + '<p class="leg"><i style="background:var(--ok)"></i>uccisioni<i style="background:var(--ko)"></i>fughe<i style="background:var(--ac);opacity:.35"></i>giorno del report</p>'
             + ('<div class="lato"><h3>In breve</h3>' + "".join(a) + '</div>' if a else ""))

    # giocatori
    righe = []
    for n in ordine:
        p = P[n]
        if not p["attacchi"]:
            continue
        arma = p["armi"].most_common(1)[0][0] if p["armi"] else "–"
        righe.append((N(n), len(p["cacce"]), nf(p["attacchi"]), nf(p["danno"]), pct(100 * p["danno"] / tot), nf(p["danno"] / p["attacchi"]),
                      pct(100 * p["critici"] / p["attacchi"], 0), E(arma), nf(p["xp"]), nf(p["zenny"]), p["quasi_soli"] or "–"))
    s.append('<h2>Cacciatori</h2>' + tabella(["Cacciatore", "Cacce", "Attacchi", "Danno", "Quota", "Colpo medio", "Critici", "Arma più usata", "XP", "Zenny", "Uccisioni quasi da solo"], righe)
             + '<p class="nota">XP e Zenny sono quelli delle ricompense del giorno (uccisioni, ricerche, spedizioni, Market…). '
             + '“Quasi da solo”: almeno il 95% del danno di un\'uccisione.</p>')

    # level up
    L = D["livelli"]
    s.append('<h2>Level up di oggi</h2>' if vivo else '<h2>Level up del giorno</h2>')
    if L:
        ordl = sorted(L, key=lambda n: (-(L[n]["a"] - L[n]["da"]), -L[n]["a"]))
        tot_l = sum(v["a"] - v["da"] for v in L.values())
        s.append(f'<p class="testo">{pl(len(L), "cacciatore è salito", "cacciatori sono saliti")} di livello, per un totale di <b>{pl(tot_l, "livello", "livelli")}</b>. '
                 f'Il più veloce: <b>{N(ordl[0])}</b>, +{L[ordl[0]]["a"] - L[ordl[0]]["da"]} (dal {L[ordl[0]]["da"]} al {L[ordl[0]]["a"]}).</p>'
                 + tabella(["Cacciatore", "Da", "A", "Livelli", "Ultimo alle"], [(N(n), L[n]["da"], L[n]["a"], f'+{L[n]["a"] - L[n]["da"]}', ora(L[n]["ts"])) for n in ordl]))
    else:
        s.append('<p class="testo">Nessuna salita di livello registrata.</p>')

    # armi: tipologia più usata
    TA = defaultdict(lambda: dict(attacchi=0, danno=0, gioc=set(), armi=Counter()))
    TP = defaultdict(Counter)   # cacciatore -> attacchi per tipologia
    for h in cacce:
        for x in att[h["id"]]:
            t = x["tipo_arma"] or "–"; T = TA[t]
            T["attacchi"] += 1; T["danno"] += x["danno"]; T["gioc"].add(x["giocatore"]); T["armi"][x["arma"] or t] += 1; TP[x["giocatore"]][t] += 1
    if TA:
        princ = Counter(c.most_common(1)[0][0] for c in TP.values())
        tot_a = sum(T["attacchi"] for T in TA.values()) or 1
        ord_t = sorted(TA, key=lambda t: -TA[t]["attacchi"])
        mx = TA[ord_t[0]]["attacchi"]
        barre = "".join(f'<div class="barra"><span class="lbl">{E(t)}</span><span class="b" style="width:{100 * TA[t]["attacchi"] / mx:.1f}%"></span>'
                        f'<span class="v">{pct(100 * TA[t]["attacchi"] / tot_a, 0)}</span></div>' for t in ord_t[:10])
        t0, t1 = ord_t[0], ord_t[1] if len(ord_t) > 1 else None
        a = [f'<p>La tipologia più usata è <b>{E(t0)}</b>: {pct(100 * TA[t0]["attacchi"] / tot_a)} degli attacchi, '
             f'{pl(len(TA[t0]["gioc"]), "cacciatore", "cacciatori")}.</p>']
        if t1:
            a.append(f'<p>Seguono {E(t1)} ({pct(100 * TA[t1]["attacchi"] / tot_a)})'
                     + (f' e {E(ord_t[2])} ({pct(100 * TA[ord_t[2]]["attacchi"] / tot_a)})' if len(ord_t) > 2 else "") + '.</p>')
        dmax = max(TA, key=lambda t: TA[t]["danno"] / max(1, TA[t]["attacchi"]) if TA[t]["attacchi"] >= 20 else 0)
        if TA[dmax]["attacchi"] >= 20:
            a.append(f'<p>Il colpo medio più alto (almeno 20 attacchi) è con <b>{E(dmax)}</b>: {nf(TA[dmax]["danno"] / TA[dmax]["attacchi"])} danni.</p>')
        arma_top = Counter({k: v for T in TA.values() for k, v in T["armi"].items()}).most_common(1)
        if arma_top:
            a.append(f'<p>L\'arma singola più usata: <b>{E(arma_top[0][0])}</b> ({nf(arma_top[0][1])} attacchi).</p>')
        righe = [(E(t), len(TA[t]["gioc"]), princ.get(t, 0) or "–", nf(TA[t]["attacchi"]), pct(100 * TA[t]["attacchi"] / tot_a), pct(100 * TA[t]["danno"] / tot),
                  nf(TA[t]["danno"] / TA[t]["attacchi"]), E(TA[t]["armi"].most_common(1)[0][0])) for t in ord_t]
        s.append('<h2>Armi più usate</h2><div class="riga"><div>' + barre + '</div><div class="lato"><h3>In breve</h3>' + "".join(a) + '</div></div>'
                 + tabella(["Tipologia", "Cacciatori", "Principale per", "Attacchi", "Quota", "Quota danno", "Colpo medio", "Arma più usata"], righe)
                 + '<p class="nota">«Principale per»: per quanti cacciatori è la tipologia con cui hanno attaccato di più nel giorno.</p>')

    # armature: pezzi e set più usati (dalle istantanee dell'equipaggiamento mandate dal bot)
    chi = {}
    for v in att.values():
        for x in v:
            chi.setdefault(x["giocatore"], x["utente"] if (x["utente"] or "").isdigit() else None)
    EQ = equipaggiamento(D["con"], D["al"], chi)
    s.append('<h2>Armature più usate</h2>')
    if EQ:
        SET_ = defaultdict(lambda: dict(pezzi=0, gioc=set())); PZ = Counter()
        for n, pezzi in EQ.items():
            for x in pezzi:
                st = x.get("set") or "–"; SET_[st]["pezzi"] += 1; SET_[st]["gioc"].add(n)
                PZ[(x["nome"], x.get("tier"))] += 1
        ord_s = sorted(SET_, key=lambda k: (-SET_[k]["pezzi"], -len(SET_[k]["gioc"])))
        mx = SET_[ord_s[0]]["pezzi"]
        barre = "".join(f'<div class="barra"><span class="lbl">{E(k)}</span><span class="b" style="width:{100 * SET_[k]["pezzi"] / mx:.1f}%"></span>'
                        f'<span class="v">{SET_[k]["pezzi"]}</span></div>' for k in ord_s[:10])
        k0 = ord_s[0]; tp = sum(v["pezzi"] for v in SET_.values()) or 1
        a = [f'<p>Il set più indossato è <b>{E(k0)}</b>: {pl(SET_[k0]["pezzi"], "pezzo", "pezzi")} ({pct(100 * SET_[k0]["pezzi"] / tp, 0)}) '
             f'su {pl(len(SET_[k0]["gioc"]), "cacciatore", "cacciatori")}.</p>']
        (pn, pt), pv = PZ.most_common(1)[0]
        a.append(f'<p>Il pezzo più usato: <b>{E(pn)}{f" T{pt}" if pt else ""}</b> ({pl(pv, "cacciatore", "cacciatori")}).</p>')
        a.append(f'<p>Equipaggiamento noto per {pl(len(EQ), "cacciatore", "cacciatori")} su {len(chi)} attivi.</p>')
        s.append('<div class="riga"><div>' + barre + '</div><div class="lato"><h3>In breve</h3>' + "".join(a) + '</div></div>'
                 + '<div class="due"><div>' + tabella(["Set", "Pezzi", "Cacciatori"], [(E(k), SET_[k]["pezzi"], len(SET_[k]["gioc"])) for k in ord_s]) + '</div><div>'
                 + tabella(["Pezzo", "Cacciatori"], [(E(n_) + (f" T{t_}" if t_ else ""), v) for (n_, t_), v in PZ.most_common(15)]) + '</div></div>'
                 + '<p class="nota">Pezzi indossati a fine giornata (o adesso, per oggi) dai cacciatori che hanno attaccato.</p>')
    else:
        s.append('<p class="testo">Ancora nessun dato sull\'equipaggiamento: compare quando il bot registra le armature dei cacciatori.</p>')

    # cicli
    per = defaultdict(list)
    for h in cacce:
        per[h["ciclo"]].append(h)
    righe = []
    for c, v in sorted(per.items()):
        k = [h for h in v if h["esito"] == "uccisione"]; f = [h for h in v if h["esito"] == "fuga"]
        cm = [len({a["giocatore"] for a in att[h["id"]]}) for h in k]
        righe.append((f"Ciclo {c}", len(k), len(f), pct(100 * len(f) / (len(k) + len(f))) if k or f else "–", sum(h["posizioni_perse"] for h in f),
                      nf(statistics.fmean(cm), 1) if cm else "–", durata(statistics.median([h["fine"] - h["ts"] for h in k if h["fine"]])) if k else "–",
                      f'#{min(h["numero"] for h in v)}–#{max(h["numero"] for h in v)}'))
    s.append('<h2>Per ciclo</h2>' + tabella(["Ciclo", "Uccisioni", "Fughe", "Fughe su 100", "Posizioni perse", "Cacciatori per uccisione", "Durata tipica", "Mostri"], righe))

    # mostri con fughe
    fm = Counter(); cm_ = Counter()
    for h in cacce:
        cm_[(h["ciclo"], h["numero"], h["mostro"])] += 1
        if h["esito"] == "fuga":
            fm[(h["ciclo"], h["numero"], h["mostro"])] += 1
    if fm:
        righe = [(E(m), pos(c, n), cm_[(c, n, m)], v) for (c, n, m), v in fm.most_common(10)]
        s.append('<h2>Mostri che sono fuggiti</h2>' + tabella(["Mostro", "Posizione", "Cacce", "Fughe"], righe))

    # ricompense
    rt = Counter(r["tipo"] for r in D["premi"])
    if rt:
        NOMI_R = {"uccisione di": "Uccisione di un mostro", "mostro evocato": "Mostro evocato", "ricerca su": "Ricerca", "parte recisa di": "Parte recisa",
                  "sacco abbandonato": "Sacco abbandonato", "missione su": "Missione", "spedizione": "Spedizione", "apertura Box": "Apertura di un Box"}
        righe = [(E(NOMI_R.get(t, t[:1].upper() + t[1:])), n) for t, n in rt.most_common()]
        s.append('<h2>Ricompense</h2>' + tabella(["Tipo", "Quante"], righe) + '<p class="nota">Una per cacciatore: un\'uccisione con 4 cacciatori conta 4.</p>')

    # elenco delle cacce
    righe = []
    for h in reversed(cacce):
        dh = Counter()
        for a in att[h["id"]]:
            dh[a["giocatore"]] += a["danno"]
        top = dh.most_common(1)
        es = {"uccisione": '<span class="e-ok">uccisione</span>', "fuga": f'<span class="e-ko">fuga</span> (−{h["posizioni_perse"]})'}.get(h["esito"], E(h["esito"] or "–"))
        righe.append((ora(h["ts"]), pos(h["ciclo"], h["numero"]), E(h["mostro"]), nf(h["hp"]), es, len(dh),
                      durata(h["fine"] - h["ts"]) if h["fine"] else "–", f'{N(top[0][0])} ({pct(100 * top[0][1] / max(1, sum(dh.values())), 0)})' if top else "–"))
    intest = ["Ora", "Posizione", "Mostro", "HP", "Esito", "Cacciatori", "Durata", "Più danno"]
    s.append(f'<h2>Tutte le cacce ({len(cacce)})</h2>' + tabella(intest, righe[:30], sx=3)
             + (f'<details><summary>Mostra le altre {len(righe) - 30}</summary>{tabella(intest, righe[30:], sx=3)}</details>' if len(righe) > 30 else ""))
    s.append('<p class="nota">Dati dal registro del bot (canale di log), letti dal kit alma-stats. Le cacce interrotte (voto o reset) '
             f'e i mostri evocati non contano nelle uccisioni e nelle fughe. Pagina creata alle {datetime.now(ROMA).strftime("%H:%M:%S")}.</p>')
    return pagina(titolo_giorno(g), "".join(s), vivo)


def elenco(con):
    G = giorni_con_dati(con)
    s = ['<h1>Infodati</h1><p class="sub">Il report di ogni giorno di caccia: uccisioni, fughe, cacciatori, level up. '
         f'Il giorno di oggi si aggiorna mentre si gioca.</p><p><a href="{BASE}oggi"><b>Vai a oggi →</b></a></p>']
    if not G:
        s.append('<p>Non ci sono ancora dati registrati.</p>')
    else:
        righe = [(f'<a href="{BASE}{g.isoformat()}">{titolo_giorno(g)}</a>', d["uccisioni"], d["fughe"], d["giocatori"], pos(*d["ultimo"]) if d["ultimo"] else "–")
                 for g, d in G.items()]
        s.append(tabella(["Giorno", "Uccisioni", "Fughe", "Cacciatori", "Fine del giorno"], righe))
    return pagina("Tutti i giorni", "".join(s))


# ---------------------------------------------------------------- server
CACHE, LOCK = {}, threading.Lock()   # (percorso) -> (scadenza, html): al massimo un calcolo ogni 30 s per pagina
GIORNO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")


def costruisci(resto):
    if not os.path.exists(DB):
        return 503, pagina("Dati non disponibili", f"<h1>Dati non disponibili</h1><p>Il database delle statistiche non è stato trovato. "
                                                    "Controlla che il bot registri con alma-stats e la variabile ALMA_STATS_DB del servizio.</p>")
    con = connetti()
    try:
        if resto == "":
            return 200, elenco(con)
        m = GIORNO.match(resto)
        if not m:
            return 404, pagina("Pagina non trovata", f'<h1>Pagina non trovata</h1><p>Usa un giorno come <a href="{BASE}{oggi().isoformat()}">{BASE}{oggi().isoformat()}</a>.</p>')
        try:
            g = date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            return 404, pagina("Data non valida", "<h1>Data non valida</h1>")
        if g > oggi():
            return 404, pagina("Giorno futuro", f'<h1>Questo giorno non è ancora arrivato</h1><p><a href="{BASE}oggi">Vai a oggi</a></p>')
        return 200, report(con, g)
    finally:
        con.close()


class Gestore(BaseHTTPRequestHandler):
    server_version = "infodati"

    def log_message(self, *a):
        pass

    def manda(self, codice, corpo, tipo="text/html; charset=utf-8", extra=()):
        b = corpo.encode("utf-8")
        self.send_response(codice)
        self.send_header("Content-Type", tipo); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-cache"); self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; img-src 'self'")
        for k, v in extra:
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(b)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        p = self.path.split("?", 1)[0]
        if p in ("/infodati", BASE[:-1]):
            return self.manda(301, "", extra=(("Location", BASE),))
        if not p.startswith(BASE):
            return self.manda(404, "non trovato", "text/plain; charset=utf-8")
        resto = p[len(BASE):].strip("/")
        if resto == "oggi":
            return self.manda(302, "", extra=(("Location", BASE + oggi().isoformat()),))
        adesso = time.time()
        with LOCK:
            c = CACHE.get(resto)
        if c and c[0] > adesso:
            return self.manda(*c[1])
        try:
            r = costruisci(resto)
        except sqlite3.Error:
            r = (503, pagina("Dati occupati", "<h1>Dati non disponibili in questo momento</h1><p>Riprova tra qualche secondo.</p>"))
        with LOCK:
            if len(CACHE) > 200:
                CACHE.clear()
            CACHE[resto] = (adesso + 30, r)
        self.manda(*r)


def main():
    if len(sys.argv) > 1:                     # prova da terminale: python3 infodati.py AAAA-MM-GG
        print(costruisci("" if sys.argv[1] == "elenco" else sys.argv[1])[1])
        return
    srv = ThreadingHTTPServer((HOST, PORT), Gestore)
    print(f"infodati in ascolto su http://{HOST}:{PORT}{BASE} (database: {DB})", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
