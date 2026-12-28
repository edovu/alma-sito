#!/usr/bin/env python3
"""Dashboard di Alma (/admin/): parametri del gioco e catalogo, modificati senza toccare il codice e
senza riavviare il bot. Le modifiche restano solo sul Pi (tabella `parametri` e catalogo locale del bot).

Non legge né scrive il database: parla con l'API interna del bot (solo 127.0.0.1, header X-Admin-Token).
Il login lo fa nginx (auth_basic): qui arriva il nome di chi è entrato in X-Remote-User e finisce nello
storico. Solo libreria standard.

Ascolta su 127.0.0.1:8093; nginx inoltra /admin/ a questo servizio.
  GET  /admin/                         parametri, per gruppo
  POST /admin/parametri                cambia un parametro (o lo riporta al predefinito)
  GET  /admin/catalogo/                tabelle del catalogo
  GET  /admin/catalogo/<tabella>       righe (filtro ?q=, pagine ?p=)
  GET  /admin/catalogo/<tabella>/<chiave>      modifica di una riga
  POST /admin/catalogo/<tabella>/<chiave>      prova (anteprima) o applica, oppure torna al valore del repo
  GET  /admin/storico                  ultime modifiche
  GET  /admin/bacheca                  build della Bacheca della Forgia
  POST /admin/bacheca/<id>             elimina una build (parla con alma-bacheca, solo in locale)

Impostazioni (variabili d'ambiente):
  ALMA_ADMIN_TOKEN   la stessa chiave del .env del bot (in /etc/alma-admin.env, letto da systemd)
  ALMA_ADMIN_API     indirizzo dell'API del bot          (predefinito http://127.0.0.1:8091/admin/api)
  ALMA_BACHECA_API   indirizzo interno della bacheca     (predefinito http://127.0.0.1:8090/interno/build)
  ADMIN_PORT         porta                               (predefinita 8093)
  ADMIN_FINTO        1 = dati finti in memoria, per provare la dashboard senza il bot
  ADMIN_FINTO_CATALOGO  cartella catalogo/ da cui il backend finto legge le tabelle

Prova senza bot:  ADMIN_FINTO=1 ADMIN_FINTO_CATALOGO=~/alma-bot/catalogo python3 admin.py
"""
import csv, hashlib, hmac, html, json, os, re, secrets, sys, time, urllib.error, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST, PORT = "127.0.0.1", int(os.environ.get("ADMIN_PORT", "8093"))
API = os.environ.get("ALMA_ADMIN_API", "http://127.0.0.1:8091/admin/api").rstrip("/")
TOKEN = os.environ.get("ALMA_ADMIN_TOKEN", "")
FINTO = os.environ.get("ADMIN_FINTO") == "1"
BACHECA = os.environ.get("ALMA_BACHECA_API", "http://127.0.0.1:8090/interno/build").rstrip("/")
BASE = "/admin/"
PER_PAGINA = 50
SEGRETO = secrets.token_bytes(32)          # firma dei moduli (CSRF): cambia a ogni avvio
E = html.escape


class ErroreBot(Exception):
    def __init__(self, codice, messaggio):
        super().__init__(messaggio); self.codice = codice; self.messaggio = messaggio


# ---------------------------------------------------------------- API del bot
class Bot:
    """Client dell'API interna del bot. Tutti i percorsi del contratto stanno qui."""

    def _chiama(self, metodo, percorso, dati=None):
        if not TOKEN:
            raise ErroreBot(503, "Manca ALMA_ADMIN_TOKEN: impostalo in /etc/alma-admin.env (lo stesso valore del .env del bot).")
        corpo = json.dumps(dati).encode() if dati is not None else None
        req = urllib.request.Request(API + percorso, data=corpo, method=metodo,
                                     headers={"X-Admin-Token": TOKEN, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            try:
                msg = json.loads(e.read()).get("errore") or e.reason
            except Exception:
                msg = e.reason
            raise ErroreBot(e.code, str(msg))
        except (urllib.error.URLError, OSError):
            raise ErroreBot(503, "Il bot non risponde: è acceso? (sudo systemctl status alma-bot)")

    def parametri(self):                   return self._chiama("GET", "/parametri")
    def imposta(self, nome, valore, chi):  return self._chiama("POST", "/parametri", {"nome": nome, "valore": valore, "chi": chi})
    def tabelle(self):                     return self._chiama("GET", "/catalogo")
    def righe(self, t):                    return self._chiama("GET", f"/catalogo/{urllib.parse.quote(t)}")
    def prova(self, t, righe):             return self._chiama("POST", f"/catalogo/{urllib.parse.quote(t)}/prova", {"righe": righe})
    def applica(self, t, righe, chi):      return self._chiama("POST", f"/catalogo/{urllib.parse.quote(t)}/applica", {"righe": righe, "chi": chi})
    def ripristina(self, t, chiave, chi):  return self._chiama("POST", f"/catalogo/{urllib.parse.quote(t)}/ripristina", {"chiave": chiave, "chi": chi})
    def storico(self, n=200):              return self._chiama("GET", f"/storico?limite={n}")


class BotFinto(Bot):
    """Stesso contratto, dati in memoria: per provare la dashboard senza il bot."""

    def __init__(self):
        P = lambda nome, valore, tipo, gruppo, descr, mi=None, ma=None: dict(
            nome=nome, valore=valore, predefinito=valore, tipo=tipo, minimo=mi, massimo=ma, gruppo=gruppo,
            descrizione=descr, modificato_ts=None, modificato_da=None)
        self.P = {p["nome"]: p for p in [
            P("HUNT_DURATION_MINUTES", 20, "int", "Caccia", "quanto resta un mostro prima di scappare (minuti)", 5, 120),
            P("ESCAPES_BY_TIME_BAND", [[7, 23, 2], [23, 3, 1], [3, 7, 0]], "fasce", "Caccia", "fughe consecutive ammesse per fascia oraria: [dall'ora, all'ora, fughe]"),
            P("EXPEDITION_DURATION_MINUTES", 20, "int", "Spedizioni", "durata di una spedizione del Palico (minuti)", 1, 600),
            P("SACK_WAIT_SECONDS", [900, 1600], "lista", "Sacchi", "attesa a caso tra un sacco abbandonato e il successivo (secondi)"),
            P("FARM_EVERY", 11, "int", "Villaggio", "la Fattoria consegna ogni N mostri uccisi meno il suo livello", 1, 100),
            P("MINE_EVERY", 11, "int", "Villaggio", "la Miniera consegna ogni N mostri uccisi meno il suo livello", 1, 100),
            P("CAULDRON_DELIVERY_EVERY", 15, "int", "Villaggio", "il Calderone consegna ogni N mostri uccisi meno il suo livello", 1, 100),
            P("RAID_INTERVAL_HOURS", [5, 8], "lista", "Raid", "ore tra un raid e l'altro (minimo, massimo)"),
            P("RAID_HARMLESS_CHANCE", 0.15, "float", "Raid", "probabilità che un raid non respinto se ne vada senza danni", 0, 1),
            P("RAID_BARRIER_MINUTES", 20, "int", "Raid", "minuti di raid in più per livello delle Barriere", 0, 120),
        ]}
        self.T, self.R, self.L, self.S = {}, {}, {}, []
        cart = os.path.expanduser(os.environ.get("ADMIN_FINTO_CATALOGO", ""))
        for nome, chiave in (("items", ["id"]), ("market_buy", ["item_id"]), ("expedition_places", ["id"]),
                             ("expedition_drops", ["place_id", "item_id"]), ("village_requirements", ["id"]), ("weapons", ["id"])):
            p = os.path.join(cart, nome + ".csv")
            if cart and os.path.exists(p):
                righe = list(csv.DictReader(open(p, encoding="utf-8")))
                self.T[nome] = dict(nome=nome, colonne=list(righe[0].keys()) if righe else [], chiave=chiave)
                self.R[nome] = righe

    def _k(self, t, r):
        return "|".join(str(r[c]) for c in self.T[t]["chiave"])

    def parametri(self):
        return list(self.P.values())

    def imposta(self, nome, valore, chi):
        p = self.P.get(nome)
        if not p:
            raise ErroreBot(404, f"Parametro sconosciuto: {nome}")
        if p["tipo"] == "int" and (not isinstance(valore, int) or isinstance(valore, bool)):
            raise ErroreBot(400, "Serve un numero intero.")
        if p["tipo"] == "float" and not isinstance(valore, (int, float)):
            raise ErroreBot(400, "Serve un numero.")
        if p["tipo"] in ("lista", "fasce") and not isinstance(valore, list):
            raise ErroreBot(400, "Serve una lista, per esempio [5, 8].")
        if isinstance(valore, (int, float)) and ((p["minimo"] is not None and valore < p["minimo"]) or (p["massimo"] is not None and valore > p["massimo"])):
            raise ErroreBot(400, f"Fuori dai limiti: da {p['minimo']} a {p['massimo']}.")
        vecchio = p["valore"]; p.update(valore=valore, modificato_ts=int(time.time()), modificato_da=chi)
        self.S.insert(0, dict(ts=int(time.time()), chi=chi, tipo="Parametro", testo=f"{nome}: {json.dumps(vecchio)} → {json.dumps(valore)}"))
        return p

    def tabelle(self):
        return [dict(t, righe=len(self.R[t["nome"]]), locali=len(self.L.get(t["nome"], {}))) for t in self.T.values()]

    def righe(self, t):
        if t not in self.T:
            raise ErroreBot(404, "Tabella sconosciuta")
        loc = self.L.get(t, {})
        out = []
        for r in self.R[t]:
            k = self._k(t, r)
            out.append(dict(loc[k], _locale=True, _repo=r) if k in loc else dict(r, _locale=False))
        return dict(self.T[t], righe=out)

    def prova(self, t, righe):
        base = {self._k(t, r): r for r in self.R[t]}; diff = []; errori = []
        for r in righe:
            k = self._k(t, r)
            if k not in base:
                errori.append(f"{k}: riga nuova (dalla dashboard si cambiano solo righe esistenti)"); continue
            cambi = {c: [base[k][c], str(r[c])] for c in self.T[t]["colonne"] if c in r and str(r[c]) != str(base[k][c])}
            if cambi:
                diff.append(dict(chiave=k, cambi=cambi))
        return dict(cambiate=diff, errori=errori)

    def applica(self, t, righe, chi):
        p = self.prova(t, righe)
        if p["errori"]:
            raise ErroreBot(400, "; ".join(p["errori"]))
        base = {self._k(t, r): r for r in self.R[t]}
        for r in righe:
            self.L.setdefault(t, {})[self._k(t, r)] = dict(base[self._k(t, r)], **{c: str(v) for c, v in r.items()})
        for d in p["cambiate"]:
            self.S.insert(0, dict(ts=int(time.time()), chi=chi, tipo="Catalogo", testo=f"{t} {d['chiave']}: " + ", ".join(f"{c} {a} → {b}" for c, (a, b) in d["cambi"].items())))
        return p

    def ripristina(self, t, chiave, chi):
        self.L.get(t, {}).pop(chiave, None)
        self.S.insert(0, dict(ts=int(time.time()), chi=chi, tipo="Catalogo", testo=f"{t} {chiave}: torna al valore del repo"))
        return {}

    def storico(self, n=200):
        return self.S[:n]


BOT = BotFinto() if FINTO else Bot()


# ---------------------------------------------------------------- pagine
CSS = """
:root{color-scheme:light dark;--bg:#f6eedc;--fg:#2a2118;--mu:#6b5235;--li:#d9c7a3;--pa:#efe3c8;--ac:#9a5416;--ok:#3a8a5b;--ko:#b4472a;--li2:#2b6f6b;--ti:#6b3f12}
@media(prefers-color-scheme:dark){:root{--bg:#15100b;--fg:#f1e6cf;--mu:#b19d80;--li:#4a3926;--pa:#251c13;--ac:#e0a944;--ok:#5cc08e;--ko:#e0674a;--li2:#4fb3ad;--ti:#f5cf7a}}
h1,h2,h3,header b{font-family:Cinzel,'Trajan Pro',Georgia,serif;letter-spacing:.02em;color:var(--ti)}header{background:linear-gradient(180deg,#2a1c0f,#18110b);border-bottom:1px solid #4a3926;max-width:none!important;padding-left:max(1rem,calc(50% - 29rem))!important;padding-right:max(1rem,calc(50% - 29rem))!important}header b{color:#f5cf7a}header a{color:#c9a46a}.carta,.lato{background:linear-gradient(180deg,var(--pa),var(--bg))}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
header,main{max-width:64rem;margin:auto;padding:.7rem 1rem}header{display:flex;flex-wrap:wrap;gap:.3rem 1.1rem;align-items:baseline;border-bottom:1px solid var(--li)}
header b{margin-right:auto}a{color:var(--ac)}h1{font-size:1.5rem;margin:1rem 0 .3rem}h2{font-size:1.1rem;margin:1.8rem 0 .4rem}
.sub{color:var(--mu);margin:0 0 1rem}.tab{overflow-x:auto}table{border-collapse:collapse;font-size:.85rem;width:100%}
th,td{text-align:left;padding:.35rem .5rem;border-bottom:1px solid var(--li);vertical-align:top}th{color:var(--mu);font-weight:600}
tbody tr:nth-child(even){background:var(--pa)}input[type=text],input[type=search]{font:inherit;padding:.25rem .4rem;border:1px solid var(--li);border-radius:5px;background:var(--bg);color:var(--fg);width:100%;min-width:6rem}
button{font:inherit;padding:.25rem .7rem;border-radius:5px;border:1px solid var(--li);background:var(--pa);color:var(--fg);cursor:pointer}
button.pri{background:var(--ac);border-color:var(--ac);color:#fff}button.no{color:var(--ko)}form.in{display:flex;gap:.4rem;align-items:center;margin:0}
.mu{color:var(--mu);font-size:.8rem}.msg{padding:.6rem .8rem;border-radius:6px;margin:.8rem 0}.ok{background:color-mix(in srgb,var(--ok) 15%,transparent)}
.err{background:color-mix(in srgb,var(--ko) 15%,transparent)}.loc{color:var(--ac);font-weight:600}.mod{background:color-mix(in srgb,var(--ac) 10%,transparent)}
code{font-size:.85em}.campi{display:grid;grid-template-columns:minmax(8rem,14rem) 1fr;gap:.35rem .8rem;align-items:center;max-width:46rem}
.nav{display:flex;gap:.6rem;flex-wrap:wrap;margin:.6rem 0}
"""


# ---------------------------------------------------------------- bacheca della Forgia
def bacheca(metodo, percorso=""):
    """Chiama l'indirizzo interno di alma-bacheca (_pi/bacheca.py), che nginx non inoltra."""
    req = urllib.request.Request(BACHECA + percorso, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read()).get("errore") or e.reason
        except Exception:
            msg = e.reason
        raise ErroreBot(e.code, f"Bacheca: {msg}")
    except (urllib.error.URLError, OSError):
        raise ErroreBot(503, "La bacheca non risponde: il servizio alma-bacheca è spento o va aggiornato (sudo systemctl restart alma-bacheca).")


def firma(chi, azione):
    return hmac.new(SEGRETO, f"{chi}|{azione}".encode(), hashlib.sha256).hexdigest()[:32]


def pagina(titolo, corpo, chi):
    return (f'<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="robots" content="noindex"><title>{E(titolo)} · Dashboard · Alma</title><style>{CSS}</style></head><body>'
            f'<header><b>Alma · Dashboard{" (dati finti)" if FINTO else ""}</b><a href="{BASE}">Parametri</a><a href="{BASE}catalogo/">Catalogo</a>'
            f'<a href="{BASE}storico">Storico</a><a href="{BASE}bacheca">Bacheca</a><span class="mu">{E(chi)}</span></header><main>{corpo}</main></body></html>')


def messaggio(q):
    if "ok" in q:
        return f'<div class="msg ok">{E(q["ok"][0])}</div>'
    if "err" in q:
        return f'<div class="msg err">{E(q["err"][0])}</div>'
    return ""


def quando(ts):
    return time.strftime("%d/%m/%Y %H:%M", time.localtime(ts)) if ts else ""


def mostra(v):
    return json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else str(v)


def p_parametri(chi, q):
    ps = BOT.parametri(); gruppi = {}
    for p in ps:
        gruppi.setdefault(p.get("gruppo") or "Altro", []).append(p)
    s = [f"<h1>Parametri</h1><p class='sub'>Valgono subito, senza riavviare il bot. Restano solo sul Pi: un aggiornamento del bot non li cambia. "
         f"Le liste si scrivono tra parentesi quadre, per esempio <code>[5, 8]</code>.</p>", messaggio(q)]
    for g, lista in sorted(gruppi.items()):
        s.append(f"<h2>{E(g)}</h2><div class='tab'><table><thead><tr><th>Parametro</th><th>Valore</th><th>Predefinito</th><th>Ultima modifica</th></tr></thead><tbody>")
        for p in lista:
            mod = p.get("valore") != p.get("predefinito")
            lim = " · ".join(x for x in (f"min {p['minimo']}" if p.get("minimo") is not None else "", f"max {p['massimo']}" if p.get("massimo") is not None else "") if x)
            reset = (f'<form class="in" method="post" action="{BASE}parametri"><input type="hidden" name="f" value="{firma(chi, "parametri")}">'
                     f'<input type="hidden" name="nome" value="{E(p["nome"])}"><input type="hidden" name="valore" value="{E(mostra(p["predefinito"]))}">'
                     f'<button type="submit">Ripristina</button></form>') if mod else ""
            s.append(f'<tr class="{"mod" if mod else ""}"><td><b>{E(p["nome"])}</b><br><span class="mu">{E(p.get("descrizione") or "")}{" · " + E(lim) if lim else ""}</span></td>'
                     f'<td><form class="in" method="post" action="{BASE}parametri"><input type="hidden" name="f" value="{firma(chi, "parametri")}">'
                     f'<input type="hidden" name="nome" value="{E(p["nome"])}"><input type="text" name="valore" value="{E(mostra(p["valore"]))}" aria-label="{E(p["nome"])}">'
                     f'<button class="pri" type="submit">Salva</button></form></td><td><code>{E(mostra(p["predefinito"]))}</code>{reset}</td>'
                     f'<td class="mu">{E(quando(p.get("modificato_ts")))}<br>{E(p.get("modificato_da") or "")}</td></tr>')
        s.append("</tbody></table></div>")
    return pagina("Parametri", "".join(s), chi)


def leggi_valore(testo, tipo):
    testo = testo.strip()
    if tipo == "int":
        return int(testo)
    if tipo == "float":
        return float(testo.replace(",", "."))
    if tipo == "bool":
        return testo.lower() in ("1", "true", "sì", "si", "vero")
    if tipo in ("lista", "fasce"):
        v = json.loads(testo)
        if not isinstance(v, list):
            raise ValueError
        return v
    return testo


def p_tabelle(chi, q):
    ts = BOT.tabelle()
    righe = "".join(f'<tr><td><a href="{BASE}catalogo/{E(t["nome"])}">{E(t["nome"])}</a></td><td>{t.get("righe", "")}</td>'
                    f'<td class="{"loc" if t.get("locali") else ""}">{t.get("locali") or ""}</td><td class="mu">{E(", ".join(t.get("chiave", [])))}</td></tr>' for t in ts)
    return pagina("Catalogo", f"<h1>Catalogo</h1><p class='sub'>Le righe cambiate qui valgono subito e restano solo sul Pi, sopra i file <code>catalogo/</code> del bot. "
                  f"Si cambiano solo righe esistenti.</p>{messaggio(q)}<div class='tab'><table><thead><tr><th>Tabella</th><th>Righe</th><th>Cambiate sul Pi</th><th>Chiave</th></tr></thead>"
                  f"<tbody>{righe}</tbody></table></div>", chi)


def chiave_di(t, r):
    return "|".join(str(r[c]) for c in t["chiave"])


def p_righe(chi, nome, q):
    t = BOT.righe(nome); filtro = (q.get("q") or [""])[0].strip().lower()
    righe = [r for r in t["righe"] if not filtro or any(filtro in str(r.get(c, "")).lower() for c in t["colonne"])]
    if (q.get("solo") or [""])[0] == "locali":
        righe = [r for r in righe if r.get("_locale")]
    pag = max(1, int((q.get("p") or ["1"])[0] or 1)); tot = max(1, -(-len(righe) // PER_PAGINA)); pag = min(pag, tot)
    vis = righe[(pag - 1) * PER_PAGINA: pag * PER_PAGINA]
    cols = t["colonne"]
    corpo = "".join(f'<tr class="{"mod" if r.get("_locale") else ""}"><td><a href="{BASE}catalogo/{E(nome)}/{urllib.parse.quote(chiave_di(t, r), safe="")}">modifica</a>'
                    f'{" <span class=loc>sul Pi</span>" if r.get("_locale") else ""}</td>' + "".join(f"<td>{E(str(r.get(c, '')))}</td>" for c in cols) + "</tr>" for r in vis)
    qs = lambda p: "?" + urllib.parse.urlencode({k: v for k, v in (("q", filtro), ("p", p), ("solo", (q.get("solo") or [""])[0])) if v})
    nav = (f'<div class="nav">{"<a href=" + chr(34) + qs(pag - 1) + chr(34) + ">← prima</a>" if pag > 1 else ""}<span class="mu">pagina {pag} di {tot} · {len(righe)} righe</span>'
           f'{"<a href=" + chr(34) + qs(pag + 1) + chr(34) + ">dopo →</a>" if pag < tot else ""}</div>')
    return pagina(nome, f'<h1>{E(nome)}</h1><p class="sub"><a href="{BASE}catalogo/">Catalogo</a></p>{messaggio(q)}'
                  f'<form class="in" method="get"><input type="search" name="q" value="{E(filtro)}" placeholder="cerca in tutte le colonne">'
                  f'<label class="mu"><input type="checkbox" name="solo" value="locali"{" checked" if q.get("solo") else ""}> solo quelle cambiate sul Pi</label><button>Cerca</button></form>'
                  f'{nav}<div class="tab"><table><thead><tr><th></th>{"".join(f"<th>{E(c)}</th>" for c in cols)}</tr></thead><tbody>{corpo}</tbody></table></div>{nav}', chi)


def trova(t, chiave):
    for r in t["righe"]:
        if chiave_di(t, r) == chiave:
            return r
    raise ErroreBot(404, "Riga non trovata")


def p_riga(chi, nome, chiave, q, anteprima=None, valori=None):
    t = BOT.righe(nome); r = trova(t, chiave); az = f"riga|{nome}|{chiave}"
    valori = valori or {c: str(r.get(c, "")) for c in t["colonne"]}
    campi = "".join(f'<label for="c_{E(c)}">{E(c)}{" (chiave)" if c in t["chiave"] else ""}</label>'
                    + (f'<code>{E(valori[c])}</code><input type="hidden" name="c_{E(c)}" value="{E(valori[c])}">' if c in t["chiave"] else
                       f'<input type="text" id="c_{E(c)}" name="c_{E(c)}" value="{E(valori[c])}">') for c in t["colonne"])
    s = [f'<h1>{E(nome)} · {E(chiave)}</h1><p class="sub"><a href="{BASE}catalogo/{E(nome)}">{E(nome)}</a></p>', messaggio(q)]
    if r.get("_locale"):
        rep = r.get("_repo") or {}
        diversi = ", ".join(f"{c}: {rep.get(c)}" for c in t["colonne"] if str(rep.get(c, "")) != str(r.get(c, "")))
        s.append(f'<div class="msg">Questa riga è cambiata sul Pi{" e anche nel repo del bot (in conflitto): vale quella del Pi" if r.get("in_conflitto") else ""}. '
                 f'Valori del repo: {E(diversi or "uguali")}.<form class="in" method="post"><input type="hidden" name="f" value="{firma(chi, az)}">'
                 f'<button class="no" name="azione" value="ripristina">Torna al valore del repo</button></form></div>')
    if anteprima is not None:
        if anteprima.get("errori"):
            s.append('<div class="msg err">' + "<br>".join(E(e) for e in anteprima["errori"]) + "</div>")
        elif not anteprima.get("cambiate"):
            s.append('<div class="msg">Nessuna differenza.</div>')
        else:
            li = "".join(f"<li><b>{E(c)}</b>: {E(str(a))} → <b>{E(str(b))}</b></li>" for d in anteprima["cambiate"] for c, (a, b) in d["cambi"].items())
            s.append(f'<div class="msg ok">Anteprima: <ul>{li}</ul>Premi <b>Applica</b> per renderla attiva subito.</div>')
    s.append(f'<form method="post"><input type="hidden" name="f" value="{firma(chi, az)}"><div class="campi">{campi}</div><p>'
             f'<button name="azione" value="prova">Anteprima</button> '
             + (f'<button class="pri" name="azione" value="applica">Applica</button>' if anteprima and anteprima.get("cambiate") and not anteprima.get("errori") else "")
             + "</p></form>")
    return pagina(f"{nome} {chiave}", "".join(s), chi)


def p_storico(chi, q):
    righe = "".join(f'<tr><td class="mu">{E(quando(x.get("ts")))}</td><td>{E(x.get("chi") or "")}</td><td>{E(x.get("tipo") or "")}</td><td>{E(x.get("testo") or "")}</td></tr>'
                    for x in BOT.storico())
    return pagina("Storico", f"<h1>Storico</h1><p class='sub'>Le ultime modifiche fatte dalla dashboard.</p><div class='tab'><table><thead><tr><th>Quando</th><th>Chi</th><th>Cosa</th><th></th></tr></thead>"
                  f"<tbody>{righe or '<tr><td colspan=4>Nessuna modifica.</td></tr>'}</tbody></table></div>", chi)


def p_bacheca(chi, q):
    try:
        lista = bacheca("GET")["build"]
    except ErroreBot as e:
        return pagina("Bacheca", f'<h1>Bacheca della Forgia</h1><div class="msg err">{E(e.messaggio)}</div>', chi)
    def riga(b):
        mod = f'<br><span class="mu">modificata {E(quando(b["modificato"]))}</span>' if b.get("modificato") else ""
        note = f'<br><span class="mu">{E(b["note"][:200])}{"…" if len(b["note"]) > 200 else ""}</span>' if b.get("note") else ""
        return (f'<tr><td class="mu">{b["id"]}</td><td class="mu">{E(quando(b["creato"]))}{mod}</td><td>{E(b["utente"])}</td>'
                f'<td><b>{E(b["nome"])}</b>{note}</td><td>{E(b["arma"] or "-")}</td>'
                f'<td><form class="in" method="post" action="{BASE}bacheca/{b["id"]}">'
                f'<input type="hidden" name="f" value="{firma(chi, "bacheca|" + str(b["id"]))}">'
                f'<button class="no" type="submit">Elimina</button></form></td></tr>')
    righe = "".join(riga(b) for b in lista)
    return pagina("Bacheca", f'<h1>Bacheca della Forgia</h1><p class="sub">{len(lista)} build pubblicate. Eliminare una build è definitivo.</p>{messaggio(q)}'
                  f'<div class="tab"><table><thead><tr><th>Id</th><th>Pubblicata</th><th>Utente</th><th>Build</th><th>Arma</th><th></th></tr></thead>'
                  f'<tbody>{righe or "<tr><td colspan=6>Nessuna build.</td></tr>"}</tbody></table></div>', chi)


# ---------------------------------------------------------------- server
TABELLA = re.compile(r"^catalogo/([a-z_]+)$")
RIGA = re.compile(r"^catalogo/([a-z_]+)/(.+)$")
BUILD = re.compile(r"^bacheca/(\d{1,9})$")


class Gestore(BaseHTTPRequestHandler):
    server_version = "alma-admin"

    def log_message(self, *a):
        pass

    def chi(self):
        return (self.headers.get("X-Remote-User") or ("prova" if FINTO else "")).strip()[:40]

    def manda(self, codice, corpo="", tipo="text/html; charset=utf-8", extra=()):
        b = corpo.encode("utf-8")
        self.send_response(codice)
        self.send_header("Content-Type", tipo); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store"); self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY"); self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
        for k, v in extra:
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(b)

    def vai(self, dove, **msg):
        q = ("?" + urllib.parse.urlencode(msg)) if msg else ""
        self.manda(303, extra=(("Location", dove + q),))

    def percorso(self):
        u = urllib.parse.urlsplit(self.path)
        if not u.path.startswith(BASE):
            return None, {}
        return urllib.parse.unquote(u.path[len(BASE):]).strip("/"), urllib.parse.parse_qs(u.query)

    def errore(self, e, chi):
        self.manda(e.codice if e.codice >= 400 else 500, pagina("Errore", f'<h1>Errore</h1><div class="msg err">{E(e.messaggio)}</div>', chi))

    def do_GET(self):
        p, q = self.percorso(); chi = self.chi()
        if p is None:
            return self.manda(301 if self.path.rstrip("/") == BASE[:-1] else 404, "", extra=(("Location", BASE),))
        if not chi:
            return self.manda(403, "Accesso solo con il login di nginx.", "text/plain; charset=utf-8")
        try:
            if p == "":
                return self.manda(200, p_parametri(chi, q))
            if p == "catalogo":
                return self.manda(200, p_tabelle(chi, q))
            if p == "storico":
                return self.manda(200, p_storico(chi, q))
            if p == "bacheca":
                return self.manda(200, p_bacheca(chi, q))
            m = TABELLA.match(p)
            if m:
                return self.manda(200, p_righe(chi, m[1], q))
            m = RIGA.match(p)
            if m:
                return self.manda(200, p_riga(chi, m[1], m[2], q))
            self.manda(404, pagina("Non trovata", "<h1>Pagina non trovata</h1>", chi))
        except ErroreBot as e:
            self.errore(e, chi)

    def do_POST(self):
        p, _ = self.percorso(); chi = self.chi()
        if p is None or not chi:
            return self.manda(403, "no", "text/plain; charset=utf-8")
        n = int(self.headers.get("Content-Length") or 0)
        if n > 200_000:
            return self.manda(413, "troppo grande", "text/plain; charset=utf-8")
        f = {k: v[0] for k, v in urllib.parse.parse_qs(self.rfile.read(n).decode("utf-8", "replace"), keep_blank_values=True).items()}
        try:
            if p == "parametri":
                if not hmac.compare_digest(f.get("f", ""), firma(chi, "parametri")):
                    return self.vai(BASE, err="Modulo scaduto: ricarica la pagina e riprova.")
                ps = {x["nome"]: x for x in BOT.parametri()}; nome = f.get("nome", "")
                if nome not in ps:
                    return self.vai(BASE, err=f"Parametro sconosciuto: {nome}")
                try:
                    v = leggi_valore(f.get("valore", ""), ps[nome].get("tipo"))
                except (ValueError, json.JSONDecodeError):
                    return self.vai(BASE, err=f"{nome}: valore non valido ({f.get('valore', '')}).")
                try:
                    BOT.imposta(nome, v, chi)
                except ErroreBot as e:
                    if e.codice == 400:
                        return self.vai(BASE, err=f"{nome}: {e.messaggio}")
                    raise
                return self.vai(BASE, ok=f"{nome} = {mostra(v)}: attivo da subito.")
            m = BUILD.match(p)
            if m:
                dove = f"{BASE}bacheca"
                if not hmac.compare_digest(f.get("f", ""), firma(chi, "bacheca|" + m[1])):
                    return self.vai(dove, err="Modulo scaduto: ricarica la pagina e riprova.")
                try:
                    bacheca("DELETE", "/" + m[1])
                except ErroreBot as e:
                    return self.vai(dove, err=e.messaggio)
                print(f"bacheca: {chi} ha eliminato la build {m[1]}", flush=True)
                return self.vai(dove, ok=f"Build {m[1]} eliminata.")
            m = RIGA.match(p)
            if m:
                nome, chiave = m[1], m[2]; az = f"riga|{nome}|{chiave}"; dove = f"{BASE}catalogo/{nome}/{urllib.parse.quote(chiave, safe='')}"
                if not hmac.compare_digest(f.get("f", ""), firma(chi, az)):
                    return self.vai(dove, err="Modulo scaduto: ricarica la pagina e riprova.")
                if f.get("azione") == "ripristina":
                    BOT.ripristina(nome, chiave, chi)
                    return self.vai(dove, ok="Tornata al valore del repo.")
                t = BOT.righe(nome)
                riga = {c: f.get("c_" + c, "") for c in t["colonne"]}
                if chiave_di(t, riga) != chiave:
                    return self.vai(dove, err="La chiave non si può cambiare.")
                if f.get("azione") == "applica":
                    try:
                        BOT.applica(nome, [riga], chi)
                    except ErroreBot as e:
                        if e.codice == 400:
                            return self.manda(200, p_riga(chi, nome, chiave, {}, dict(errori=[e.messaggio]), riga))
                        raise
                    return self.vai(dove, ok="Applicata: vale da subito.")
                return self.manda(200, p_riga(chi, nome, chiave, {}, BOT.prova(nome, [riga]), riga))
            self.manda(404, "non trovato", "text/plain; charset=utf-8")
        except ErroreBot as e:
            self.errore(e, chi)


def main():
    srv = ThreadingHTTPServer((HOST, PORT), Gestore)
    print(f"dashboard in ascolto su http://{HOST}:{PORT}{BASE} ({'dati finti' if FINTO else 'API ' + API})", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
