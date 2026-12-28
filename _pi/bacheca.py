#!/usr/bin/env python3
"""Bacheca della Forgia: salva le build condivise dai giocatori (solo libreria standard: http.server + sqlite3).

Ascolta su 127.0.0.1:8090; nginx inoltra /forgia/api/ a questo servizio.
  GET    /forgia/api/build?arma=<classe>   elenco (più recenti prima; arma="-" = senza arma necessaria)
  POST   /forgia/api/build                 {utente, nome, codice, arma, note} -> {id, token}
  POST   /forgia/api/build/<id>            modifica: {utente, nome, codice, arma, note}, intestazione X-Token
  DELETE /forgia/api/build/<id>            intestazione X-Token: il token ricevuto alla pubblicazione

Solo in locale (nginx inoltra soltanto /forgia/api/, quindi da fuori non si raggiungono), per la Dashboard:
  GET    /interno/build                    elenco completo, per l'amministrazione
  DELETE /interno/build/<id>               toglie una build qualsiasi

Uso da riga di comando (amministrazione):
  sudo python3 bacheca.py lista             ultime build pubblicate
  sudo python3 bacheca.py elimina <id>      toglie una build
"""
import base64, hashlib, json, os, re, secrets, sqlite3, sys, threading, time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

DB = os.environ.get("ALMA_BACHECA_DB", "/var/lib/alma-bacheca/bacheca.db")
HOST, PORT = "127.0.0.1", int(os.environ.get("ALMA_BACHECA_PORT", "8090"))
BASE = "/forgia/api/build"
INTERNO = "/interno/build"     # per la Dashboard (_pi/admin.py): nginx non lo inoltra

MAX_BODY = 6000
LIM = {"utente": 32, "nome": 60, "arma": 40, "note": 1000, "codice": 2000}
LIMITE_IP = (5, 600)          # al massimo 5 pubblicazioni ogni 10 minuti per indirizzo
LIMITE_TOTALE = (60, 3600)    # e 60 all'ora in tutto
MAX_ELENCO = 300

ID = re.compile(r"^[a-z]{1,2}\d{1,7}$|^rc_[A-Za-z]{1,20}$")
GEMMA = re.compile(r"^g\d{1,7}$")
ARMA = re.compile(r"^[\w àèéìòùÀÈÉÌÒÙ'’-]{1,40}$")
CONTROLLO = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
PEZZI = ("w", "h", "c", "a", "v", "g", "t")


def connetti():
    os.makedirs(os.path.dirname(DB) or ".", exist_ok=True)
    c = sqlite3.connect(DB, timeout=10)
    c.execute("""CREATE TABLE IF NOT EXISTS build (
        id INTEGER PRIMARY KEY AUTOINCREMENT, creato INTEGER NOT NULL, utente TEXT NOT NULL, nome TEXT NOT NULL,
        codice TEXT NOT NULL, arma TEXT NOT NULL DEFAULT '', note TEXT NOT NULL DEFAULT '', token TEXT NOT NULL)""")
    c.execute("CREATE INDEX IF NOT EXISTS build_arma ON build (arma, creato)")
    if "modificato" not in {r[1] for r in c.execute("PRAGMA table_info(build)")}:
        c.execute("ALTER TABLE build ADD COLUMN modificato INTEGER NOT NULL DEFAULT 0")
    return c


@contextmanager
def db():
    c = connetti()
    try:
        with c:
            yield c
    finally:
        c.close()


def codice_valido(codice):
    """Il codice della Forgia: 'FG1.' + JSON in base64url. Controlla la forma (gli id li verifica la Forgia)."""
    if not codice.startswith("FG1.") or len(codice) > LIM["codice"]:
        return False
    try:
        corpo = codice[4:]
        d = json.loads(base64.urlsafe_b64decode(corpo + "=" * (-len(corpo) % 4)).decode("utf-8"))
    except Exception:
        return False
    if not isinstance(d, dict) or d.get("v") != 1:
        return False
    if not isinstance(d.get("l"), int) or not 1 <= d["l"] <= 10000:
        return False
    p, g = d.get("p"), d.get("g")
    if not isinstance(p, list) or len(p) != len(PEZZI) or not isinstance(g, list) or len(g) != len(PEZZI):
        return False
    if not all(x is None or (isinstance(x, str) and ID.match(x)) for x in p):
        return False
    if not all(isinstance(lst, list) and len(lst) <= 3 and all(x is None or (isinstance(x, str) and GEMMA.match(x)) for x in lst) for lst in g):
        return False
    if not any(p):
        return False
    rc = d.get("r", {})
    if not isinstance(rc, dict) or len(json.dumps(rc)) > 400:
        return False
    return True


def pulisci(v, n):
    if not isinstance(v, str):
        return None
    v = CONTROLLO.sub("", v).strip()
    return v if len(v) <= n else None


class Limiti:
    def __init__(self):
        self.lock = threading.Lock(); self.ip = {}; self.tutti = []

    def consenti(self, ip):
        ora = time.time()
        with self.lock:
            self.tutti = [t for t in self.tutti if ora - t < LIMITE_TOTALE[1]]
            lst = [t for t in self.ip.get(ip, []) if ora - t < LIMITE_IP[1]]
            if len(lst) >= LIMITE_IP[0] or len(self.tutti) >= LIMITE_TOTALE[0]:
                self.ip[ip] = lst
                return False
            lst.append(ora); self.ip[ip] = lst; self.tutti.append(ora)
            return True


LIMITI = Limiti()


class Gestore(BaseHTTPRequestHandler):
    server_version = "Bacheca"
    sys_version = ""

    def log_message(self, fmt, *a):
        sys.stderr.write("%s %s\n" % (self.ip(), fmt % a))

    def ip(self):
        # dietro Tailscale Funnel + nginx: il primo indirizzo di X-Forwarded-For è il visitatore (se Funnel lo passa);
        # altrimenti vale solo il limite complessivo
        return (self.headers.get("X-Forwarded-For", "").split(",")[0] or self.client_address[0]).strip()

    def rispondi(self, codice, dati):
        b = json.dumps(dati, ensure_ascii=False).encode("utf-8")
        self.send_response(codice)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(b)

    def errore(self, codice, msg):
        self.rispondi(codice, {"errore": msg})

    def interno(self):
        """Le richieste per la Dashboard: solo da 127.0.0.1 e non passate da nginx."""
        return self.client_address[0] in ("127.0.0.1", "::1") and not self.headers.get("X-Forwarded-For")

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == INTERNO:
            if not self.interno():
                return self.errore(404, "Indirizzo sconosciuto")
            with db() as c:
                righe = c.execute("SELECT id, creato, modificato, utente, nome, arma, note FROM build ORDER BY id DESC").fetchall()
            k = ("id", "creato", "modificato", "utente", "nome", "arma", "note")
            return self.rispondi(200, {"build": [dict(zip(k, r)) for r in righe]})
        if u.path != BASE:
            return self.errore(404, "Indirizzo sconosciuto")
        arma = parse_qs(u.query).get("arma", [""])[0]
        with db() as c:
            q = "SELECT id, creato, modificato, utente, nome, codice, arma, note FROM build"
            par = ()
            if arma == "-":
                q += " WHERE arma = ''"
            elif arma:
                q += " WHERE arma = ?"; par = (arma,)
            righe = c.execute(q + " ORDER BY creato DESC, id DESC LIMIT ?", par + (MAX_ELENCO,)).fetchall()
        k = ("id", "creato", "modificato", "utente", "nome", "codice", "arma", "note")
        self.rispondi(200, {"build": [dict(zip(k, r)) for r in righe]})

    def do_POST(self):
        percorso = urlparse(self.path).path
        m = re.match(r"^%s/(\d{1,9})$" % re.escape(BASE), percorso)
        if percorso != BASE and not m:
            return self.errore(404, "Indirizzo sconosciuto")
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            return self.errore(413, "Richiesta troppo grande")
        try:
            d = json.loads(self.rfile.read(n).decode("utf-8"))
            assert isinstance(d, dict)
        except Exception:
            return self.errore(400, "Dati non leggibili")
        v = {k: pulisci(d.get(k, ""), LIM[k]) for k in LIM}
        if None in v.values():
            return self.errore(400, "Un campo è troppo lungo o non valido")
        if not v["utente"] or not v["nome"]:
            return self.errore(400, "Nome utente e nome della build sono obbligatori")
        if v["arma"] and not ARMA.match(v["arma"]):
            return self.errore(400, "Arma non valida")
        if not codice_valido(v["codice"]):
            return self.errore(400, "Codice della Forgia non valido")
        if not LIMITI.consenti(self.ip()):
            return self.errore(429, "Troppe pubblicazioni: riprova tra qualche minuto")
        if m:
            return self.modifica(int(m.group(1)), v)
        token = secrets.token_urlsafe(18)
        with db() as c:
            if c.execute("SELECT 1 FROM build WHERE codice = ? AND lower(utente) = lower(?)", (v["codice"], v["utente"])).fetchone():
                return self.errore(409, "Hai già pubblicato questa build")
            cur = c.execute("INSERT INTO build (creato, utente, nome, codice, arma, note, token) VALUES (?,?,?,?,?,?,?)",
                            (int(time.time()), v["utente"], v["nome"], v["codice"], v["arma"], v["note"],
                             hashlib.sha256(token.encode()).hexdigest()))
        self.rispondi(201, {"id": cur.lastrowid, "token": token})

    def proprietario(self, c, id_build, azione):
        """None se il token (X-Token) è quello della build, altrimenti la risposta d'errore già mandata."""
        h = hashlib.sha256(self.headers.get("X-Token", "").encode()).hexdigest()
        r = c.execute("SELECT token FROM build WHERE id = ?", (id_build,)).fetchone()
        if not r:
            return self.errore(404, "Build non trovata") or True
        if not secrets.compare_digest(r[0], h):
            return self.errore(403, f"Puoi {azione} solo le build pubblicate da questo browser") or True
        return None

    def modifica(self, id_build, v):
        with db() as c:
            if self.proprietario(c, id_build, "modificare"):
                return
            if c.execute("SELECT 1 FROM build WHERE codice = ? AND lower(utente) = lower(?) AND id != ?",
                         (v["codice"], v["utente"], id_build)).fetchone():
                return self.errore(409, "Hai già pubblicato un'altra build con questo codice")
            c.execute("UPDATE build SET utente = ?, nome = ?, codice = ?, arma = ?, note = ?, modificato = ? WHERE id = ?",
                      (v["utente"], v["nome"], v["codice"], v["arma"], v["note"], int(time.time()), id_build))
        self.rispondi(200, {"id": id_build})

    def do_DELETE(self):
        percorso = urlparse(self.path).path
        m = re.match(r"^%s/(\d{1,9})$" % re.escape(INTERNO), percorso)
        if m:
            if not self.interno():
                return self.errore(404, "Indirizzo sconosciuto")
            with db() as c:
                n = c.execute("DELETE FROM build WHERE id = ?", (int(m.group(1)),)).rowcount
            return self.rispondi(200, {"ok": True}) if n else self.errore(404, "Build non trovata")
        m = re.match(r"^%s/(\d{1,9})$" % re.escape(BASE), percorso)
        if not m:
            return self.errore(404, "Indirizzo sconosciuto")
        with db() as c:
            if self.proprietario(c, int(m.group(1)), "eliminare"):
                return
            c.execute("DELETE FROM build WHERE id = ?", (int(m.group(1)),))
        self.rispondi(200, {"ok": True})


def main():
    if len(sys.argv) > 1:
        with db() as c:
            if sys.argv[1] == "lista":
                for r in c.execute("SELECT id, datetime(creato, 'unixepoch', 'localtime'), utente, nome, arma FROM build ORDER BY id DESC LIMIT 50"):
                    print(*r, sep=" | ")
            elif sys.argv[1] == "elimina" and len(sys.argv) == 3:
                n = c.execute("DELETE FROM build WHERE id = ?", (int(sys.argv[2]),)).rowcount
                print("eliminata" if n else "nessuna build con questo id")
            else:
                print(__doc__)
        return
    connetti().close()
    srv = ThreadingHTTPServer((HOST, PORT), Gestore)
    print(f"Bacheca in ascolto su {HOST}:{PORT}, database {DB}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
