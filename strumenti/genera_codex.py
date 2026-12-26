"""Genera il Codex di Alma (MkDocs Material) dal database RPG_DB_v2.xlsx.
Uscita: /home/user/alma-sito/codex (sorgenti mkdocs). La build in /wiki la fa la GitHub Action del repository.
Le pagine scritte a mano (cartella docs/guida) non vengono toccate.
Regola: nessuna percentuale di drop, solo parole (comune, raro, ...).
"""
import os, re, shutil, unicodedata, collections, math
import openpyxl

DB = "/home/user/RPG_DB_v2.xlsx"
OUT = "/home/user/alma-sito/codex"
DOCS = os.path.join(OUT, "docs")

wb = openpyxl.load_workbook(DB, read_only=True, data_only=True)


def _ore_min(m):
    h, m = divmod(m, 60)
    return (f"{h} or{'a' if h == 1 else 'e'}" if h else "") + (f" e {m} minuti" if h and m else f"{m} minuti" if m else "")

def sheet(name):
    rows = list(wb[name].iter_rows(values_only=True))
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:] if any(v is not None for v in r)]


def slug(s):
    s = unicodedata.normalize("NFKD", str(s).replace(" +", " plus")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def num(v, dec=0):
    if v is None or v == "":
        return "—"
    if dec:
        t = f"{v:,.{dec}f}"
    else:
        t = f"{round(v):,}"
    return t.replace(",", "X").replace(".", ",").replace("X", ".")


def molt(v):
    """moltiplicatore: 1.012 -> ×1,012"""
    t = f"{v:.3f}".rstrip("0").rstrip(".")
    return "×" + t.replace(".", ",")


def pct(p):
    """numero -> '12%' / '0,5%'"""
    if p is None or p == "":
        return "—"
    p = float(p)
    t = f"{p:.1f}".rstrip("0").rstrip(".") if p < 10 and p != int(p) else f"{round(p)}"
    return t.replace(".", ",") + "%"


def piu_pct(v):
    """moltiplicatore -> variazione percentuale: 1.012 -> +1,2%, 2.669 -> +167%, 1 -> —"""
    d = (v - 1) * 100
    if abs(d) < 0.05:
        return "—"
    t = f"{d:+.1f}" if abs(d) < 10 else f"{d:+.0f}"
    if t.endswith(".0"):
        t = t[:-2]
    return t.replace(".", ",") + "%"


def frequenza(p):
    """percentuale -> parola (la wiki non mostra percentuali)"""
    if not p:
        return "—"
    if p >= 70:
        return "molto frequente"
    if p >= 40:
        return "frequente"
    if p >= 10:
        return "occasionale"
    if p >= 4:
        return "raro"
    return "molto raro"


def write(rel, text):
    path = os.path.join(DOCS, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if rel.endswith(".md"):
        text = text.rstrip() + "\n\n<!-- Pagina generata dal database del bot: i dati si correggono nel database, i testi chiedendo a Claude. -->"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def infobox(titolo, righe):
    """riquadro informativo a destra, come nelle voci di Wikipedia"""
    out = ['<div class="infobox" markdown>', "", f'<p class="infobox-titolo">{titolo}</p>', "",
           "| | |", "|---|---|"]
    out += [f"| {k} | {str(v).replace('|', '/')} |" for k, v in righe if v not in (None, "", "—")]
    return "\n".join(out + ["", "</div>", ""])


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |")
    return "\n".join(out)


def selettore(chiave, etichetta, opzioni, scelta=None):
    """menu a tendina: mostra solo i blocchi con data-v uguale al valore scelto (senza JavaScript si vedono tutti)"""
    scelta = str(opzioni[0][0] if scelta is None else scelta)
    opt = "".join(f'<option value="{v}"{" selected" if str(v) == scelta else ""}>{t}</option>' for v, t in opzioni)
    return f'<p class="selettore"><label>{etichetta} <select data-sel="{chiave}">{opt}</select></label></p>\n'


def blocco(chiave, v, titolo, testo):
    """blocco legato a un menu a tendina (il titolo si vede solo senza JavaScript)"""
    return (f'<div class="blocco" data-blocco="{chiave}" data-v="{v}" markdown>\n\n'
            f'<p class="blocco-titolo">{titolo}</p>\n\n{testo}\n\n</div>\n')


ROMANI = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

# ---------------------------------------------------------------- dati
luoghi = sheet("spedizioni_luoghi")
sped_drop = sheet("spedizioni_drop")
mostri_stat = sheet("bilancio_mostri")
drop_ciclo = sheet("drop_mostri_ciclo")
ticket_sfida = sheet("ticket_sfida_drop")
oggetti = sheet("oggetti_nuovi")
armi = sheet("armi")
rami = sheet("armi_rami")
for _r in rami:
    _r["caratteristica"] = _r["caratteristica"].replace("molt. critico", "danno critico")
classi = {r["id"]: r["tipo"] for r in sheet("tipoArma") if r["id"] and r["id"] <= 15}
set_arm = sheet("armature_set")
pezzi = sheet("armature_pezzi")
tiers = sheet("armature_tier")
abil = sheet("abilita_nuove")
comb = sheet("abilita_combinate")
gemme = sheet("gemme_nuove")
SSLUG = {x["id_set"]: slug(x["nome"]) for x in set_arm}
param = {r["voce"]: r["formula / valore"] for r in sheet("bilancio_parametri")}

ogg_nome = {r["id"]: r["nome"] for r in oggetti}
OID = {r["nome"]: r["id"] for r in oggetti}
# oggetti con una pagina: niente oggetti del gacha e niente vecchi ticket di un solo mostro (1300-1400)
GACHA = {o["id"] for o in oggetti if "riservato al gacha" in (o["fonte"] or "")}
VISIBILI = [o for o in oggetti if o["id"] not in GACHA and not (1300 <= o["id"] < 1401)]
OSLUG = {o["id"]: slug(o["nome"]) for o in VISIBILI}
GSLUG = {g["id"]: slug(g["nome"]) for g in gemme}
assert len(set(OSLUG.values()) | set(GSLUG.values())) == len(OSLUG) + len(GSLUG)


def olink(i, rel="../oggetti/", nome=None):
    """oggetto -> link alla sua pagina"""
    nome = nome or ogg_nome.get(i, "?")
    return f"[{nome}]({rel}{OSLUG[i]}.md)" if i in OSLUG else nome


def glink(i, rel="../oggetti/", nome=None):
    """gemma -> link alla sua pagina"""
    return f"[{nome or GEMMA_N[i]}]({rel}{GSLUG[i]}.md)"


GEMMA_N = {g["id"]: g["nome"] for g in gemme}
AB = {a["id"]: a for a in abil}
ABSLUG = {a["id"]: slug(a["nome"]) for a in abil}
# 0.11.4: gemme Maestro e Dio (per classe d'arma, id 2000 + classe×10 + n), con più abilità e create da altre gemme
MG_FASCE = ("maestro", "dio")
MG = [g for g in gemme if g["fascia"] in MG_FASCE]
MG_CLASSE = {g["id"]: (g["id"] - 2000) // 10 for g in MG}
MG_AB = collections.defaultdict(list)       # gemma -> [(id abilità, punti)], la principale per prima
for g in MG:
    MG_AB[g["id"]].append((g["id_abilita"], g["punti"]))
for r in sheet("gemme_abilita"):
    MG_AB[r["id_gemma"]].append((r["id_abilita"], r["punti"]))
MG_RIC = collections.defaultdict(list)      # gemma -> [(id gemma materiale, qta)]
for r in sheet("gemme_ricette"):
    MG_RIC[r["id_gemma"]].append((r["id_gemma_materiale"], r["qta"]))


def mg_abilita(g, rel="../abilita/"):
    return ", ".join(f"[{AB[a]['nome']}]({rel}{ABSLUG[a]}.md) +{q}" if a in AB else str(a) for a, q in MG_AB[g["id"]])


def mg_ricetta(g, rel="../oggetti/"):
    return [f"{glink(x, rel)} ×{q}" for x, q in MG_RIC[g["id"]]]


CICLI = list(range(1, 11))

# mostri: grado -> nome (ciclo 1)
MOSTRI = {r["grado"]: r["mostro"] for r in mostri_stat if r["ciclo"] == 1}
STAT = collections.defaultdict(list)
for r in mostri_stat:
    STAT[r["mostro"]].append(r)
MSLUG = {g: f"{g:03d}-{slug(n)}" for g, n in MOSTRI.items()}
NOME2G = {n: g for g, n in MOSTRI.items()}

# drop dei mostri (oggetti 1-300): "Mostro (grado g) · rarità"
DROP = collections.defaultdict(list)
for r in oggetti:
    m = re.match(r"(.+) \(grado (\d+)\) · (comune|non comune|raro)$", r["fonte"] or "")
    if m and r["id"] <= 300:
        DROP[int(m.group(2))].append((m.group(3), r["nome"], r["id"]))
# ticket mostro
# 0.10.8: un ticket per ogni gruppo di 20 mostri (1421-1425); i vecchi ticket di un mostro (1300 + grado) si convertono
TICKET_GRADO = {r["id"]: r for r in oggetti if 1421 <= r["id"] <= 1425}
BOX_DI = {}   # nome del ticket di grado -> box che lo contengono
for r in oggetti:
    for m in re.finditer(r"contiene (\d) (Ticket mostri \d+-\d+)", r["fonte"] or ""):
        BOX_DI.setdefault(m.group(2), []).append(r["nome"])
def ticket_di(g):
    a = (g - 1) // 20 * 20 + 1
    return f"Ticket mostri {a}-{a + 19}"

# materiale -> armi che lo usano
USO_ARMI = collections.defaultdict(set)
for a in armi:
    for k in (1, 2, 3):
        if a.get(f"mat{k}_id"):
            USO_ARMI[a[f"mat{k}_id"]].add((a["classe"], a["ramo"]))

ARMI_ID = {a["id"]: a for a in armi}
EXTRA_DA = collections.defaultdict(list)   # 0.11: armi di partenza in più (weapon_extra_upgrades)
for _e in sheet("armi_extra"):
    EXTRA_DA[_e["weapon_id"]].append(_e["from_id"])
CSLUG = {c: slug(n) for c, n in classi.items()}
# nomi alternativi delle classi (nel bot resta il nome del database)
ALIAS_CLASSE = {"Duals": "Doppie lame"}
for _c, _n in list(classi.items()):
    if _n in ALIAS_CLASSE:
        classi[_c] = f"{_n} ({ALIAS_CLASSE[_n]})"

# moltiplicatori di classe (motore del bot 0.11.4)
CLASSE = {1: (1.2, 3.2, "cariche 1,2 / 1,8 / 2,5; supercarica 3,2 senza critico"),
          2: (1.2, 1.4, "1,2 / 1,4 / 1,4; critico di base ×1,45"),
          3: (1.2, 1.4, "1,2 / 1,4 / 1,4; secondo colpo del 20% (20/30/40%)"),
          4: (1.2, 2.0, "1,2 / 1,5 / 2,0"), 5: (1.2, 2.0, "note 1,2 / 1,4; recital 2 (due volte)"), 6: (1.2, 1.7, "1,2 / 1,4 / 1,7; difesa ignorata 80% al primo colpo, poi 40%"),
          7: (1.32, 2.16, "1,2 / 1,4 / 1,8: +10% il primo giro, poi +20%"), 8: (1.2, 1.87, "1,2 / 1,4 / 1,7; +5% dal 4° colpo, +10% con tre estratti"), 9: (1.2, 3.0, "1,2 / 1,4; scarica 2,8; ascia 1,3 / 1,5 / 3"),
          10: (1.2, 2.16, "ascia 1,2 / 1,5 / 1,8 (+20% alla trasformazione), spada 1,4 / 1,4 / 2"), 11: (1.2, 1.8, "1,2 / 1,4 / 1,8; spari che ignorano la difesa"),
          12: (1.2, 1.2, "+0,05 per ogni stato sul mostro"), 13: (1.2, 1.8, "un colpo potenziato da ×1,1 a ×1,5 in più"),
          14: (1.2, 1.9, "1,2 / 1,5 / 1,9"), 15: (1.2, 1.875, "1,2 / 1,5 / 1,5; ryuki che esplode al 3° colpo (+25%)")}

# ---------------------------------------------------------------- pulizia
GENERATE = ["index.md", "stile.css", "spedizioni", "mostri", "armi", "armature", "abilita", "gemme", "talismani",
            "oggetti", "mercato", "villaggio", "achievement", "profilo", "glossario", "equipaggiamento", "guida/index.md", "js"]
os.makedirs(os.path.join(DOCS, "guida"), exist_ok=True)
for g in GENERATE:
    pth = os.path.join(DOCS, g)
    if os.path.isdir(pth):
        shutil.rmtree(pth)
    elif os.path.isfile(pth):
        os.remove(pth)

# ---------------------------------------------------------------- home
_g = os.path.join(DOCS, "guida")
_nov = os.path.join(_g, "04-novita.md")
VERSIONE = ""
if os.path.isfile(_nov):
    _mv = re.search(r"^## Versione (.+)$", open(_nov, encoding="utf-8").read(), re.M)
    VERSIONE = _mv.group(1).strip() if _mv else ""


def card(icona, titolo, link, testo):
    return f"-   :material-{icona}: **[{titolo}]({link})**\n\n    ---\n    {testo}\n"


write("index.md", "\n".join([
    "---", "hide:", "  - navigation", "  - toc", "---", "",
    "# Codex di Alma", "",
    "Il **Codex** è il manuale di **Alma**, il bot di caccia della Gilda su Discord: come si gioca, cosa fanno armi e abilità, "
    "dove trovare i materiali. I dati (mostri, armi, armature, prezzi…) vengono direttamente dal database del bot." + (f" Aggiornato alla **versione {VERSIONE}**." if VERSIONE else ""), "",
    '!!! tip "Nuovo cacciatore? Inizia da qui"',
    "    1. Leggi **[Come si gioca](guida/01-come-si-gioca.md)**: la caccia, la stamina e le ricompense in cinque minuti.",
    "    2. Tieni a portata di mano i **[Comandi](guida/02-comandi.md)**, il **[Glossario](glossario/index.md)** e le **[Domande frequenti](guida/05-domande-frequenti.md)**.",
    "    3. Scegli un'**[arma](armi/index.md)** e prova i set nella **[Forgia di Gemma](/forgia/)**.", "",
    "## Manuale del cacciatore", "",
    '<div class="grid cards" markdown>', "",
    card("compass", "Come si gioca", "guida/01-come-si-gioca.md", "La caccia, la stamina, le fughe, le missioni e il sacco abbandonato."),
    card("slash-forward-box", "Comandi", "guida/02-comandi.md", "Tutti i comandi del bot e a cosa servono."),
    card("account-circle", "Giocatori", "profilo/index.md", "Statistiche per livello, sblocchi, esperienza e profilo."),
    card("sword-cross", "Stati e danni", "guida/03-stati-e-danni.md", "Come si calcola un colpo, gli stati del mostro e il contrattacco."),
    card("map-marker-path", "Spedizioni", "spedizioni/index.md", f"Il Palico e i {len(luoghi)} luoghi da esplorare."),
    card("home-group", "Villaggio", "villaggio/index.md", "Gli edifici della Gilda, la Balista e i raid."),
    card("storefront", "Mercato", "mercato/index.md", "Cosa si compra, cosa si vende e a quanto."),
    card("trophy", "Achievement", "achievement/index.md", "Obiettivi, titoli e trofei."),
    "</div>", "",
    "## Enciclopedia", "",
    '<div class="grid cards" markdown>', "",
    card("paw", "Mostri", "mostri/index.md", f"I {len(MOSTRI)} mostri, ciclo per ciclo, e i materiali che lasciano."),
    card("sword", "Armi", "armi/index.md", f"Le {len(classi)} classi, le loro combo e tutte le {len(armi)} armi."),
    card("tshirt-crew", "Armature", "armature/index.md", f"Le {len(set_arm)} armature, pezzo per pezzo e tier per tier."),
    card("star-four-points", "Abilità", "abilita/index.md", f"Le {len(abil)} abilità e dove trovarle."),
    card("diamond-stone", "Gemme", "gemme/index.md", f"Le {len(gemme)} gemme da incastonare."),
    card("necklace", "Talismani", "talismani/index.md", "Talismani del Fabbro e dei Box di gilda."),
    card("bag-personal", "Oggetti", "oggetti/index.md", "Materiali, risorse, gioielli, ticket e consumabili."),
    card("book-alphabet", "Glossario", "glossario/index.md", "I termini del gioco spiegati in breve."),
    "</div>", "",
    "## Strumenti", "",
    '<div class="grid cards" markdown>', "",
    card("shield-sword", "Forgia di Gemma", "/forgia/", "Il simulatore di set: arma, armatura, gemme e talismano, con abilità e danni."),
    card("bulletin-board", "Bacheca delle build", "/forgia/#bacheca", "Le build condivise dagli altri cacciatori."),
    card("newspaper-variant", "Novità", "guida/04-novita.md", "Cosa è cambiato nelle ultime versioni del bot."),
    "</div>",
]))

# ---------------------------------------------------------------- spedizioni
ORD = {"comune": 0, "non comune": 1, "raro": 2, "box": 3}
LSLUG = {l["luogo"]: slug(l["luogo"]) for l in luoghi}
s = ["# Spedizioni", "",
     "Il tuo **Palico** va in spedizione a raccogliere materiali mentre tu cacci. Ogni luogo si sblocca a un livello del cacciatore: "
     "apri un luogo per vedere cosa si trova e con quale probabilità.", "",
     "## Luoghi", "",
     table(["Luogo", "Si sblocca al livello", "Box di gilda (probabilità a viaggio)"],
           [(f"[{l['luogo']}]({LSLUG[l['luogo']]}.md)", l["livello"], f"{olink(l['id_box'], '../oggetti/', l['box'])} ({pct(l['chance_box_%'])})") for l in luoghi]),
     "",
     "## Come funziona", "",
     "- Il Palico si manda con `/spedizione` o dal bottone **Spedizione** della Bacheca, e sta via **20 minuti**.",
     "- **Spedizione notturna** (dalla 0.12): il Palico sta via **8 ore** e il bottino si tira **5 volte** (6 col [Visore notturno](#miaosmith), dalla 0.12.2; 6 ore invece di 8 con i [Ninja Tabi](#miaosmith), dalla 0.12.4). Comoda per la notte o quando non giochi.",
     "- **Un viaggio alla volta**: prima di ripartire va riscattato il bottino. Puoi richiamarlo durante il viaggio, ma il viaggio va perso.",
     "- Al ritorno il tuo nome compare nella **Cassetta delle lettere** sotto la Bacheca (dalla 0.12 ce n'è una copia anche in **alma-village**): **Riscatta** (lì o nel menu Spedizione) consegna il bottino.",
     "- Ogni oggetto del luogo si tira **a parte** con la sua probabilità: da un viaggio tornano più oggetti, in quantità variabili.",
     "- Il Palico **non torna mai senza materiali**: se non ha trovato niente, porta l'oggetto più comune del luogo.",
     "- Quando trova un **Box di gilda**, ne porta **1** (94%), **2** (5%) o **3** (1%).",
     "- **Bonus del livello:** ogni 50 livelli del cacciatore ogni oggetto trovato è **+2** (livello 150: +6), contando il livello al ritiro. I Box di gilda non hanno bonus.",
     "- Puoi dare un nome al Palico con `/rinomina`.",
     "- Il Palico può avere un equipaggiamento suo, dal **Miaosmith**: vedi [sotto](#miaosmith).", "",
     "## Box di gilda", "",
     "Si aprono con `/apri box` o con il bottone 🎁 **Box di gilda** della Bacheca. Ogni box dà **2 ticket mostri** del suo gruppo (il leggendario **3**), "
     "**2 oggetti comuni e 1 non comune** a caso tra quelli delle spedizioni dove si trova (dalla 0.12.1 solo dei luoghi che hai già sbloccato con il tuo livello), e a volte un [talismano casuale](../talismani/index.md#dai-box-di-gilda). "
     "Dal **livello 200** ogni box ha anche il **10%** di un [Ticket dungeon](../oggetti/ticket-dungeon.md) (vedi [Dungeon](../guida/07-dungeon.md)). I box non si vendono.", "",
     "Anche chi colpisce un mostro della caccia che viene ucciso (non dalle missioni) può trovare un box, in base al **proprio livello**: "
     "si tira per ogni box che il tuo Palico può già trovare, uno per uno. Il più alto sbloccato esce all'**1%**, quello prima al **2%**, gli altri al **3%**.", "",
     table(["Dal livello", "Box possibili dalla caccia"],
           [("1", "bronzo 1%"), ("35", "argento 1%, bronzo 2%"), ("90", "oro 1%, argento 2%, bronzo 3%"),
            ("150", "platino 1%, oro 2%, argento e bronzo 3%"), ("180", "diamante 1%, platino 2%, oro, argento e bronzo 3%"),
            ("200", "leggendario 1%, diamante 2%, gli altri 3%")]), "",
     "Dalla 0.12 la probabilità di box dei luoghi è il **25%** a viaggio (prima 5%, 4%, 3% o 2% secondo il luogo), e anche un "
     "[sacco abbandonato](../guida/01-come-si-gioca.md) può dare un box (15%).", ""]
_CAT_SET = [("Arboricolo", "piante e insetti", 1601), ("Scavatore", "minerali", 1602), ("Gioielliere", "gioielli", 1603),
            ("Razziatore", "Box di gilda", 1604), ("Velocista", None, 1605), ("Visore notturno", "notte", 1606), ("Ninja Tabi", "tabi", 1607)]
_CAT_PEZZI = {  # dal codice del bot 0.12 (alma/miaosmith.py PIECES): set -> [(pezzo, {materiale: qta}, zenny)]
    "Arboricolo": [("Elmo", {1008: 60, 1009: 60, 1206: 30}, 60000), ("Cotta", {1007: 80, 1010: 80, 1206: 40}, 90000)],
    "Scavatore": [("Elmo", {1120: 60, 1121: 60, 1106: 30}, 60000), ("Cotta", {1122: 80, 1112: 80, 1106: 40}, 90000)],
    "Gioielliere": [("Elmo", {1406: 30, 1407: 30}, 60000), ("Cotta", {1406: 40, 1407: 40}, 90000)],
    "Razziatore": [("Elmo", {1418: 4}, 60000), ("Cotta", {1418: 6}, 90000)],
    "Velocista": [("Elmo", {1008: 40, 1120: 40, 1206: 20, 1406: 15, 1418: 2}, 60000),
                  ("Cotta", {1009: 50, 1121: 50, 1206: 25, 1407: 20, 1418: 3}, 90000)],
    "Visore notturno": [("Elmo", {1008: 60, 1112: 60, 1122: 30}, 60000)],  # 0.12.2: un solo pezzo
    "Ninja Tabi": [("Piedi", {1007: 60, 1120: 60, 1206: 30}, 60000)],  # 0.12.4: un solo pezzo, ai piedi
}
_ONOME = {o["id"]: o["nome"] for o in oggetti}
_cat = []
for _n, _cosa, _g in _CAT_SET:
    for _pz, _mat, _z in _CAT_PEZZI[_n]:
        _cat.append((_n if _cosa in ("notte", "tabi") else f"{_pz} {_n}",
                     "spedizioni −5 minuti" if _cosa is None else "spedizioni notturne: bottino ×6 invece di ×5" if _cosa == "notte" else "spedizione notturna di 6 ore invece di 8" if _cosa == "tabi" else f"{_cosa} +150%",
                     "<br>".join(f"{olink(k, '../oggetti/', _ONOME.get(k, k))} ×{q}" for k, q in _mat.items()), num(_z), olink(_g, "../oggetti/", _ONOME.get(_g, _g))))
s += ["## Miaosmith", "",
      "Dalla 0.12, nel menu **Spedizione** (o dal bottone **Miaosmith** della bacheca di alma-village), il Palico indossa un **elmo** e una **cotta**. "
      "Dalla 0.12.4 c'è anche un terzo posto, i **piedi**, per i Ninja Tabi. Ci sono **7 set** e ogni pezzo dà **1 punto** dell'abilità del suo set:", "",
      "- **Arboricolo**, **Scavatore**, **Gioielliere**, **Razziatore**: per ogni punto, i ritrovamenti del loro tipo pesano **+150%**. "
      "La probabilità totale del luogo resta la stessa: gli altri ritrovamenti diventano un po' meno probabili.",
      "- **Velocista**: ogni punto toglie **5 minuti** alla spedizione (mai sotto i 5 minuti).",
      "- **Visore notturno** (dalla 0.12.2): un set di **un solo pezzo**, l'elmo. Le spedizioni notturne tirano il bottino **6 volte** invece di 5; "
      "è **+1 al massimo**, anche aggiungendo la sua gemma del gatto.",
      "- **Ninja Tabi** (dalla 0.12.4): un set di **un solo pezzo**, ai **piedi**, che si indossa insieme a elmo e cotta (anche col Visore notturno). "
      "La spedizione notturna dura **6 ore** invece di 8; vale **una volta sola**, anche aggiungendo la sua gemma del gatto.", "",
      "Ogni pezzo ha **2 slot** per le **gemme del gatto**: ogni gemma vale 1 punto della sua abilità, ma dalle gemme il Palico prende **al massimo 1 punto** per abilità. "
      "Una gemma del gatto si ottiene **sciogliendo** un pezzo (8 materiali rari di 3 mostri tra l'1 e il 30, per il Visore notturno dei mostri 31-33, per i Ninja Tabi dei mostri 34-36, e 20.000 zenny); le gemme incastonate tornano nell'inventario. "
      "Un solo esemplare per pezzo.", "",
      table(["Pezzo", "Effetto (per punto)", "Materiali", "Zenny", "Sciolto dà"], _cat)]
write("spedizioni/index.md", "\n".join(s))
for k, l in enumerate(luoghi):
    righe = []
    for d in sorted([d for d in sped_drop if d["id_luogo"] == l["id"]], key=lambda d: ORD[d["rarità"]]):
        q = f"{d['qta_min']}" if d["qta_min"] == d["qta_max"] else f"{d['qta_min']}–{d['qta_max']}"
        righe.append((olink(d["id_oggetto"], "../oggetti/", d["oggetto"]), d["rarità"], pct(d["chance_%"]), q))
    prev = f"[← {luoghi[k-1]['luogo']}]({LSLUG[luoghi[k-1]['luogo']]}.md)" if k else ""
    nxt = f"[{luoghi[k+1]['luogo']} →]({LSLUG[luoghi[k+1]['luogo']]}.md)" if k + 1 < len(luoghi) else ""
    write(f"spedizioni/{LSLUG[l['luogo']]}.md", "\n".join([
        f"# {l['luogo']}", "",
        f"**Si sblocca al livello {l['livello']}.** Ogni oggetto si tira a parte a ogni viaggio; la quantità è per ogni uscita, "
        f"+2 ogni 50 livelli del cacciatore (non per i box). [Come funzionano le spedizioni](index.md#come-funziona)", "",
        table(["Oggetto", "Rarità", "Probabilità", "Quantità"], righe), "", "---", "",
        f"{prev}{' · ' if prev and nxt else ''}{nxt}"]))

# ---------------------------------------------------------------- mostri
def prob_materiali(ciclo):
    """dal bot 0.11 (alma/balance.py material_chances): % di comune, non comune, raro; oltre 100 = +2 pezzi, max 200"""
    m1 = 100 + 20 * (ciclo - 1)
    m2 = 100 + 20 * (ciclo - 4) if ciclo >= 4 else {2: 30, 3: 60}.get(ciclo, 0)
    m3 = {5: 5, 6: 30, 7: 35, 8: 60, 9: 65, 10: 100}.get(ciclo, 0)
    return tuple(min(x, 200) for x in (m1, m2, m3))


def pct_mat(x):
    if x == 0:
        return "—"
    if x <= 100:
        return f"{x}%"
    return f"{x}% (sicuro + {x - 100}% di 2 pezzi in più)" if x < 200 else "200% (sicuro + 2 pezzi in più)"


def ts_ciclo(c):
    """ticket sfida possibili a un ciclo: [(id, nome, quota %)]"""
    return [(r["id_ticket"], r["ticket"], r["quota_%"]) for r in ticket_sfida
            if r["ciclo_da"] <= c and (r["ciclo_a"] is None or c <= r["ciclo_a"])]


TS_PCT = "25% da ogni mostro (dalla 0.12; prima 1% ogni 4 gradi del mostro, fino al 25%)"
TICKET_ID = {f"Ticket mostri {a}-{a + 19}": OID[f"Ticket mostri {a}-{a + 19}"] for a in range(1, 101, 20)}
s = ["# Mostri", "",
     f"I **{len(MOSTRI)} mostri** della caccia arrivano in ordine di grado, dal più facile al più difficile. Battuto l'ultimo si passa al **ciclo** dopo: "
     "gli stessi mostri, più forti e con bottino migliore. I cicli sono **10**; dopo il 10 si ripete il 10. "
     "Scegli il ciclo dal menu; apri un mostro per vedere cosa lascia.", "",
     '??? info "Come crescono i mostri"',
     "    Dal **mostro 101** (cioè dal ciclo 2) i mostri hanno vita **×1,21** e difesa **×1,155**; dalla 0.11.1 la difesa di tutti i mostri della caccia è **−5%**. "
     "L'attacco cresce poco a poco lungo tutti i 1000 mostri, da +0% al mostro 1 fino a +15% al mostro 1000; l'esperienza scende poco a poco, fino a −70% al mostro 1000, "
     "ma non cala mai da un mostro al successivo (dal mostro 819 resta ferma). Salendo di ciclo, dal 1 al 10, la **vita** cresce fino a **+45%** e la **difesa** cala fino a **−25%**, e i pezzi dei drop calano fino a **−10%**.", "",
     "    Il **livello consigliato** conta anche per l'[esperienza](../profilo/index.md#esperienza-e-livelli). "
     "La [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione) del Villaggio fanno salire o scendere la caccia di un ciclo.", "",
     "## Elenco dei mostri", "",
     selettore("ciclo", "Ciclo", [(c, f"Ciclo {c}") for c in CICLI])]
for c in CICLI:
    righe = []
    for g, n in sorted(MOSTRI.items()):
        r = sorted(STAT[n], key=lambda r: r["ciclo"])[c - 1]
        righe.append((g, f"[{n}]({MSLUG[g]}.md)", r["livello_ideale"], num(r["vita"]), num(r["difesa"]), num(r["attacco"]), num(r["xp"]), num(r["zenny"])))
    s.append(blocco("ciclo", c, f"Ciclo {c}", table(["Grado", "Mostro", "Livello consigliato", "Vita", "Difesa", "Attacco", "Esperienza", "Zenny"], righe)))
s += ["## Rarità dei materiali per ciclo", "",
      "Ogni mostro ha tre materiali: uno comune, uno non comune e uno raro. Quando il mostro muore, per chi l'ha colpito "
      "**ogni materiale si tira a parte**, con la probabilità della tabella.", "",
      table(["Ciclo", "Comune", "Non comune", "Raro"], [(c, *(pct_mat(x) for x in prob_materiali(c))) for c in CICLI]), "",
      "- **Oltre il 100%** il materiale esce sicuro e il resto è la probabilità di avere **2 pezzi in più**. Il massimo è **200%**.",
      "- **Quantità di ogni uscita** (dalla 0.11.1): un numero a caso **da 1 al massimo**. Il massimo è 3 pezzi, +1 ogni 100 livelli, "
      "a volte 1-3 in più per fortuna e +2 se il materiale supera il 100% e il tiro riesce, il tutto **moltiplicato per il ciclo**. "
      "L'abilità [Fortuna](../abilita/fortuna.md) moltiplica poi gli oggetti ottenuti ×1,3 / ×1,5.",
      "- [Benedizione](../abilita/benedizione.md): se un materiale non esce, il tiro si ritenta una volta.",
      "- Il sacco abbandonato e la [parte recisa](../guida/03-stati-e-danni.md#parti-del-mostro) danno invece un solo materiale: nei primi cicli quasi sempre il comune, nei cicli alti più spesso il non comune e il raro.", "",
      "## Ticket", "",
      f"- **Ticket mostri**: chi colpisce un mostro della caccia che viene ucciso ha il **10%** di ricevere il ticket del suo gruppo di 20 (serve a postare una [missione](../guida/01-come-si-gioca.md#le-missioni)).",
      f"- **Ticket sfida**: {TS_PCT}. Quale ticket esce dipende dal ciclo:", ""]
grp = collections.OrderedDict()
for r in ticket_sfida:
    k = (str(r["ciclo_da"]) if r["ciclo_a"] == r["ciclo_da"] else f"{r['ciclo_da']}–{r['ciclo_a']}") if r["ciclo_a"] else f"{r['ciclo_da']} e oltre"
    grp.setdefault(k, []).append(f"{olink(r['id_ticket'], '../oggetti/', r['ticket'])} ({pct(r['quota_%'])})")
s += [table(["Cicli", "Ticket sfida possibili"], [(k, ", ".join(v)) for k, v in grp.items()]), "",
      "Chi colpisce il mostro può trovare anche un [Box di gilda](../spedizioni/index.md#box-di-gilda), in base al proprio livello."]
write("mostri/index.md", "\n".join(s))

for g, n in sorted(MOSTRI.items()):
    st = sorted(STAT[n], key=lambda r: r["ciclo"])
    sets = [f"[{x['nome']}](../armature/{SSLUG[x['id_set']]}.md)" for x in set_arm if x["mostro"] == n]
    mats = sorted(DROP[g], key=lambda x: ORD[x[0]])
    tsp = min(25, (g + 3) // 4)
    tk = ticket_di(g)
    p = [f"# {n}", "",
         f"Mostro di **grado {g}** su {len(MOSTRI)}. Livello consigliato: **{st[0]['livello_ideale']}** al ciclo 1, **{st[-1]['livello_ideale']}** al ciclo 10.", "",
         "## Drop", "",
         selettore("ciclo", "Ciclo", [(c, f"Ciclo {c}") for c in CICLI])]
    for c in CICLI:
        pm = prob_materiali(c)
        righe = [(olink(oid, "../oggetti/", nome), rar, pct_mat(pm[ORD[rar]])) for rar, nome, oid in mats]
        righe.append((olink(TICKET_ID[tk], "../oggetti/", tk), "ticket", "10%"))
        righe.append((" o ".join(f"{olink(i, '../oggetti/', t)} ({pct(q)})" for i, t, q in ts_ciclo(c)), "ticket sfida", f"{tsp}%"))
        p.append(blocco("ciclo", c, f"Ciclo {c}", table(["Oggetto", "Tipo", "Probabilità"], righe)))
    p += ["Ogni oggetto si tira a parte, solo per chi ha colpito il mostro. Quantità e regole: [rarità dei materiali per ciclo](index.md#rarita-dei-materiali-per-ciclo). "
          "Chi colpisce il mostro può trovare anche un [Box di gilda](../spedizioni/index.md#box-di-gilda), in base al proprio livello.", "",
          "## Statistiche per ciclo", "",
          table(["Ciclo", "Livello consigliato", "Vita", "Difesa", "Attacco", "Esperienza", "Zenny"],
                [(r["ciclo"], r["livello_ideale"], num(r["vita"]), num(r["difesa"]), num(r["attacco"]), num(r["xp"]), num(r["zenny"])) for r in st])]
    usi = collections.defaultdict(set)
    for _, _, oid in DROP[g]:
        for c, ramo in USO_ARMI.get(oid, ()):
            usi[ramo].add(c)
    if usi or sets:
        p += ["", "## I suoi materiali servono per", ""]
        if sets:
            p.append("- **Armatura:** " + ", ".join(sets))
        for ramo, cs in sorted(usi.items()):
            p.append(f"- **Armi, ramo {ramo}:** " + ", ".join(f"[{classi[c]}](../armi/{CSLUG[c]}.md)" for c in sorted(cs)))
    prev = f"[← {MOSTRI[g-1]}]({MSLUG[g-1]}.md)" if g > 1 else ""
    nxt = f"[{MOSTRI[g+1]} →]({MSLUG[g+1]}.md)" if g < len(MOSTRI) else ""
    p += ["", "---", "", f"{prev}{' · ' if prev and nxt else ''}{nxt}"]
    write(f"mostri/{MSLUG[g]}.md", "\n".join(p))

# ---------------------------------------------------------------- armi
DESC_CLASSE = {
    1: "Colpi lenti e potenti: le cariche crescono, e i critici fanno arrivare prima la carica più forte.",
    2: "Combo di tre colpi sempre più forti con oli che applicano stati; i critici fanno più danni che con le altre armi.",
    3: "Colpi rapidi che possono raddoppiare e fanno sanguinare ed esplodere il mostro.",
    4: "Combo di colpi sempre più forti che mandano il mostro KO.",
    5: "Due note e un recital, due volte: il recital è il colpo più forte e suona una melodia per tutta la squadra (attacco, affinità, difesa o recupero stamina secondo le note); il secondo fa più danno se hai suonato note diverse.",
    6: "Passa la difesa del mostro (soprattutto al primo colpo) e ne riduce i colpi; il critico avvelena.",
    7: "Giri da tre colpi che diventano più forti dal secondo giro in poi; il critico fa sanguinare.",
    8: "Tre colpi raccolgono gli estratti, tre li sfruttano; ogni colpo avvelena.",
    9: "Carica le fiale e poi scarica; un critico sulla scarica trasforma l'arma fino al colpo finale dell'ascia.",
    10: "Tre colpi d'ascia, il primo applica una fiala; al terzo si trasforma in spada per altri tre colpi.",
    11: "Oltre ai colpi normali spara colpi che ignorano la difesa del mostro; ogni terzo colpo piazza un esplosivo e può sparare una raffica.",
    12: "Proiettili con stati a caso; più stati ha il mostro, più fa danni.",
    13: "Colpi potenziati sempre più probabili nel giro di tre, che fanno sanguinare il mostro.",
    14: "Tre colpi sempre più forti; schiva i contrattacchi.",
    15: "Ryuki che abbassa la difesa e lo fa esplodere al terzo colpo; ogni colpo può mandare il mostro KO.",
}

def ramo_base(v):
    """'Iniziale III' -> 'Iniziale'"""
    if not v:
        return "—"
    return re.sub(r"\s+[IVX]+$", "", str(v))

TIPO_CLASSE = {**{k: "da taglio" for k in (1, 2, 3, 6, 7, 8, 9, 10, 11)}, 4: "contundente", 5: "contundente", 15: "da taglio e contundente",
               12: "a distanza", 13: "a distanza", 14: "a distanza"}
ROMANI = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}

def rami_albero(c):
    """Rami della classe c come albero, dai dati: {ramo: (padre, versione del padre, [(altro padre, versione)])}."""
    out = {}
    for r in rami:
        mie = sorted([a for a in armi if a["classe"] == c and a["ramo"] == r["ramo"]], key=lambda a: a["versione"])
        if not mie:
            continue
        a = mie[0]; da = ARMI_ID.get(a["upgrades_from"])
        altre = [(ARMI_ID[x]["ramo"], ARMI_ID[x]["versione"]) for x in EXTRA_DA.get(a["id"], []) if x in ARMI_ID]
        out[r["ramo"]] = (da["ramo"] if da else None, da["versione"] if da else None, altre)
    return out

def albero_svg(c, link=False):
    """Albero dei potenziamenti (SVG): ogni ramo è un riquadro, le frecce dicono da quale versione si passa al ramo dopo."""
    T = rami_albero(c); NOME = {r["ramo"]: r["nome nell'arma"] for r in rami}
    figli = collections.defaultdict(list)
    for k, (pa, _, _) in T.items():
        if pa:
            figli[pa].append(k)
    prof = {}
    def depth(k):
        if k not in prof:
            pa, _, alt = T[k]
            prof[k] = 0 if not pa else 1 + max([depth(pa)] + [depth(x) for x, _ in alt if x in T])
        return prof[k]
    for k in T:
        depth(k)
    riga, n = {}, [0]
    chiusi = not any(pa for pa, _, _ in T.values())   # 0.11.7: rami indipendenti, nessuna freccia
    def posa(k):
        if not figli[k]:
            riga[k] = n[0]; n[0] += 1
        else:
            for f in figli[k]:
                posa(f)
            riga[k] = sum(riga[f] for f in figli[k]) / len(figli[k])
    for k in T:
        if not T[k][0]:
            posa(k)
    if chiusi:
        for j, k in enumerate(T):
            prof[k], riga[k] = j % 5, j // 5
        n[0] = (len(T) + 4) // 5
    for k, (pa, _, altre) in T.items():   # un ramo con più strade (il Finale) sta a metà fra tutti i suoi rami di partenza
        if altre:
            ps = [pa] + [x for x, _ in altre if x in T]
            riga[k] = sum(riga[x] for x in ps) / len(ps)
    W, H, DX, DY, M = 150, 46, (170 if chiusi else 200), 62, 8
    # colori scritti nel disegno (così si vede bene anche se il foglio di stile è vecchio o in cache); stile.css li può ritoccare
    COL = {"iniziale": ("#eee8dc", "#8a7a5c"), "fattoria": ("#e3e1d8", "#7d7a6c"), "brutale": ("#e8d2bd", "#8f5f36"), "tuono": ("#f6e7a4", "#a8871a"),
           "status": ("#d9ebc4", "#5d8a33"), "acqua": ("#c9def5", "#3b6ea8"), "fuoco": ("#f6c7b6", "#b4472a"), "ghiaccio": ("#d3f0f2", "#3c99a3"),
           "drago": ("#e0d0ee", "#6d4592"), "finale": ("#f1d9a0", "#8c1f1f")}
    GR = "#8d8d8d"
    X = lambda k: M + prof[k] * DX
    Y = lambda k: M + riga[k] * DY
    larg = M * 2 + max(prof.values()) * DX + W; alt = M * 2 + (n[0] - 1) * DY + H
    TITOLO = "I rami delle armi: ognuno va dal grado I all'VIII" if chiusi else "Albero dei potenziamenti delle armi: da quale versione di un ramo si passa al ramo successivo"
    s = [f'<svg class="albero" viewBox="0 0 {larg} {alt}" width="{larg}" style="display:block;min-width:{560 if chiusi else 640}px;max-width:100%;height:auto;font-family:Roboto,sans-serif" role="img" aria-labelledby="alb-t{c}">'
         f'<title id="alb-t{c}">{TITOLO}</title>'
         '<defs><marker id="freccia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0 0L10 5L0 10z" class="punta" fill="{GR}"/></marker></defs>']
    def arco(da, a, cls, etichetta=None):
        x1, y1, x2, y2 = X(da) + W, Y(da) + H / 2, X(a) - 2, Y(a) + H / 2
        x0 = x1 if X(a) - X(da) <= DX else X(a) - DX + W   # le frecce lunghe corrono dritte fino all'ultima colonna, poi curvano
        mx = (x0 + x2) / 2
        tr = ' stroke-dasharray="5 4" stroke-width="1.2" opacity=".7"' if "altro" in cls else ' stroke-width="1.6"'
        s.append(f'<path class="{cls}" fill="none" stroke="{GR}"{tr} d="M{x1:.0f} {y1:.0f}L{x0:.0f} {y1:.0f}C{mx:.0f} {y1:.0f} {mx:.0f} {y2:.0f} {x2:.0f} {y2:.0f}" marker-end="url(#freccia)"/>')
        if etichetta:
            s.append(f'<text class="etichetta" fill="{GR}" font-size="11" font-weight="600" x="{x2 - 6:.0f}" y="{y2 - 6:.0f}" text-anchor="end">{etichetta}</text>')
    for k, (pa, ver, altre) in T.items():
        for x, v in altre:
            if x in T:
                arco(x, k, "arco altro")
        if pa:
            arco(pa, k, "arco", f"dal {ROMANI.get(ver, ver)}")
    for k in T:
        x, y = X(k), Y(k)
        fi, st = COL.get(slug(k), COL["iniziale"])
        g = (f'<rect class="nodo r-{slug(k)}" fill="{fi}" stroke="{st}" stroke-width="{2.5 if slug(k) == "finale" else 1.5}" x="{x}" y="{y}" width="{W}" height="{H}" rx="7"/>'
             f'<text class="nome" fill="#2a2118" font-size="14" font-weight="700" x="{x + W / 2:.0f}" y="{y + 20}" text-anchor="middle">{k}</text>'
             f'<text class="sotto" fill="#4a3f33" font-size="11.5" x="{x + W / 2:.0f}" y="{y + 37}" text-anchor="middle">{NOME.get(k, "")} I–{ROMANI[max(a["versione"] for a in armi if a["classe"] == c and a["ramo"] == k)]}</text>')
        if link:
            g = f'<a href="?ramo={slug(k)}#armi" data-imposta="ramo" data-v="{slug(k)}"><title>Mostra le armi del ramo {k}</title>{g}</a>'
        s.append(g)
    s.append("</svg>")
    return '<div class="albero-wrap" style="overflow-x:auto;margin:.8em 0 1.2em">' + "".join(s) + "</div>"

def attacco_ramo(rm):
    l = sorted([a for a in armi if a["classe"] == 1 and a["ramo"] == rm], key=lambda a: a["versione"])
    f = lambda v: f"×{v:.2f}".replace(".", ",")
    return f"{f(l[0]['attack'])} → {f(l[-1]['attack'])}" if l else "—"

def frase_rami(c):
    """Descrizione a parole dell'albero, dai dati."""
    T = rami_albero(c); per = collections.defaultdict(list)
    for k, (pa, ver, altre) in T.items():
        if pa and not altre:
            per[(pa, ver)].append(k)
    DAL = lambda x: "dall'" + x if x[0] in "AEIOU" else ("dalla " + x if x in ("Fattoria",) else "dal " + x)
    e_ = lambda l: ", ".join(l[:-1]) + " e " + l[-1] if len(l) > 1 else l[0]
    parti = [f"{DAL(pa)} {ROMANI[v]} a {e_(ks)}" for (pa, v), ks in per.items()]
    fin = [k for k, (pa, ver, altre) in T.items() if altre]
    for k in fin:
        pa, ver, altre = T[k]
        parti.append(f"il {k} si crea {DAL(pa)} {ROMANI[ver]} o da un " + ", ".join(f"{x} {ROMANI[v]}" for x, v in altre[:-1]) + f" o {altre[-1][0]} {ROMANI[altre[-1][1]]}")
    return "; ".join(parti)

s = ["# Armi", "",
     f"Ci sono **{len(classi)} classi d'arma**, ognuna con la sua combo. Ogni classe ha **{len(rami)} rami** di potenziamento e ogni ramo **8 gradi** (da I a VIII). "
     "Apri una classe per vedere come si calcolano i suoi danni e tutte le sue armi.", "",
     "## Le classi", "",
     table(["Classe", "Tipo", "Come funziona"], [(f"[{classi[c]}]({CSLUG[c]}.md)", TIPO_CLASSE[c], DESC_CLASSE[c]) for c in sorted(classi)]),
     "",
     "## I rami", "",
     "Tutte le classi hanno gli stessi rami e ogni ramo è **indipendente** (dalla 0.11.7): il **grado I si crea da zero** con i materiali del ramo, "
     "senza consumare un'arma di un altro ramo, e poi si migliora un grado alla volta fino all'**VIII**. "
     "I gradi **VII e VIII** chiedono i materiali del VI (×1,4 e ×1,96) e, tranne Osso, Ferro e Brutale, un [Ticket sfida VI](../oggetti/ticket-sfida-vi.md), che cade dal **ciclo 8**.", "",
     "Ogni riquadro è un ramo, con il nome che ha nell'arma. Nella pagina di ogni classe cliccando su un ramo si vedono le sue armi.", "",
     albero_svg(1), "",
     "L'attacco e gli effetti di un ramo sono **uguali in tutte le classi**: cambia la combo.", "",
     table(["Ramo", "Nome nell'arma", "Attacco I → VIII", "Caratteristica", "Mostri"],
           [(r["ramo"], r["nome nell'arma"], attacco_ramo(r["ramo"]), r["caratteristica"], r["mostri"]) for r in rami]),
     "",
     "## Le voci di un'arma", "",
     "| Voce | Significato |", "|---|---|",
     "| Attacco | quanto l'arma aumenta il tuo attacco (la prima arma non lo aumenta) |",
     "| Affinità | probabilità di critico in più (può essere negativa) |",
     "| Critico | danno in più dei colpi critici |",
     "| Slot | quante gemme si possono incastonare |",
     "| Status | probabilità di paralizzare o addormentare il mostro a ogni attacco (a ogni colpo con le Doppie lame); solo ramo Status, che avvelena sempre al primo colpo |",
     "| Perforazione | parte della difesa del mostro che l'arma ignora (Tuono 15%, Antico 10%) |",
     "| Deriva da | l'arma da migliorare (il grado prima, nello stesso ramo; il grado I si crea da zero) |", "",
     "!!! tip \"Prova i numeri\"", "    Nella [Forgia di Gemma](/forgia/) scegli arma, armatura e livello e vedi il danno esatto."]
write("armi/index.md", "\n".join(s))

# combo delle armi (dal codice del bot 0.12: alma/combos.py, alma/combat.py e alma/status.py). I moltiplicatori si applicano
# sopra l'attacco del livello × l'attacco dell'arma. La combo è per giocatore e per classe d'arma, e finisce col mostro.
COMBO = {
 1: """Lo Spadone carica i colpi: **carica 1 → 2 → 3**, poi si ricomincia.

| Colpo | Danno |
|---|---|
| Carica 1 | ×1,2 |
| Carica 2 | ×1,8 |
| Carica 3 | ×2,5 |
| Supercarica | ×3,2 (non può essere critico) |

- **Critico sulla carica 1 o 2**: il prossimo colpo è subito una carica 3.
- **Critico sulla carica 3**: il prossimo colpo è una **supercarica**, poi si torna alla carica 1.
- Senza critici il giro è sempre 1 → 2 → 3.
- [Carica su](../abilita/carica-su.md) fa ×1,2 su ogni carica; [Concentrazione](../abilita/concentrazione.md) +5%/+15% di danno.""",
 2: """Giro di **3 colpi** sempre più forti, con gli **oli**.

| Colpo | Danno |
|---|---|
| 1 | ×1,2 |
| 2 | ×1,4 |
| 3 | ×1,4 |

- A ogni colpo 1 del giro la Spada e scudo prende un **olio nuovo** a caso (diverso dal precedente; più probabile quello delle abilità *Attacco paralisi/veleno/fatica/sonno*) tra **fatica, paralisi, sonno, esplosione e veleno**, e **ogni colpo** prova ad applicarlo (vedi [stati](../guida/03-stati-e-danni.md)).
- **Critico**: vale ×1,45 di base invece di ×1,2 e applica anche un **secondo olio** a caso.
- [Baluardo](../abilita/baluardo.md) trasforma parte della tua difesa in danno base.""",
 3: """Giro di **3 colpi**; ogni colpo può **raddoppiare**.

| Colpo | Danno | Secondo colpo |
|---|---|---|
| 1 | ×1,2 | 20% di probabilità |
| 2 | ×1,4 | 30% di probabilità |
| 3 | ×1,4 | 40% di probabilità |

- Il **secondo colpo** fa il 20% del primo; con un critico la sua probabilità raddoppia.
- Ogni colpo (anche il secondo) ha il 25% di aggiungere 1 stack di **sanguinamento** e il 25% di un colpo d'**esplosione**.
- [Concentrazione](../abilita/concentrazione.md) +10%/+20% alla probabilità del secondo colpo.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) non c'è il secondo colpo.""",
 4: """Giro di **3 colpi** che mandano il mostro **KO**.

| Colpo | Danno | KO |
|---|---|---|
| 1 | ×1,2 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 2 | ×1,5 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 3 | ×2,0 | sempre |

- Sul mostro **in KO** ogni colpo fa +10%.
- **Critico**: manda il mostro KO (senza danno in più).
- Il KO vale la **soglia di tolleranza**: dopo il primo, il mostro resiste ai colpi da KO finché non ne riceve 3, poi 6, 12… (vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro del Ko](../abilita/maestro-del-ko.md) +15% di probabilità di KO e +10% di danno, [Concentrazione](../abilita/concentrazione.md) +5%/+15% di danno, [Carica su](../abilita/carica-su.md) ×1,2 su ogni colpo.""",
 5: """**Due note e un recital**, due volte: il recital suona una **melodia** che vale per tutta la squadra fino alla fine del mostro.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,2 | una nota a caso: rossa 🔴, blu 🔵, bianca ⚪ o gialla 🟡 (25% ciascuna) |
| 2 | ×1,4 | un'altra nota a caso |
| 3 – recital | ×2 | melodia delle due note per tutta la squadra |
| 4 | ×1,2 | di nuovo una nota a caso; il 10% delle volte esce la nota viola 🟣 |
| 5 | ×1,4 | come il colpo 4 |
| 6 – secondo recital | ×2 | melodia delle ultime due note; il colpo fa **+10% di danno per ogni nota diversa** suonata nei 4 colpi del ciclo (×1,1 … ×1,4) |

| Note | Melodia per la squadra |
|---|---|
| due rosse | attacco +15% |
| due blu | affinità +15 |
| due bianche | difesa +10% |
| due gialle | 15% di recuperare 1 stamina a ogni attacco |
| rossa e bianca, rossa e gialla | attacco +10% |
| blu e bianca, blu e gialla | affinità +10 |
| gialla e bianca | 10% di recuperare 1 stamina a ogni attacco |
| rossa e blu | attacco +10% e affinità +10 |

- L'ordine delle note non conta.
- Le melodie **non si sommano**: per ogni tipo (attacco, affinità, difesa, stamina) resta la più forte fino alla fine del mostro; tipi diversi convivono.
- **Recupero stamina** (gialla): funziona come [Ripresa](../abilita/ripresa.md), mai oltre la stamina massima né oltre 6; vale in caccia e nella Guild War.
- Sotto la vita del mostro la riga **Buff** mostra le melodie attive, per esempio `Buff: Atk +20% · Aff +20% · Sta +10%` (Sta = probabilità di recuperare 1 stamina a ogni attacco).
- **Nota viola** 🟣: esce solo dopo il primo recital (colpi 4 e 5 e cicli successivi), con il 10% di probabilità. Quando esce dà **+10 a tutte le melodie attive** della squadra (anche il recupero stamina: dal 10% al 20%). Nella melodia non conta: viola e rossa valgono come una rossa sola.
- **Critico**: manda il mostro KO (con la soglia di tolleranza, vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro d'orchestra](../abilita/maestro-d-orchestra.md) +10 a ogni melodia; con [Maestro del Ko](../abilita/maestro-del-ko.md) anche il recital manda il mostro KO e il Corno fa +10% di danno.
- [Incoraggiare](../abilita/incoraggiare.md) ×1,25 / ×1,5 sul colpo del recital, +0,2 sul secondo recital.
- Gli **spartiti** ([d'attacco](../abilita/spartito-d-attacco.md) per la rossa, [della stamina](../abilita/spartito-della-stamina.md) per la gialla, [d'affinità](../abilita/spartito-d-affinita.md) per la blu) fanno pesare la loro nota **3 contro 1**: con uno spartito la sua nota esce il 50% delle volte invece del 25%, con due le due note il 37,5% e le altre il 12,5%.""",
 6: """Giro di **3 colpi** che passano la difesa del mostro.

| Colpo | Danno |
|---|---|
| 1 | ×1,2 |
| 2 | ×1,4 |
| 3 – carica potenziata | ×1,7 |

- **Il tuo primo colpo** sul mostro ignora l'**80%** della sua difesa; tutti i colpi dopo ne ignorano il **40%**.
- **Sorpresa**: il primo colpo in assoluto che il mostro riceve fa +30% di danno.
- **Critico**: ignora un altro **20%** della difesa che resta e **avvelena**.
- La difesa del mostro non scende mai sotto zero; [Attacco perforante](../abilita/attacco-perforante.md) fa più danno a tutti i colpi della Lancia.
- Finché usi la Lancia, i contrattacchi del mostro fanno il 7% di danni in meno. [Baluardo](../abilita/baluardo.md) trasforma parte della tua difesa in danno base.""",
 7: """Giro di **3 colpi** sempre più forti: il primo giro **+10%**, dal secondo in poi **+20%** per sempre.

| Colpo | Primo giro | Dal secondo giro |
|---|---|---|
| 1 | ×1,32 | ×1,44 |
| 2 | ×1,54 | ×1,68 |
| 3 | ×1,98 | ×2,16 |

- **Critico**: sanguinamento (+1 stack).
- Contro un mostro KO: un altro +10%.""",
 8: """Giro di **6 colpi**: i primi 3 raccolgono gli **estratti**, gli ultimi 3 li sfruttano.

| Colpo | Danno |
|---|---|
| 1, 4 | ×1,2 |
| 2, 5 | ×1,4 |
| 3, 6 | ×1,7 |

- Colpi 1-3: ogni colpo prende un estratto che **non hai ancora** (al colpo 1 si ricomincia da zero), quindi dopo 3 colpi li hai tutti e tre.
- Colpi 4-6: gli estratti valgono:

| Estratto | Effetto |
|---|---|
| rosso | attacco +5% |
| giallo | difesa +5% contro i contrattacchi |
| bianco | affinità +5 |

- **Tutti e tre insieme**: +10% ciascuno e, a ogni colpo 4-6, 33% di probabilità di un **estratto verde** che cura il **5%** della vita massima.
- **Ogni colpo** avvelena il mostro (uno stack di veleno).""",
 9: """Giro di **3 colpi**: due caricano le fiale, il terzo è la **scarica elementale**.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,2 | fiala caricata: difesa +10% |
| 2 | ×1,4 | fiala caricata: difesa +10% |
| 3 – scarica | ×2,8 | |

- **Critico sulla scarica**: l'arma si **trasforma in ascia** per 3 colpi: ×1,3, ×1,5 e il **colpo finale dell'ascia** ×3. Poi si riparte dal colpo 1.
- [Carica su](../abilita/carica-su.md) ×1,2 sui colpi dell'ascia; [Cartucciera](../abilita/cartucciera.md) +0,25/+0,5 alla scarica e al colpo finale; [Mutazione](../abilita/mutazione.md) +0,1/+0,2 ai colpi dell'ascia.
- [Baluardo](../abilita/baluardo.md) trasforma parte della tua difesa in danno base.""",
 10: """Giro di **6 colpi**: 3 in forma di **ascia**, poi si trasforma in **spada**.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,2 | **fiala** a caso: esplosione, paralisi, fatica o veleno, applicata al mostro |
| 2 | ×1,5 | carica la spada |
| 3 – trasformazione | ×1,8 +20% | l'ascia diventa spada |
| 4, 5 | ×1,4 | spada |
| 6 | ×2,0 | spada, poi si ricomincia |

- **Critico**: applica **2 fiale**.
- [Carica su](../abilita/carica-su.md) ×1,2 sulla trasformazione; [Mutazione](../abilita/mutazione.md) +0,1/+0,2 ai colpi della spada e +0,1/+0,15 alla trasformazione.""",
 11: """Giro di **3 colpi** che possono **sparare**.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,2 | |
| 2 | ×1,4 | |
| 3 | ×1,8 | piazza l'**esplosivo** sul mostro |

- A ogni colpo, 50% di probabilità di uno **sparo**: +30% del colpo e ignora la difesa.
- **Raffica**: se nei primi due colpi del giro sono partiti meno di 2 spari, il 3° colpo ne spara **3**.
- **Critico**: spara sempre almeno una volta.
- [Artiglieria](../abilita/artiglieria.md) potenzia gli spari, [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità di sparare, [Baluardo](../abilita/baluardo.md) trasforma parte della tua difesa in danno base.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) non spara.""",
 12: """Ogni colpo vale **×1,2**, più **+0,05 per ogni stato** attivo sul mostro.

- A ogni colpo, 50% di probabilità di un **proiettile speciale** a caso tra paralisi, sonno, fatica, sanguinamento, veleno ed esplosione.
- **Critico**: applica **2 stati** a caso.
- [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità del proiettile.""",
 13: """Ogni colpo vale **×1,2**; giro di **3 colpi**.

- **Colpo potenziato**: da ×1,1 a ×1,5 in più (a caso) e **3 stack di sanguinamento**. Ogni colpo del giro tira, e la probabilità sale lungo il giro (anche dopo un colpo potenziato riuscito):

| [Balistica](../abilita/balistica.md) | 1° colpo | 2° colpo | 3° colpo | Colpi potenziati per giro, in media |
|---|---|---|---|---|
| no | 10% | 20% | 30% | 0,6 |
| livello 1 | 20% | 30% | 40% | 0,9 |
| livello 2 | 30% | 40% | 50% | 1,2 |

- **Critico**: della difesa del mostro conta solo il **50%**.
- [Artiglieria](../abilita/artiglieria.md) e [Cartucciera](../abilita/cartucciera.md) aumentano il danno; [Carica su](../abilita/carica-su.md) non vale sulla Balestra pesante. [Sovraccarico](../abilita/sovraccarico.md) dà Balistica 1 (livello 1) o 2 (livelli 2-3).
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) il colpo potenziato può uscire anche senza Balistica.""",
 14: """Giro di **3 colpi** sempre più forti, e schiva i contrattacchi.

| Colpo | Danno |
|---|---|
| 1 | ×1,2 |
| 2 | ×1,5 |
| 3 – tiro potente | ×1,9 |

- Finché usi l'Arco, 25% di probabilità di **schivare** il contrattacco (si somma a [Evasione](../abilita/evasione.md)). Dopo una schivata il colpo successivo fa **+0,4**.
- **Critico**: +15% di probabilità di schivare il contrattacco successivo.
- [Balistica](../abilita/balistica.md) ×1,1 / ×1,15; [Cartucciera](../abilita/cartucciera.md) +10%/+20% di danno.""",
 15: """Giro di **3 colpi** con il **ryuki**.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,2 | applica il **ryuki** sul mostro: difesa −5% già da questo colpo, fino alla fine del mostro |
| 2 | ×1,5 | |
| 3 | ×1,5 | **esplosione del ryuki**: +25% (il ryuki resta) |

- **Ogni colpo** ha il 20% di mandare il mostro **KO** (con la soglia di tolleranza, vedi [stati](../guida/03-stati-e-danni.md)).
- **Critico**: sanguinamento (+1 stack) e un colpo d'**esplosione**.""",
}

_LV100 = next(r for r in sheet("bilancio_player") if r["livello"] == 100)
for c in sorted(classi):
    _mie = [a for a in armi if a["classe"] == c]
    _nome = classi[c].split(" (")[0]
    _es = next((a for a in _mie if a["ramo"] == "Iniziale" and a["versione"] == 6), None)
    _c1 = CLASSE[c][0]
    p = [f"# {classi[c]}", "",
         *([f'!!! note ""\n    Nel bot questa classe si chiama **{_nome}**: è la stessa cosa delle **{ALIAS_CLASSE[_nome]}**.', ""] if _nome in ALIAS_CLASSE else []),
         f"Arma {TIPO_CLASSE[c]}. {DESC_CLASSE[c]}", "",
         "## Come si calcola il danno", "",
         "1. **Attacco del cacciatore**: l'attacco del tuo livello (vedi [Giocatori](../profilo/index.md#statistiche-per-livello)), aumentato dalle abilità d'attacco.",
         "2. **× attacco dell'arma**: la colonna *Attacco* delle [armi](#armi) qui sotto (+35% = ×1,35).",
         "3. **× la combo**: il moltiplicatore del colpo della combo (vedi [Combo](#combo)).",
         "4. **Critico**: la probabilità è l'affinità dell'arma più quella delle abilità; se esce, il danno si moltiplica per "
         + ("**×1,45** (la Spada e scudo ha il critico più forte)" if c == 2 else "**×1,2**") + " più il *Critico* dell'arma e le abilità. Con affinità negativa niente critici, ma colpi deboli (×0,8).",
         "5. **− difesa del mostro** (le armi Tuono e Antico ne ignorano una parte: la *Perforazione*), poi i bonus finali (stati, veleno, essenze di squadra…).", ""]
    if _es:
        _v = _LV100["attacco"] * _es["attack"] * _c1
        p += [f"**Esempio:** al livello 100 (attacco {num(_LV100['attacco'])}) con **{_es['nome']}** (attacco ×{str(round(_es['attack'], 3)).replace('.', ',')}), "
              f"il primo colpo della combo (×{str(_c1).replace('.', ',')}) vale {num(_LV100['attacco'])} × {str(round(_es['attack'], 3)).replace('.', ',')} × {str(_c1).replace('.', ',')} ≈ **{num(_v)}**, prima di critico e difesa del mostro.", ""]
    p += ["Tutti i passaggi, con le abilità, sono in [Stati e danni](../guida/03-stati-e-danni.md#come-si-calcola-un-colpo). "
          "Per i numeri esatti con il tuo equipaggiamento usa la [Forgia di Gemma](/forgia/).", "",
          "## Combo", "", COMBO[c].strip(), "", "## Armi", "",
          f"Si parte da un grado I qualsiasi, per esempio **{classi[c].split(' (')[0]} {next(r['nome nell\'arma'] for r in rami)} I**. Ogni ramo parte dal suo grado I, che si crea da zero, e arriva all'VIII. Clicca su un ramo per vedere le sue armi qui sotto.", "",
          albero_svg(c, link=True), "",
          selettore("ramo", "Ramo", [(slug(r["ramo"]), r["ramo"]) for r in rami if any(a["ramo"] == r["ramo"] for a in _mie)])]
    for r in rami:
        lista = sorted([a for a in _mie if a["ramo"] == r["ramo"]], key=lambda a: a["versione"])
        if not lista:
            continue
        righe = []
        for a in lista:
            mats = [f"{a[f'mat{k}']} ×{num(a[f'qta{k}'])}" for k in (1, 2, 3) if a.get(f"mat{k}")]
            da = ARMI_ID.get(a["upgrades_from"])
            altre = [ARMI_ID[x]["nome"] for x in EXTRA_DA.get(a["id"], []) if x in ARMI_ID]
            righe.append((a["nome"], piu_pct(a["attack"]), f"{a['affinity']:+d}%" if a["affinity"] else "—",
                          piu_pct(a["crit"]), a["slot"] or "—", f"{num(a['status_%'])}%" if a["status_%"] else "—", f"{a['pierce']}%" if a.get("pierce") else "—",
                          "<br>".join(mats), num(a["prezzo"]), "<br>o ".join(([da["nome"]] if da else []) + altre) or "—"))
        testo = (f"*{r['caratteristica'][0].upper()}{r['caratteristica'][1:]}.*" + (f" Si sblocca dal ramo {ramo_base(r['parte da'])}." if r["parte da"] else "")
                 + "\n\n" + table(["Arma", "Attacco", "Affinità", "Critico", "Slot", "Status", "Perf.", "Materiali", "Zenny", "Deriva da"], righe))
        p.append(blocco("ramo", slug(r["ramo"]), f"Ramo {r['ramo']}", testo))
    _mg = sorted([g for g in MG if MG_CLASSE[g["id"]] == c], key=lambda g: (g["fascia"] == "dio", g["id"]))
    if _mg:
        p += ["", "## Gemme Maestro e Dio", "",
              f"Dal livello 400. Valgono **solo con un'arma {classi[c]}**; le Maestro si creano con 10 gemme per ciascuna delle loro abilità, la Dio con le 5 Maestro. Non si vendono.", "",
              table(["Gemma", "Abilità", "Gemme richieste", "Zenny"],
                    [(glink(g["id"]), mg_abilita(g), "<br>".join(mg_ricetta(g)), num(g["prezzo"])) for g in _mg])]
    write(f"armi/{CSLUG[c]}.md", "\n".join(p))

# ---------------------------------------------------------------- armature + abilità
TIPI = {1: "Elmo", 2: "Torso", 3: "Guanti", 4: "Cinta", 5: "Stivali"}
RANGHI = ["D", "C", "B", "A", "S"]
TIPOSET = {"grande": "mostro grande", "piccolo": "mostro piccolo", "entry level": "iniziale", "fattoria": "fattoria"}
ABNOME = {a["nome"]: a["id"] for a in abil}
PEZZI_SET = collections.defaultdict(list)
for x in pezzi:
    PEZZI_SET[x["id_set"]].append(x)
TIER_P = collections.defaultdict(list)
for t in tiers:
    TIER_P[t["id_pezzo"]].append(t)
SET_ID = {x["id_set"]: x for x in set_arm}

PULIZIA = {" (percentuale, non più fisso)": "", "; abilità normale: 1 punto = attiva": "",
           " (malus per armature molto forti)": ""}


def ab_link(i, rel="../abilita/"):
    return f"[{AB[i]['nome']}]({rel}{ABSLUG[i]}.md)"


def valore(a, v):
    testo = a["effetto (X = valore del livello)"]
    perc = "X%" in testo and all(x < 1 for x in vals(a))
    if a["nome"] == "Scherma":
        perc = True
    if perc:
        v = v * 100
    t = f"{v:.3f}".rstrip("0").rstrip(".").replace(".", ",")
    return t


def vals(a):
    return [a[f"lv{i}"] for i in range(1, 6) if a[f"lv{i}"] is not None]


def effetto(a):
    t = a["effetto (X = valore del livello)"]
    for k, v in PULIZIA.items():
        t = t.replace(k, v)
    if a["nome"] == "Scherma":
        t = t.replace("+X", "+X%")
    return t


def lv_testo(a, lv):
    t = effetto(a)
    v = vals(a)
    if not v or lv > len(v):
        return t
    return t.replace("X", valore(a, v[lv - 1]))


# fonti: armatura (set -> pezzi e punti), essenza, gemme, combinate, potenziamento
FONTE_ARM = collections.defaultdict(lambda: collections.defaultdict(list))  # ab -> set -> [(tipo, pt per tier)]
NEG_ARM = collections.defaultdict(lambda: collections.defaultdict(list))
ESS_SET = collections.defaultdict(list)
for x in set_arm:
    for pz in PEZZI_SET[x["id_set"]]:
        tl = sorted(TIER_P[pz["id_pezzo"]], key=lambda t: t["tier"])
        punti = collections.defaultdict(dict)
        neg = collections.defaultdict(dict)
        for t in tl:
            for k in (1, 2, 3):
                if t.get(f"id_ab{k}"):
                    punti[t[f"id_ab{k}"]][t["tier"]] = t[f"pt{k}"]
            if t["id_neg"]:
                neg[t["id_neg"]][t["tier"]] = t["pt_neg"]
        for ab, d in punti.items():
            FONTE_ARM[ab][x["id_set"]].append((pz["tipo"], d))
        for ab, d in neg.items():
            NEG_ARM[ab][x["id_set"]].append((pz["tipo"], d))
    if x["abilità_set (essenza/anima/fattoria)"]:
        nome = x["abilità_set (essenza/anima/fattoria)"]
        if nome in ABNOME:
            ESS_SET[ABNOME[nome]].append(x["id_set"])
GEMME_AB = collections.defaultdict(list)
GEMME_MG = collections.defaultdict(list)    # abilità -> gemme Maestro/Dio che la danno
for g in gemme:
    if g["fascia"] in MG_FASCE:
        for a, _ in MG_AB[g["id"]]:
            if g not in GEMME_MG[a]:
                GEMME_MG[a].append(g)
    else:
        GEMME_AB[g["id_abilita"]].append(g)
DA_COMB = collections.defaultdict(lambda: collections.defaultdict(dict))  # ab -> combinata -> lv -> +n
COMB_DA = collections.defaultdict(lambda: collections.defaultdict(dict))  # combinata -> lv -> ab -> +n
for c in comb:
    DA_COMB[c["id_abilita"]][c["id_combinata"]][c["livello"]] = c["livelli_aggiunti"]
    COMB_DA[c["id_combinata"]][c["livello"]][c["id_abilita"]] = c["livelli_aggiunti"]


def range_pt(d):
    v = [d[k] for k in sorted(d)]
    return str(v[0]) if min(v) == max(v) else f"{min(v)} → {max(v)}"


def abilita_set(xid):
    """abilità di un set: id -> punti massimi sommando i 5 pezzi al tier 5"""
    tot = collections.Counter()
    for pz in PEZZI_SET[xid]:
        tl = sorted(TIER_P[pz["id_pezzo"]], key=lambda t: t["tier"])
        if not tl:
            continue
        t = tl[-1]
        for k in (1, 2, 3):
            if t.get(f"id_ab{k}"):
                tot[t[f"id_ab{k}"]] += t[f"pt{k}"]
    return tot


# --- armature/index.md
s = ["# Armature", "",
     f"Ci sono **{len(set_arm)} armature**. Ognuna ha fino a **5 pezzi** (Elmo, Torso, Guanti, Cinta, Stivali) e ogni pezzo si potenzia in **5 tier** (da T1 a T5): "
     "a ogni tier sale la difesa, crescono i punti abilità e spesso si aprono slot per le gemme. Apri un'armatura per vederla tier per tier.", "",
     "- I punti abilità di pezzi, gemme e talismano si **sommano**, fino al livello massimo di ogni abilità. Si possono **mischiare** pezzi di armature diverse.",
     "- Alcuni pezzi molto forti hanno un'abilità **negativa** (Pacifico o Maledizione).",
     "- Le [abilità combinate](../abilita/index.md) (come Furia o Lampo) al T1 non ci sono; al T2 solo nei set 81-100 (max 1 punto per set); dal T3 in quasi tutti i set. "
     "[Attacco forte](../abilita/attacco-forte.md) c'è solo dal T3.",
     "- Alcuni set hanno un'**[essenza](../abilita/index.md#essenze)**: si attiva con 2 pezzi dello stesso set (livello 1) o 3 e più (livello 2); "
     "Anima Rossa e Anima Blu hanno un livello solo; se le hai tutte e due vale solo quella del pezzo più in alto (Elmo, Torso, Guanti, Cinta, Stivali, talismano, arma).",
     "- Il **rango** (da D a S) indica quanto è avanzato il mostro da cui viene l'armatura.", "",
     "## Elenco delle armature", "",
     table(["Armatura", "Rango", "Mostro", "Pezzi", "Essenza", "Abilità (punti al T5, tutti i pezzi)"],
           [(f"[{x['nome']}]({SSLUG[x['id_set']]}.md)", x["rango"],
             f"[{x['mostro']}](../mostri/{MSLUG[NOME2G[x['mostro']]]}.md)" if x["mostro"] in NOME2G else (x["mostro"] or "—"),
             len(PEZZI_SET[x["id_set"]]),
             ab_link(ABNOME[x["abilità_set (essenza/anima/fattoria)"]]) if x["abilità_set (essenza/anima/fattoria)"] in ABNOME else "—",
             ", ".join(f"{ab_link(i)} {v}" for i, v in sorted(abilita_set(x["id_set"]).items(), key=lambda kv: -kv[1])))
            for x in sorted(set_arm, key=lambda x: (RANGHI.index(x["rango"]), x["grado_mostro"], x["id_set"]))]), "",
     "!!! tip \"Prova i set\"", "    Nella [Forgia di Gemma](/forgia/) puoi mettere insieme pezzi, gemme e talismano e vedere subito le abilità attive."]
write("armature/index.md", "\n".join(s))

# --- una pagina per set, con un menu per il tier
for x in set_arm:
    xid = x["id_set"]
    m = x["mostro"]
    ess = x["abilità_set (essenza/anima/fattoria)"]
    _pz = sorted(PEZZI_SET[xid], key=lambda z: z["idTipo"])
    p = [f"# {x['nome']}", "",
         f"Armatura di **rango {x['rango']}**" + (f", con i materiali del [{m}](../mostri/{MSLUG[NOME2G[m]]}.md) (grado {NOME2G[m]})" if m in NOME2G else "")
         + f", {len(_pz)} pezz{'o' if len(_pz) == 1 else 'i'}." + (f" Essenza: {ab_link(ABNOME[ess])}." if ess in ABNOME else "")]
    if ess in ABNOME:
        a = AB[ABNOME[ess]]
        v = vals(a)
        p += ["", f"!!! abstract \"{ess}\""]
        if v and a["max"] > 1 and "potenzia " not in effetto(a):
            for i, n in zip(range(1, a["max"] + 1), ["2 pezzi", "3 o più pezzi"]):
                p.append(f"    - **Livello {i}** ({n}): {lv_testo(a, i)}")
        else:
            p.append(f"    {lv_testo(a, 1)[0].upper()}{lv_testo(a, 1)[1:]}." + (" Basta 1 pezzo." if a["pezzi_min"] == 1 else (" Si attiva con 2 pezzi." if a["max"] == 1 else " Livello 1 con 2 pezzi, 2 con 3 o più.")))
    p += ["", "## Pezzi", "", selettore("tier", "Tier", [(t, f"T{t}") for t in range(1, 6)])]
    for tr in range(1, 6):
        righe, dif, slot = [], 0, 0
        for pz in _pz:
            t = next((t for t in TIER_P[pz["id_pezzo"]] if t["tier"] == tr), None)
            if not t:
                continue
            ab = [f"{ab_link(t[f'id_ab{k}'])} {t[f'pt{k}']}" for k in (1, 2, 3) if t.get(f"id_ab{k}")]
            if t["id_neg"]:
                ab.append(f"{ab_link(t['id_neg'])} {t['pt_neg']} *(negativa)*")
            mats = [f"{olink(t[f'mat_id{k}'], '../oggetti/', t[f'mat{k}']) if t.get(f'mat_id{k}') else t[f'mat{k}']} ×{num(t[f'qta{k}'])}" for k in range(1, 6) if t.get(f"mat{k}")]
            dif += t["difesa"] or 0
            slot += t["n_slot"] or 0
            righe.append((pz["nome"], num(t["difesa"]), t["n_slot"] or "—", "<br>".join(ab) or "—", "<br>".join(mats), num(t["zenny"])))
        if righe:
            righe.append(("**Totale**", f"**{num(dif)}**", f"**{slot}**", "", "", ""))
        p.append(blocco("tier", tr, f"Tier T{tr}", table(["Pezzo", "Difesa", "Slot", "Abilità", "Materiali", "Zenny"], righe)))
    p += ["Al tier 1 il pezzo si costruisce; dal T2 si potenzia il pezzo del tier prima, con i materiali e gli zenny della tabella.", "",
          "[Elenco delle armature](index.md) · [Prova questo set nella Forgia di Gemma](/forgia/)"]
    write(f"armature/{SSLUG[xid]}.md", "\n".join(p))

# --- abilita/index.md
CAT_ORD = ["Offensiva", "Critico", "Condizionale", "Statistica", "Status", "Arma", "Combinata", "Set", "Raccolta", "Negativa"]
CAT_DESC = {"Offensiva": "aumentano direttamente l'attacco o il danno",
            "Critico": "probabilità e forza dei colpi critici",
            "Condizionale": "si attivano solo in certe situazioni",
            "Statistica": "vita, difesa, stamina e sopravvivenza",
            "Status": "veleno, paralisi, sonno e danni nel tempo",
            "Arma": "funzionano solo con alcune classi d'arma",
            "Combinata": "danno livelli di più abilità insieme",
            "Set": "essenze e abilità che si attivano con più pezzi dello stesso set",
            "Raccolta": "materiali ottenuti",
            "Negativa": "abilità che peggiorano il cacciatore: si trovano su pezzi molto forti"}


def cosa_fa(a):
    """effetto in breve, con i valori di tutti i livelli (5/10/15)"""
    i = a["id"]
    if a["categoria"] == "Combinata" and COMB_DA.get(i):
        return "dà livelli di " + ", ".join(dict.fromkeys(AB[k]["nome"] for d in COMB_DA[i].values() for k in d))
    t = effetto(a)
    v = vals(a)[:a["max con essenza"] or a["max"]]
    if v and "X" in t and "potenzia " not in t:
        t = t.replace("X", "/".join(dict.fromkeys(valore(a, x) for x in v)))
    return t


def gemma_base(i):
    """nome della gemma senza grado, con link alla prima"""
    gs = sorted(GEMME_AB.get(i, []), key=lambda g: g["punti"])
    if not gs:
        return "—"
    return glink(gs[0]["id"], "../oggetti/", re.sub(r"\s+[IVX]+$", "", gs[0]["nome"]))


def limiti(a):
    out = [f"max {a['max']}" + (f" ({a['max con essenza']} con {ab_link(ABNOME[a['potenziata da']], '')})" if a["potenziata da"] in ABNOME else "")]
    if a["armi"] and a["armi"] != "tutte":
        out.append("solo " + a["armi"].replace("Duals", "Doppie lame"))
    if a["malus"]:
        out.append(a["malus"])
    return "; ".join(out)


ESSENZE = sorted([a for a in abil if a["categoria"] == "Set"], key=lambda a: a["nome"])
s = ["# Abilità", "",
     f"Ci sono **{len(abil)} abilità**. Si ottengono con i pezzi di armatura, le gemme e i talismani: i punti si sommano fino al livello massimo. "
     "I valori separati da / sono quelli dei livelli 1, 2, 3…; apri un'abilità per i dettagli e per sapere dove trovarla.", "",
     "| Termine | Significato |", "|---|---|",
     "| Lucky / Unlucky | si tira la probabilità due volte e si tiene il risultato migliore / peggiore |",
     "| Combinata | dà livelli di altre abilità, che si sommano a quelli che hai già, fino al massimo di ciascuna |",
     "| Potenziata | alcune essenze danno livelli in più a un'abilità, anche oltre il suo massimo (fino a max + 2) |", "",
     "## Elenco delle abilità", "",
     table(["Abilità", "Categoria", "Cosa fa", "Limiti", "Gemma"],
           [(f"[{a['nome']}]({ABSLUG[a['id']]}.md)", a["categoria"], cosa_fa(a), limiti(a), gemma_base(a["id"]))
            for a in sorted([a for a in abil if a["categoria"] != "Set"], key=lambda a: slug(a["nome"]))]), "",
     "## Essenze", "",
     "Le essenze sono abilità di set: si attivano indossando pezzi dello **stesso set** — livello 1 con 2 pezzi, 2 con 3 o più "
     "(Anima Rossa e Anima Blu hanno un livello solo; se le hai tutte e due vale solo quella del pezzo più in alto: Elmo, Torso, Guanti, Cinta, Stivali, talismano, arma). Le **gemme essenza I** (dal livello 300) danno **+1 livello** se l'essenza è già attiva con i pezzi indossati; le **gemme essenza II** (dal livello 350) danno +1 livello anche **senza pezzi**; le **gemme essenza III** (dal livello 450) danno il **livello massimo** dell'essenza anche senza pezzi.", "",
     table(["Essenza", "Cosa fa", "Set", "Gemma"],
           [(f"[{a['nome']}]({ABSLUG[a['id']]}.md)", cosa_fa(a),
             ", ".join(f"[{SET_ID[x]['nome']}](../armature/{SSLUG[x]}.md)" for x in ESS_SET.get(a["id"], [])) or "—",
             gemma_base(a["id"])) for a in ESSENZE])]
write("abilita/index.md", "\n".join(s))

# --- una pagina per abilità
for a in abil:
    i = a["id"]
    _fonti = [t for t, ok in (("armature", FONTE_ARM.get(i) or ESS_SET.get(i)), ("gemme", GEMME_AB.get(i)), ("abilità combinate", DA_COMB.get(i))) if ok]
    p = [f"# {a['nome']}", "",
         infobox(a["nome"], [("Categoria", a["categoria"]),
                             ("Livello massimo", f"{a['max']}" + (f" (fino a {a['max con essenza']} con {ab_link(ABNOME[a['potenziata da']], '')})" if a["potenziata da"] in ABNOME else "")),
                             ("Armi", a["armi"]), ("Si trova su", ", ".join(_fonti))]),
         f"**{a['nome']}** è un'abilità della categoria *{a['categoria']}*" + (f" ({CAT_DESC[a['categoria']]})" if a["categoria"] in CAT_DESC else "") + ".", ""]
    v = vals(a)
    if a["categoria"] == "Combinata" and COMB_DA.get(i):
        righe = [(lv, ", ".join(f"{ab_link(k, '')} +{n}" for k, n in d.items())) for lv, d in sorted(COMB_DA[i].items())]
        p += ["## Effetto", "", table(["Livello", "Abilità ottenute"], righe)]
    elif v and a["max"] >= 1 and not ("potenzia " in effetto(a)):
        top = a["max con essenza"] or a["max"]
        righe = []
        for lv in range(1, min(top, len(v)) + 1):
            righe.append((f"{lv}" + (" *(con essenza)*" if lv > a["max"] else ""), lv_testo(a, lv)))
        p += ["## Effetto", "", table(["Livello", "Effetto"], righe)]
    else:
        p += ["## Effetto", "", effetto(a)[0].upper() + effetto(a)[1:] + "."]
    if a["malus"]:
        p += ["", f"!!! warning \"Attenzione\"", f"    {a['malus'][0].upper()}{a['malus'][1:]}."]
    if a["id"] == 17:
        p += ["", "## Quali status contano", "",
              "Dalla 0.12.6 conta solo uno status che **anche la tua arma equipaggiata** può applicare (non importa chi l'ha messo):", "",
              table(["Arma", "Status che contano"],
                    [("Spada e scudo", "fatica, paralisi, sonno, esplosione, veleno"), ("Doppie lame", "sanguinamento, esplosione"),
                     ("Martello, Corno da caccia", "KO"), ("Lancia, Falcione insetto", "veleno"), ("Spada lunga", "sanguinamento"),
                     ("Spadascia", "esplosione, paralisi, fatica, veleno"), ("Lancia-fucile", "esplosione"),
                     ("Balestra leggera", "paralisi, sonno, fatica, sanguinamento, veleno, esplosione"), ("Tonfa", "ryuki, sanguinamento"),
                     ("Spadone, Lama caricata, Arco, Balestra pesante", "nessuno")]), "",
              "Le **armi Status** aggiungono veleno, paralisi, sonno e fatica a quelli della loro classe."]
    if a["id"] == 81:
        p += ["", "## Esempi e consigli", "",
              "Il colpo vale **valore dell'abilità × stamina consumata**: 0,3 / 0,4 / 0,6 per ogni punto di stamina. "
              "Non c'è un minimo: con poca stamina il colpo fa **meno** di un colpo normale "
              "(sotto 3,3 stamina al livello 1, 2,5 al livello 2, 1,7 al livello 3).", "",
              table(["Stamina consumata", "Livello 1 (×0,3)", "Livello 2 (×0,4)", "Livello 3 (×0,6)"],
                    [(st, *("×" + f"{st * v:.2f}".rstrip("0").rstrip(".").replace(".", ",") for v in (0.3, 0.4, 0.6))) for st in (2, 3, 4, 6, 8, 10, 12)]), "",
              "Con Tutto per tutto ogni attacco usa **tutta la stamina**, che torna piena al mostro successivo: si fa quindi **un solo colpo per mostro**, "
              "ed è sempre il **primo colpo della combo** dell'arma. Conviene avere tanta stamina ([Stamina su](stamina-su.md), l'[Essenza del Lagiacrus](essenza-del-lagiacrus.md)) "
              "e un'arma con un primo colpo forte (vedi le [combo delle armi](../armi/index.md)):", "",
              "- **Spada lunga** ×1,32 (primo giro +10%);",
              "- **Lancia** ×1,2, ma ignora l'80% della difesa del mostro (e +30% se è il primo colpo in assoluto sul mostro);",
              "- **Balestra leggera** ×1,2 +0,05 per ogni stato sul mostro;",
              "- tutte le altre ×1,2 ([Maestria](maestria.md) aggiunge +0,05 / +0,1 / +0,2).", "",
              "Con l'[Essenza del Teostra](essenza-del-teostra.md) sullo stesso colpo i due bonus **si sommano**: ×(1 + (Teostra − 1) + (Tutto per tutto − 1)), per esempio Teostra ×1,8 e Tutto per tutto ×3,6 fanno ×4,4. Veleno e sanguinamento prendono solo il Teostra e non c'è Colpo doppio. "
              "Con [Ripresa](ripresa.md) puoi recuperare 1 stamina e fare un secondo colpo, ma con 1 stamina vale solo ×0,3–0,6."]
    p += ["", "## Dove si trova", ""]
    trovato = False
    if ESS_SET.get(i):
        trovato = True
        p += ["**Essenza dei set:** " + ", ".join(f"[{SET_ID[x]['nome']}](../armature/{SSLUG[x]}.md)" for x in ESS_SET[i])
              + (" (basta 1 pezzo)" if AB[i]["pezzi_min"] == 1 else (" (2 pezzi)" if AB[i]["max"] == 1 else " (2 pezzi = liv 1, 3 o più pezzi = liv 2)")), ""]
    for titolo, fonte in (("Pezzi di armatura", FONTE_ARM), ("Pezzi di armatura (come abilità negativa)", NEG_ARM)):
        if fonte.get(i):
            trovato = True
            righe = []
            for xid, lst in sorted(fonte[i].items(), key=lambda kv: (RANGHI.index(SET_ID[kv[0]]["rango"]), SET_ID[kv[0]]["grado_mostro"])):
                x = SET_ID[xid]
                righe.append((f"[{x['nome']}](../armature/{SSLUG[xid]}.md)", x["rango"],
                              ", ".join(f"{tp} ({range_pt(d)})" for tp, d in lst)))
            p += [f"### {titolo}", "", table(["Armatura", "Rango", "Pezzi (punti dal T1 al T5)"], righe), ""]
    if GEMME_AB.get(i):
        trovato = True
        righe = []
        for g in sorted(GEMME_AB[i], key=lambda g: (g["livello richiesto"] or 0, g["punti"])):
            mats = [f"{g[f'mat{k}']} ×{num(g[f'qta{k}'])}" for k in (1, 2, 3) if g.get(f"mat{k}")]
            righe.append((g["nome"], g["punti"], g["livello richiesto"], "<br>".join(mats), num(g["prezzo"])))
        p += ["### Gemme", "", table(["Gemma", "Punti", "Livello richiesto", "Materiali", "Zenny"], righe), ""]
        if any(g["fascia"] == "essenza" for g in GEMME_AB[i]):
            p += ["La gemma essenza I dà +1 livello se l'essenza è già attiva con i pezzi indossati; la II dà +1 livello anche senza pezzi; "
                  "la III dà il livello massimo anche senza pezzi. Si arriva sempre al massimo dell'essenza, non oltre.", ""]
    if GEMME_MG.get(i):
        trovato = True
        righe = [(glink(g["id"], "../oggetti/"), f"[{classi[MG_CLASSE[g['id']]]}](../armi/{CSLUG[MG_CLASSE[g['id']]]}.md)",
                  sum(q for a, q in MG_AB[g["id"]] if a == i)) for g in sorted(GEMME_MG[i], key=lambda g: g["id"])]
        p += ["### Gemme Maestro e Dio", "", "Valgono solo con un'arma della loro classe.", "",
              table(["Gemma", "Classe d'arma", "Punti"], righe), ""]
    if DA_COMB.get(i):
        trovato = True
        righe = [(ab_link(c, ""), ", ".join(f"liv {lv}: +{n}" for lv, n in sorted(d.items()))) for c, d in DA_COMB[i].items()]
        p += ["### Abilità combinate", "", table(["Combinata", "Livelli dati"], righe), ""]
    if not trovato:
        p.append("Al momento non si trova su armature o gemme.")
    p += ["", "## Vedi anche", "", "- [Tutte le abilità](index.md)",
          "- [Come funzionano i punti abilità](../armature/index.md)",
          "- [Forgia di Gemma](/forgia/): combina pezzi, gemme e talismani per raggiungere il livello che vuoi"]
    write(f"abilita/{ABSLUG[i]}.md", "\n".join(p))

nav_arm = "\n".join(
    f"      - Rango {rg}:\n" + "\n".join(f"          - \"{x['nome']}\": armature/{SSLUG[x['id_set']]}.md"
                                        for x in sorted([x for x in set_arm if x["rango"] == rg], key=lambda x: (x["grado_mostro"], x["id_set"])))
    for rg in RANGHI if any(x["rango"] == rg for x in set_arm))
nav_ab = "\n".join(
    f"      - {cat}:\n" + "\n".join(f"          - \"{a['nome']}\": abilita/{ABSLUG[a['id']]}.md"
                                    for a in sorted([a for a in abil if a["categoria"] == cat], key=lambda a: a["nome"]))
    for cat in CAT_ORD if any(a["categoria"] == cat for a in abil))

# ---------------------------------------------------------------- gemme + talismani
amu_base = sheet("amuleti_nuovi")
amu_cas = [r for r in sheet("amuleti_casuali") if r["rarità"] in ("Comune", "Raro", "Epico", "Leggendario")]
mkt = list(wb["market"].iter_rows(values_only=True))
VENDI_GEMMA = {r[1]: r[3] for r in mkt if r and r[0] == "gemma"}
VENDI_AMU = {r[2]: r[3] for r in mkt if r and r[0] in ("amuleto base", "amuleto casuale")}
GEMMA_ID = {g["id"]: g for g in gemme}
FASCE = [("base", "Fascia base", "le gemme più semplici: la I dal livello 60, la II dal 200, la III dal 300"),
         ("medio", "Fascia media", "la I dal livello 120, la II dal 250, la III dal 350"),
         ("alto", "Fascia alta", "le abilità più forti: la I dal livello 120, la II dal 250, la III dal 350"),
         ("combinata", "Gemme delle abilità combinate", "la I dal livello 120, la II dal 250, la III dal 350; danno livelli di più abilità insieme"),
         ("essenza", "Gemme essenza I", "dal livello 300; danno +1 livello dell'essenza, solo se l'essenza è già attiva con i pezzi indossati (almeno 2)"),
         ("essenza II", "Gemme essenza II", "dal livello 350, con 5 gemme essenza I; danno +1 livello dell'essenza anche senza pezzi del set, fino al suo massimo"),
         ("essenza III", "Gemme essenza III", "dal livello 450, con 10 gemme essenza II; danno il livello massimo dell'essenza anche senza pezzi del set"),
         ("maestro", "Gemme Maestro", "dal livello 400; per ogni classe d'arma 5 gemme con 2 abilità ciascuna; valgono solo con un'arma della loro classe; "
          "si creano con 10 gemme per ciascuna delle loro abilità e non si vendono"),
         ("dio", "Gemme Dio", "dal livello 400; una per classe d'arma, con tutte e 10 le abilità delle sue Maestro; vale solo con un'arma della sua classe; "
          "si crea con le 5 Maestro della classe e non si vende"),
         ("fusa", "Gemme fuse", "dalla 0.12; si ottengono dal Fabbro **sciogliendo** un pezzo d'armatura **T5** (non indossato): la gemma ha le stesse abilità del pezzo, "
          "tranne quella del set. Pezzi con le stesse abilità danno la stessa gemma. Non si creano e non si vendono")]
_PZ_NOME = {p["id_pezzo"]: p["nome"] for p in pezzi}
SET_SKILLS_BOT = {22, 23, 24, 25, 26, 27, 53, 54, 55, *range(64, 80)}   # rules.SET_SKILLS del bot 0.12
FUSA_DA = collections.defaultdict(list)   # "A 2 · B 1" -> nomi dei pezzi T5
for _t in tiers:
    if _t["tier"] == 5:
        _ab = [(_t[f"ab{j}"], _t[f"pt{j}"]) for j in (1, 2, 3) if _t.get(f"ab{j}") and _t.get(f"id_ab{j}") not in SET_SKILLS_BOT]
        if _t.get("negativa"):
            _ab.append((_t["negativa"], _t["pt_neg"]))
        _k = " · ".join(sorted(f"{n} {q}".lower() for n, q in _ab))
        FUSA_DA[_k].append(_PZ_NOME.get(_t["id_pezzo"], _t["id_pezzo"]))

s = ["# Gemme", "",
     f"Ci sono **{len(gemme)} gemme**. Ogni gemma dà punti in un'abilità e si incastona negli **slot** di armi, pezzi di armatura e talismani.", "",
     "## Come funzionano", "",
     "- Ogni pezzo ha da **0 a 3 slot**. **Qualunque gemma entra in qualunque slot.**",
     "- I punti delle gemme si **sommano** a quelli dell'armatura e del talismano, fino al livello massimo dell'abilità.",
     "- Il **livello richiesto** serve solo per **creare** la gemma al Fabbro: una volta creata, la puoi usare a qualunque livello.",
     "- La gemma **II** si crea potenziando la gemma **I** della stessa abilità, e la **III** potenziando la II (non tutte le abilità hanno la III).",
     "- Le gemme si possono **vendere** al mercato, ma non mentre sono incastonate (le Maestro e le Dio non si vendono mai).",
     "- Le gemme **Maestro** e **Dio** valgono solo se hai equipaggiata un'arma della **loro classe**: con un'altra arma restano incastonate ma non danno niente.", "",
     "!!! tip \"Prova le gemme\"", "    Nella [Forgia di Gemma](/forgia/) puoi incastonare le gemme e vedere subito quali abilità si attivano.", "",
     "## Fasce", "",
     table(["Fascia", "Gemme", "Quando"], [(f"[{t}](#{slug(t)})", sum(1 for g in gemme if g["fascia"] == k), d) for k, t, d in FASCE]), ""]
for k, t, d in FASCE:
    lista = sorted([g for g in gemme if g["fascia"] == k], key=lambda g: (g["abilità"], g["punti"]))
    s += [f"## {t}", "", f"*{d[0].upper()}{d[1:]}.*", ""]
    if k in MG_FASCE:
        righe = [(glink(g["id"]), f"[{classi[MG_CLASSE[g['id']]]}](../armi/{CSLUG[MG_CLASSE[g['id']]]}.md)", mg_abilita(g),
                  "<br>".join(mg_ricetta(g)), num(g["prezzo"])) for g in sorted(lista, key=lambda g: g["id"])]
        s += [table(["Gemma", "Classe d'arma", "Abilità", "Gemme richieste", "Zenny"], righe), ""]
        continue
    if k == "fusa":
        righe = []
        for g in sorted(lista, key=lambda g: g["nome"]):
            ab = g["nome"].replace("Gemma fusa ", "")
            chiave = " · ".join(sorted(x.lower() for x in ab.split(" · ")))
            righe.append((ab, ", ".join(sorted(FUSA_DA.get(chiave, []))) or "—"))
        s += [table(["Abilità della gemma", "Si ottiene sciogliendo"], righe), ""]
        continue
    righe = []
    for g in lista:
        mats = [f"{g[f'mat{j}']} ×{num(g[f'qta{j}'])}" for j in (1, 2, 3) if g.get(f"mat{j}")]
        da = GEMMA_ID.get(g["potenzia da"])
        if da:
            mats.insert(0, f"{da['nome']} ×1")
        abl = f"[{g['abilità']}](../abilita/{ABSLUG[g['id_abilita']]}.md)" if g["id_abilita"] in ABSLUG else g["abilità"]
        righe.append((g["nome"], abl, g["punti"], g["livello richiesto"], "<br>".join(mats), num(g["prezzo"]),
                      num(VENDI_GEMMA.get(g["id"]))))
    s += [table(["Gemma", "Abilità", "Punti", "Livello", "Materiali", "Zenny", "Vendita"], righe), ""]
write("gemme/index.md", "\n".join(s))

# --- talismani
BOX = ["bronzo", "argento", "oro", "platino", "diamante", "leggendario"]
CHANCE_AMU = [2, 4, 6, 8, 10, 25]  # probabilità che un box contenga un amuleto (solo per le parole)
SLOT_TXT = {"Comune": "1", "Raro": "1", "Epico": "2", "Leggendario": "2 (50%) o 3 (50%)"}
AB_TXT = {"Comune": "1 abilità da 1 punto",
          "Raro": "1 abilità da 1 punto (70%) o 2 punti (30%)",
          "Epico": "2 abilità: una da 2 punti e una da 1",
          "Leggendario": "2 abilità: una da 2 punti (60%) o 3 (40%), e una da 1 punto (60%) o 2 (40%)"}
FASCIA_TXT = {"base": "solo fascia base", "base, medio": "fascia base e media", "tutte": "tutte le fasce", "tutte, anche le combinate": "tutte le fasce, anche le abilità combinate"}
pool = sorted({g["id_abilita"] for g in gemme if g["fascia"] in ("base", "medio", "alto")}, key=lambda i: AB[i]["nome"])
fascia_ab = {}
for g in gemme:
    if g["fascia"] in ("base", "medio", "alto"):
        fascia_ab[g["id_abilita"]] = g["fascia"]
s = ["# Talismani", "",
     "Il talismano è il settimo pezzo dell'equipaggiamento, insieme all'arma e ai 5 pezzi di armatura. Ci sono due tipi di talismano: **base** e **casuale**.", "",
     "## Talismani base", "",
     "Si creano al Fabbro. **Non hanno abilità proprie**: servono per i loro **slot**, dove incastonare le gemme. Ognuno si ottiene potenziando il precedente.", "",
     table(["Talismano", "Slot", "Livello richiesto", "Materiali", "Zenny", "Vendita"],
           [(a["nome"], a["slot"], a["livello richiesto"],
             "<br>".join(([f"{amu_base[a['potenzia da'] - 1]['nome']} ×1"] if a["potenzia da"] else [])
                         + [f"{a[f'mat{j}']} ×{num(a[f'qta{j}'])}" for j in (1, 2, 3) if a.get(f"mat{j}")]),
             num(a["prezzo"]), num(VENDI_AMU.get(a["nome"]))) for a in amu_base]),
     "",
     "## Talismani casuali", "",
     "Si trovano nei **Box di gilda**. Hanno **abilità e slot estratti a caso** in base alla rarità. "
     "Le due abilità di un talismano sono sempre diverse e i punti non superano mai il massimo dell'abilità.", "",
     table(["Rarità", "Slot", "Abilità", "Abilità possibili", "Vendita", "Smontaggio"],
           [(a["rarità"], SLOT_TXT[a["rarità"]], AB_TXT[a["rarità"]], FASCIA_TXT.get(a["fasce estraibili"], a["fasce estraibili"]),
             num(VENDI_AMU.get(f"Amuleto casuale {a['rarità']}")), a["smontaggio"]) for a in amu_cas]),
     "",
     "Si possono tenere al massimo **50 talismani**: con 50 talismani i box che danno talismani non si aprono. "
     "Quelli che vuoi conservare si possono **bloccare**: un talismano bloccato non si vende e non si smonta. "
     "Smontando un talismano casuale si ottengono gioielli.", "",
     "### Dai Box di gilda", "",
     "Ogni Box di gilda (tutti: bronzo, argento, oro, platino, diamante e leggendario) ha il **5%** di contenere anche un talismano casuale, "
     "se chi lo apre è almeno al **livello 120**. Dalla 0.12 c'è il **pity**: ogni box aperto senza talismano aggiunge **+10%** al successivo (15%, 25%, 35%…), e si torna al 5% quando ne trovi uno. La rarità dipende dal **livello del cacciatore** che apre il box, non dal box. "
     "La scheda del box nel bot mostra quale rarità puoi trovare.", "",
     table(["Livello del cacciatore", "Contiene un talismano", "Rarità"],
           [("sotto il 120", "—", "—"), ("120-200", "5%", "Raro"), ("201-300", "5%", "Epico"), ("oltre il 300", "5%", "Leggendario")]),
     "",
     "*Per ora nessun box dà talismani Comuni.*", "",
     "### Dal Dungeon", "",
     "Completato un [dungeon](../guida/07-dungeon.md), ogni partecipante riceve **5 talismani**: comuni fino al ciclo 2, rari ai cicli 3-4, epici ai 5-6, leggendari dal 7.", "",
     "### Al Calderone", "",
     "Nel [Calderone](../villaggio/calderone.md) del villaggio:", "",
     "- **Ricicla**: 3 talismani diventano 1 talismano nuovo della rarità più bassa dei tre, con abilità diverse; **10%** di salire di una rarità.",
     "- **Fondi**: 2 talismani della **stessa rarità** con **2 abilità** ciascuno diventano uno solo, con un'abilità a caso di ognuno e gli slot del migliore. "
     "**20%** di perdere uno slot e **20%** che un'abilità perda un livello. Costa zenny e 2 materiali rari a caso.", "",
     "### Abilità che possono uscire", "",
     "Solo le abilità che hanno una gemma di fascia base, media o alta. "
     "Ogni abilità ha un peso in base alla fascia della sua gemma: **base 3, media 2, alta 1** (un'abilità di fascia base esce tre volte più spesso di una di fascia alta). "
     "Le essenze non escono mai; le abilità combinate (che hanno una gemma) solo sui talismani Leggendari.", "",
     table(["Abilità", "Fascia", "Livello max"],
           [(f"[{AB[i]['nome']}](../abilita/{ABSLUG[i]}.md)", {"base": "base", "medio": "media", "alto": "alta"}[fascia_ab[i]], AB[i]["max"]) for i in pool])]
write("talismani/index.md", "\n".join(s))

# ---------------------------------------------------------------- oggetti + mercato
edifici = sheet("edifici")
VENDI = {}
for r in mkt:
    if r and r[0] in ("materiale", "risorsa", "varie") and isinstance(r[1], int):
        VENDI[r[1]] = r[3]
NOME2ID = {o["nome"]: o["id"] for o in oggetti}
OGG = {o["id"]: o for o in oggetti}
USO = collections.defaultdict(collections.Counter)  # id -> {categoria: n}
for a in armi:
    for k in (1, 2, 3):
        if a.get(f"mat{k}_id"):
            USO[a[f"mat{k}_id"]]["armi"] += 1
for t in tiers:
    for k in range(1, 6):
        if t.get(f"mat_id{k}"):
            USO[t[f"mat_id{k}"]]["pezzi di armatura"] += 1
for g in gemme:
    for k in (1, 2, 3):
        if g.get(f"mat{k}") in NOME2ID:
            USO[NOME2ID[g[f"mat{k}"]]]["gemme"] += 1
for a in amu_base:
    for k in (1, 2, 3):
        if a.get(f"mat{k}") in NOME2ID:
            USO[NOME2ID[a[f"mat{k}"]]]["talismani"] += 1
for e in edifici:
    if e.get("idOggetto"):
        USO[e["idOggetto"]]["edifici del villaggio"] += 1


def uso(i):
    u = USO.get(i)
    if not u:
        return "—"
    return ", ".join(f"{k} ({n})" for k, n in sorted(u.items(), key=lambda kv: -kv[1]))


LUOGO_LINK = {l["luogo"]: f"[{l['luogo']}](../spedizioni/index.md#{slug(l['luogo'])})" for l in luoghi}


def fonte(o):
    parti = []
    for pezzo in (o["fonte"] or "").split(" · "):
        if pezzo.startswith("Spedizione: "):
            parti.append("Spedizione: " + ", ".join(LUOGO_LINK.get(x.strip(), x.strip()) for x in pezzo[12:].split(",")))
        elif pezzo in ("Fattoria", "Miniera"):
            parti.append(f"{pezzo} del villaggio")
        elif pezzo:
            parti.append(pezzo)
    return "<br>".join(parti) or "—"


def vend(i):
    return num(VENDI[i]) if i in VENDI else "non vendibile"


GACHA = {o["id"] for o in oggetti if "riservato al gacha" in (o["fonte"] or "")}
CONSUMABILI = [r for r in mkt if r and isinstance(r[0], int) and (1050 <= r[0] < 1100 or 1500 <= r[0] <= 1600)]
GIOI_MKT = {r[0]: r for r in mkt if r and isinstance(r[0], int) and 1401 <= r[0] <= 1407}   # 0.10.8: gioielli al Market, prezzo fisso
TICK_MKT = {r[0]: r for r in mkt if r and isinstance(r[0], int) and 1421 <= r[0] <= 1425}   # 0.10.10: ticket mostri al Market
CONS_ID = {r[0] for r in CONSUMABILI}
CAT_RIS = [("Piante e funghi", range(1001, 1050)), ("Minerali e cristalli", range(1101, 1200)), ("Insetti", range(1201, 1300))]

EDIFICI = ["Capo", "Fabbro", "Balista", "Miniera", "Fattoria", "Calderone", "Esca"]
# --- dove si usano gli oggetti (ricette)
MKT_ID = {r[0]: r for r in mkt if r and isinstance(r[0], int) and r[0] > 1000}
CONS_MKT = {r[0]: r for r in CONSUMABILI}
U_ARMI = collections.defaultdict(lambda: collections.defaultdict(dict))   # id -> (ramo, versione) -> classe -> qta
for a in armi:
    for k in (1, 2, 3):
        if a.get(f"mat{k}_id"):
            U_ARMI[a[f"mat{k}_id"]][(a["ramo"], a["versione"])][a["classe"]] = a[f"qta{k}"]
U_ARM = collections.defaultdict(lambda: collections.defaultdict(list))    # id -> (set, tier) -> [(pezzo, qta)]
_PZ = {z["id_pezzo"]: z for z in pezzi}
for t in tiers:
    for k in range(1, 6):
        if t.get(f"mat_id{k}") and t["id_pezzo"] in _PZ:
            U_ARM[t[f"mat_id{k}"]][(_PZ[t["id_pezzo"]]["id_set"], t["tier"])].append((TIPI.get(_PZ[t["id_pezzo"]]["idTipo"], _PZ[t["id_pezzo"]]["nome"]), t[f"qta{k}"]))
U_GEM = collections.defaultdict(list)
for g in gemme:
    for k in (1, 2, 3):
        if g.get(f"mat{k}") in OID:
            U_GEM[OID[g[f"mat{k}"]]].append((g["id"], g[f"qta{k}"]))
U_AMU = collections.defaultdict(list)
for a in amu_base:
    for k in (1, 2, 3):
        if a.get(f"mat{k}") in OID:
            U_AMU[OID[a[f"mat{k}"]]].append((a["nome"], a[f"qta{k}"], a["livello richiesto"]))
U_EDI = collections.defaultdict(list)
for e in edifici:
    if e.get("idOggetto"):
        U_EDI[e["idOggetto"]].append((e["edificio"], e["livello_target"], e["quantita_totale"]))
SPED_DI = collections.defaultdict(list)
for d in sped_drop:
    SPED_DI[d["id_oggetto"]].append(d)
LUOGO_ID = {l["id"]: l for l in luoghi}
DROP_DI = {oid: (g, rar) for g, lst in DROP.items() for rar, _, oid in lst}
SMONTA = {}
for a in amu_cas:
    m = re.match(r"(\d+) (.+)", a["smontaggio"] or "")
    if m:
        SMONTA.setdefault(m.group(2), []).append(f"{a['rarità']} ({m.group(1)})")
NCLASSI = len(classi)


def tipo_ogg(i):
    if i <= 300:
        return "materiale"
    if 1001 <= i < 1050:
        return "pianta"
    if i in (1051, 1052):
        return "seme"
    if 1101 <= i < 1200:
        return "minerale"
    if 1201 <= i < 1300:
        return "insetto"
    if 1403 <= i <= 1407:
        return "gioiello"
    if i in (1401, 1402):
        return "oggetto delle spedizioni"
    if i in (1408, 1409, 1410, 1411, 1412, 1418):
        return "box"
    if 1413 <= i <= 1417 or i == 1419:
        return "ticket sfida"
    if 1421 <= i <= 1425:
        return "ticket mostri"
    if i == 1430:
        return "ticket esperienza"
    if i == 1431:
        return "ticket dungeon"
    if 1601 <= i <= 1699:
        return "gemma del gatto"
    return "consumabile"


def descrizione(o):
    i, t = o["id"], tipo_ogg(o["id"])
    if t == "materiale":
        g, rar = DROP_DI[i]
        return f"Materiale **{rar}** del [{MOSTRI[g]}](../mostri/{MSLUG[g]}.md), il mostro di grado {g}."
    if t in ("pianta", "seme", "insetto"):
        return f"{t.capitalize()} della **Fattoria**, disponibile dal livello {o['livello']} del cacciatore." + (" Si usa anche in caccia come consumabile." if t == "seme" else "")
    if t == "minerale":
        return f"Minerale della **Miniera**, disponibile dal livello {o['livello']} del cacciatore."
    if t == "gioiello":
        return "Gioiello: serve al Fabbro per creare gemme e talismani."
    if t == "oggetto delle spedizioni":
        return "Oggetto che il Palico trova in spedizione."
    if t == "box":
        m = re.search(r"contiene (\d) (Ticket mostri \d+-\d+)", o["fonte"])
        return (f"Box di gilda: contiene **{m.group(1)} {olink(TICKET_ID[m.group(2)], '', m.group(2))}**, 2 oggetti comuni e 1 non comune "
                "delle spedizioni dove si trova e a volte un [talismano casuale](../talismani/index.md#dai-box-di-gilda).")
    if t == "ticket sfida":
        return "Ticket sfida: sblocca i potenziamenti delle armi; quello del ciclo in corso serve anche per la [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione)."
    if t == "ticket mostri":
        a, b = map(int, re.search(r"(\d+)-(\d+)", o["nome"]).groups())
        return f"Posta una [missione](../guida/01-come-si-gioca.md#le-missioni) su un mostro a scelta tra il {a} e il {b} ([{MOSTRI[a]}](../mostri/{MSLUG[a]}.md) … [{MOSTRI[b]}](../mostri/{MSLUG[b]}.md)), fino al record della Gilda."
    if t == "ticket esperienza":
        return "Dà subito **+25.000 esperienza** appena comprato, senza i limiti dell'esperienza dei mostri, e lo annuncia in chat."
    r = CONS_MKT.get(i)
    return f"Consumabile da usare in caccia: **{r[2]}** (durata: {r[3]})." if r else "Consumabile."


def dove(o):
    i, t = o["id"], tipo_ogg(o["id"])
    out = []
    if t == "materiale":
        g, rar = DROP_DI[i]
        out.append(f"Dal [{MOSTRI[g]}](../mostri/{MSLUG[g]}.md) (materiale {rar}): la probabilità dipende dal ciclo, vedi la sua pagina.")
        out.append("Sacco abbandonato, parti recise e Ricerca del mostro.")
        out.append(f"[Calderone](../villaggio/calderone.md) del villaggio: consegne e scambio di materiali (mostri 1-{min(100, (g + 19) // 20 * 20)} dal livello {(g + 19) // 20} del Calderone).")
    if t in ("pianta", "seme", "insetto"):
        out.append(f"Consegne della [Fattoria](../villaggio/fattoria.md) del villaggio, dal livello {o['livello']} del cacciatore.")
    if t == "minerale":
        out.append(f"Consegne della [Miniera](../villaggio/miniera.md) del villaggio, dal livello {o['livello']} del cacciatore.")
    for d in sorted(SPED_DI.get(i, []), key=lambda d: d["id_luogo"]):
        l = LUOGO_ID[d["id_luogo"]]
        q = f"{d['qta_min']}" if d["qta_min"] == d["qta_max"] else f"{d['qta_min']}–{d['qta_max']}"
        out.append(f"Spedizione [{l['luogo']}](../spedizioni/{LSLUG[l['luogo']]}.md) (dal livello {l['livello']}): {pct(d['chance_%'])} a viaggio, ×{q}.")
    if t == "box":
        out.append("Dai mostri della caccia, in base al tuo livello: vedi [Box di gilda](../spedizioni/index.md#box-di-gilda).")
    if o["nome"] in SMONTA:
        out.append("Smontando i [talismani casuali](../talismani/index.md): " + ", ".join(SMONTA[o["nome"]]) + ".")
    if t == "ticket sfida":
        cicli = [c for c in CICLI if any(x[0] == i for x in ts_ciclo(c))]
        out.append(f"Dai mostri della caccia sconfitti, dal ciclo {cicli[0]}: {TS_PCT}. Vedi [Ticket](../mostri/index.md#ticket).")
    if t == "ticket mostri":
        a, b = map(int, re.search(r"(\d+)-(\d+)", o["nome"]).groups())
        out.append(f"10% da ogni mostro {a}-{b} della caccia sconfitto, per chi l'ha colpito.")
        out.append("Nei Box di gilda: " + ", ".join(olink(OID[x], "") for x in BOX_DI.get(o["nome"], [])) + ".")
        out.append("Convertendo al Market i vecchi ticket di un solo mostro dello stesso gruppo.")
    if i in MKT_ID:
        out.append("Si compra al [Mercato](../mercato/index.md).")
    return out


def usi(o):
    i, t = o["id"], tipo_ogg(o["id"])
    out = []
    if U_ARMI.get(i):
        parti = []
        for (ramo, ver), cl in sorted(U_ARMI[i].items(), key=lambda kv: ([r["ramo"] for r in rami].index(kv[0][0]) if kv[0][0] in [r["ramo"] for r in rami] else 99, kv[0][1])):
            qs = sorted(set(cl.values()))
            q = f"×{num(qs[0])}" if len(qs) == 1 else f"×{num(qs[0])}–{num(qs[-1])}"
            chi = "tutte le classi" if len(cl) == NCLASSI else ", ".join(f"[{classi[c]}](../armi/{CSLUG[c]}.md)" for c in sorted(cl))
            parti.append(f"{ramo} {ROMANI[ver]} ({chi}, {q})")
        out.append("**Armi:** " + "; ".join(parti))
    if U_ARM.get(i):
        per_set = collections.defaultdict(dict)
        for (xid, tr), lst in U_ARM[i].items():
            per_set[xid][tr] = lst
        parti = []
        for xid, trs in sorted(per_set.items(), key=lambda kv: (RANGHI.index(SET_ID[kv[0]]["rango"]), SET_ID[kv[0]]["grado_mostro"])):
            npz = len(PEZZI_SET[xid])
            pezzi_t = []
            for tr, lst in sorted(trs.items()):
                if len(lst) == npz and len({q for _, q in lst}) == 1:
                    pezzi_t.append(f"T{tr} ×{num(lst[0][1])}" + ("" if npz == 1 else " a pezzo"))
                else:
                    pezzi_t.append(f"T{tr} " + ", ".join(f"{tp} ×{num(q)}" for tp, q in lst))
            parti.append(f"[{SET_ID[xid]['nome']}](../armature/{SSLUG[xid]}.md) ({', '.join(pezzi_t)})")
        out.append("**Armature:** " + "; ".join(parti))
    if U_GEM.get(i):
        out.append("**Gemme:** " + ", ".join(f"{glink(g, '')} ×{num(q)}" for g, q in U_GEM[i]))
    if U_AMU.get(i):
        out.append("**Talismani:** " + ", ".join(f"[{n}](../talismani/index.md#talismani-base) ×{num(q)}" for n, q, _ in U_AMU[i]))
    if U_EDI.get(i):
        out.append("**Villaggio:** " + ", ".join(f"[{e}](../villaggio/{slug(e)}.md) " + ("(ogni esca)" if e == "Esca" else f"livello {lv}") + f" ×{num(q)}"
                                               for e, lv, q in sorted(U_EDI[i], key=lambda x: (EDIFICI.index(x[0]) if x[0] in EDIFICI else 99, x[1]))) + " (totale della gilda)")
    if t == "materiale":
        out.append("Scambio al [Calderone](../villaggio/calderone.md): 10 materiali di un mostro → 5 della stessa rarità di un altro.")
    if t in ("seme", "consumabile") and i in CONS_MKT:
        out.append(f"Si usa in caccia: {CONS_MKT[i][2]}.")
    if t == "box":
        out.append("Si apre con `/apri box` o con il bottone 🎁 **Box di gilda** della Bacheca.")
    if t == "ticket sfida":
        out.append("Sbloccare i potenziamenti delle armi; donato alla Mensa o per indire un'Elezione (solo quello del ciclo in corso).")
    if t == "ticket mostri":
        out.append("Postare una missione sul mostro scelto, per cacciarlo quando vuoi.")
    return out


def mercato(o):
    i = o["id"]
    out = []
    r = MKT_ID.get(i)
    if r:
        if i in CONS_MKT and r[8] is not None:
            out.append(f"**Compra:** {num(r[8])} zenny al livello 1, {num(r[10])} al 100, {num(r[18])} al 500 (cresce con il tuo livello), dal livello {r[5]}.")
        elif i in CONS_MKT:
            out.append(f"**Compra:** {r[7].split('prezzo: ')[-1].split(';')[0]}, dal livello {r[5]}.")
        else:
            out.append(f"**Compra:** {num(r[8])} zenny (prezzo fisso), dal livello {r[5]}.")
    out.append(f"**Vendi:** {num(VENDI[i])} zenny." if i in VENDI else "**Vendi:** non si vende.")
    return out


def limiti_ogg(o):
    i, t = o["id"], tipo_ogg(o["id"])
    out = []
    r = MKT_ID.get(i)
    if r and r[6]:
        out.append(f"Al Mercato se ne comprano al massimo **{r[6]} al giorno**" + (" per tipo" if t in ("gioiello", "ticket mostri") else "") + ".")
    if i in CONS_MKT:
        out.append(f"Effetto: {r[2]}; durata: {r[3]}. Vale solo per chi lo usa e solo sul mostro in corso.")
        if r[7]:
            out.append(r[7][0].upper() + r[7][1:].split("; prezzo:")[0].split(" prezzo:")[0] + ".")
    if t == "ticket mostri":
        out.append("Al Mercato si comprano solo se ne hai **meno di 5**. Si scelgono solo i mostri già raggiunti dalla Gilda.")
    if t == "ticket esperienza":
        out.append("Solo fino a **metà del livello del giocatore più alto** del server; si usa appena comprato (dalla 0.11.6; prima uno al giorno sotto il livello 120).")
    if t == "box":
        out.append("Con **50 talismani** in borsa i box che danno talismani non si aprono.")
    return out


def pagina_oggetto(o):
    p = [f"# {o['nome']}", "", descrizione(o), "", "## Dove si ottiene", ""]
    p += [f"- {x}" for x in dove(o)] or ["- —"]
    u = usi(o)
    p += ["", "## A cosa serve", ""] + ([f"- {x}" for x in u] if u else ["Non serve per costruire niente: si può vendere."])
    p += ["", "## Mercato", ""] + [f"- {x}" for x in mercato(o)]
    lm = limiti_ogg(o)
    if lm:
        p += ["", "## Limiti", ""] + [f"- {x}" for x in lm]
    p += ["", "---", "", "[Tutti gli oggetti](index.md)"]
    write(f"oggetti/{OSLUG[o['id']]}.md", "\n".join(p))


for o in VISIBILI:
    pagina_oggetto(o)
if 1431 in OSLUG:   # 0.13: Ticket dungeon
    write(f"oggetti/{OSLUG[1431]}.md", "\n".join([
        f"# {ogg_nome.get(1431, 'Ticket dungeon')}", "", "Ticket per entrare in un [dungeon](../guida/07-dungeon.md).", "",
        "## Dove si ottiene", "",
        "- Nei [Box di gilda](../spedizioni/index.md#box-di-gilda): **10%** a box, se chi lo apre è almeno al **livello 200**.",
        "- Nelle [spedizioni](../spedizioni/index.md) del Palico nei luoghi dal **livello 200**: **5%**.", "",
        "## A cosa serve", "",
        "- Con **/dungeon** chi propone il dungeon paga un ticket, e **Partecipa** costa un ticket a ogni altro cacciatore (fino a 8).",
        "- Se il dungeon non parte entro **30 minuti** i ticket tornano; se un mostro scappa, il dungeon fallisce e i ticket non tornano.", "",
        "---", "", "[Tutti gli oggetti](index.md) · [Dungeon](../guida/07-dungeon.md)"]))

# --- una pagina per gemma
SUCC = collections.defaultdict(list)
for g in gemme:
    if g["potenzia da"]:
        SUCC[g["potenzia da"]].append(g["id"])
for g in MG:
    c = MG_CLASSE[g["id"]]; cl = f"[{classi[c]}](../armi/{CSLUG[c]}.md)"
    usi = [x for x in MG if any(y == g["id"] for y, _ in MG_RIC[x["id"]])]
    p = [f"# {g['nome']}", "",
         f"Gemma **{g['fascia'].capitalize()}** di {cl}: {mg_abilita(g)}.", "",
         "## Dove si ottiene", "",
         f"- Si crea al **Fabbro** (Crea gemma → Maestro e Dio) dal livello **{g['livello richiesto']}**.",
         f"- Costo: {', '.join(mg_ricetta(g, ''))}; {num(g['prezzo'])} zenny.", "",
         "## A cosa serve", "",
         f"- Si incastona in uno **slot** di arma, pezzo di armatura o talismano e dà tutte le abilità qui sopra, **solo se hai equipaggiata un'arma {cl}**.",
         *([f"- Serve per creare {', '.join(glink(x['id'], '') for x in usi)}."] if usi else []), "",
         "## Mercato", "", "- **Vendi:** non si vende.", "",
         "## Limiti", "",
         f"- Il livello {g['livello richiesto']} serve solo per **crearla**.",
         f"- Con un'arma di un'altra classe non dà niente.", "",
         "---", "", "[Tutte le gemme](gemme.md) · [Gemme: regole e fasce](../gemme/index.md#gemme-maestro)"]
    write(f"oggetti/{GSLUG[g['id']]}.md", "\n".join(p))
MG_USO = collections.defaultdict(list)   # gemma normale -> Maestro che la usano
for x in MG:
    for y, q in MG_RIC[x["id"]]:
        MG_USO[y].append((x["id"], q))
_AB_NOME = {AB[i]["nome"].lower(): i for i in AB}
for g in gemme:
    if g["fascia"] != "fusa":
        continue
    _ab = g["nome"].replace("Gemma fusa ", "")
    _parti = []
    for x in _ab.split(" · "):
        n, _, q = x.rpartition(" ")
        _parti.append(f"{ab_link(_AB_NOME[n.lower()]) if n.lower() in _AB_NOME else n} +{q}")
    _da = sorted(FUSA_DA.get(" · ".join(sorted(x.lower() for x in _ab.split(" · "))), []))
    p = [f"# {g['nome']}", "",
         f"Gemma fusa (dalla 0.12): {', '.join(_parti)}.", "",
         "## Dove si ottiene", "",
         "- Dal **Fabbro**, **sciogliendo** un pezzo d'armatura **T5** che non indossi: la gemma ha le stesse abilità del pezzo, tranne quella del set.",
         *([f"- Pezzi che danno questa gemma: {', '.join(_da)}."] if _da else []), "",
         "## A cosa serve", "",
         "- Si incastona in uno **slot** di arma, pezzo di armatura o talismano e dà tutte le abilità qui sopra.", "",
         "## Mercato", "", "- **Vendi:** non si vende.", "",
         "---", "", "[Tutte le gemme](gemme.md) · [Gemme: regole e fasce](../gemme/index.md#gemme-fuse)"]
    write(f"oggetti/{GSLUG[g['id']]}.md", "\n".join(p))
_GATTO = {1601: ("Arboricolo", "piante e insetti +150% di peso"), 1602: ("Scavatore", "minerali +150% di peso"),
          1603: ("Gioielliere", "gioielli +150% di peso"), 1604: ("Razziatore", "Box di gilda +150% di peso"),
          1605: ("Velocista", "spedizioni −5 minuti"), 1606: ("Visore notturno", "spedizioni notturne: bottino ×6 invece di ×5, al massimo +1"),
          1607: ("Ninja Tabi", "spedizione notturna di 6 ore invece di 8, una volta sola")}
for _i, (_set, _eff) in _GATTO.items():
    if _i not in OSLUG:
        continue
    write(f"oggetti/{OSLUG[_i]}.md", "\n".join([
        f"# {ogg_nome.get(_i, _i)}", "",
        f"Gemma del gatto (dalla 0.12): **1 punto** dell'abilità del Palico **{_set}** ({_eff}).", "",
        "## Dove si ottiene", "",
        (f"- **Sciogliendo** il {_set} (elmo) al [Miaosmith](../spedizioni/index.md#miaosmith): 8 materiali rari dei mostri 31, 32 e 33 e 20.000 zenny (dalla 0.12.2)." if _i == 1606 else
         f"- **Sciogliendo** i {_set} (piedi) al [Miaosmith](../spedizioni/index.md#miaosmith): 8 materiali rari dei mostri 34, 35 e 36 e 20.000 zenny (dalla 0.12.4)." if _i == 1607 else
         f"- **Sciogliendo** l'elmo o la cotta {_set} al [Miaosmith](../spedizioni/index.md#miaosmith): 8 materiali rari di 3 mostri tra l'1 e il 30 e 20.000 zenny."), "",
        "## A cosa serve", "",
        "- Si incastona in uno dei **2 slot** dei pezzi del Palico (Miaosmith). Dalle gemme il Palico prende al massimo **1 punto** per abilità.", "",
        "## Mercato", "", "- **Vendi:** non si vende.", "",
        "---", "", "[Tutti gli oggetti](index.md) · [Spedizioni](../spedizioni/index.md#miaosmith)"]))
for g in gemme:
    if g["fascia"] in MG_FASCE or g["fascia"] == "fusa":
        continue
    mats = ([f"{glink(GEMMA_ID[g['potenzia da']]['id'], '')} ×1"] if g["potenzia da"] in GEMMA_ID else []) + \
           [f"{olink(OID[g[f'mat{k}']], '', g[f'mat{k}']) if g[f'mat{k}'] in OID else g[f'mat{k}']} ×{num(g[f'qta{k}'])}" for k in (1, 2, 3) if g.get(f"mat{k}")]
    _usi = ", ".join(f"{glink(x, '')} (×{q})" for x, q in MG_USO.get(g["id"], []))
    abl = ab_link(g["id_abilita"]) if g["id_abilita"] in AB else g["abilità"]
    p = [f"# {g['nome']}", "",
         (f"Gemma di **{abl}**" + {"essenza": " (gemma essenza I: +1 livello dell'essenza, solo se l'essenza è già attiva con i pezzi indossati)",
                                 "essenza II": " (gemma essenza II: +1 livello dell'essenza anche senza pezzi del set, fino al suo massimo)",
                                 "essenza III": " (gemma essenza III: il livello massimo dell'essenza anche senza pezzi del set)"}[g["fascia"]]
          if g["fascia"] in ("essenza", "essenza II", "essenza III") else f"Gemma di **{abl}** +{g['punti']}")
         + f". Fascia: {g['fascia']}.", "",
         "## Dove si ottiene", "",
         f"- Si crea al **Fabbro** dal livello **{g['livello richiesto']}**" + (", potenziando la gemma del grado prima" if g["potenzia da"] else "") + ".",
         f"- Costo: {', '.join(mats)}; {num(g['prezzo'])} zenny.", "",
         "## A cosa serve", "",
         f"- Si incastona in uno **slot** di arma, pezzo di armatura o talismano: dà **{g['punti']} punt{'o' if g['punti'] == 1 else 'i'}** di {abl}.",
         *([f"- Si potenzia in {', '.join(glink(x, '') for x in SUCC[g['id']])}."] if SUCC.get(g["id"]) else []),
         *([f"- Serve per creare le gemme Maestro: {_usi}."] if _usi else []), "",
         "## Mercato", "",
         f"- **Vendi:** {num(VENDI_GEMMA[g['id']])} zenny." if g["id"] in VENDI_GEMMA else "- **Vendi:** non si vende.", "",
         "## Limiti", "",
         f"- Il livello {g['livello richiesto']} serve solo per **crearla**: una volta creata si usa a qualunque livello.",
         "- Non si vende mentre è incastonata.", "",
         "---", "", "[Tutte le gemme](gemme.md) · [Gemme: regole e fasce](../gemme/index.md)"]
    write(f"oggetti/{GSLUG[g['id']]}.md", "\n".join(p))

# --- elenchi
def elenco_lettere(voci):
    """[(nome, link)] -> una riga per lettera"""
    per = collections.OrderedDict()
    for nome, link in sorted(voci, key=lambda v: slug(v[0])):
        per.setdefault(slug(nome)[0].upper(), []).append(link)
    return "\n".join(f"**{k}** · " + " · ".join(v) + "\n" for k, v in per.items())


ALTRI = [("Consumabili", "consumabile"), ("Gemme del gatto", "gemma del gatto"), ("Box di gilda", "box"), ("Ticket", "ticket")]
s = ["# Oggetti", "",
     "Tutti gli oggetti della borsa del cacciatore, in ordine alfabetico. Apri un oggetto per sapere dove si ottiene, a cosa serve, quanto vale al mercato e i suoi limiti.", "",
     "| Elenco | Cosa contiene |", "|---|---|",
     "| [Drop dei mostri](dai-mostri.md) | i 3 materiali di ogni mostro, in ordine di grado |",
     "| [Fattoria e Miniera](fattoria-e-miniera.md) | piante, semi, insetti e minerali del villaggio |",
     "| [Spedizioni](spedizioni.md) | cosa trova il Palico, luogo per luogo |",
     "| [Gemme](gemme.md) | tutte le gemme, per abilità |", "",
     "## Altri oggetti", ""]
for titolo, k in ALTRI:
    s.append(f"- **{titolo}:** " + ", ".join(olink(o["id"], "") for o in VISIBILI if tipo_ogg(o["id"]).startswith(k)
                                              or (k == "consumabile" and tipo_ogg(o["id"]) == "seme")))
s += ["", "## Tutti gli oggetti", "", elenco_lettere([(o["nome"], olink(o["id"], "")) for o in VISIBILI])]
write("oggetti/index.md", "\n".join(s))

righe = []
for g, n in sorted(MOSTRI.items()):
    d = {rar: olink(oid, "", nome.split(": ", 1)[-1]) for rar, nome, oid in DROP[g]}
    righe.append((g, f"[{n}](../mostri/{MSLUG[g]}.md)", d.get("comune", "—"), d.get("non comune", "—"), d.get("raro", "—")))
write("oggetti/dai-mostri.md", "\n".join(["# Drop dei mostri", "",
      "I tre materiali di ogni mostro, in ordine di grado. La probabilità di ognuno dipende dal ciclo: vedi [rarità dei materiali per ciclo](../mostri/index.md#rarita-dei-materiali-per-ciclo).", "",
      table(["Grado", "Mostro", "Comune", "Non comune", "Raro"], righe)]))

fat = [o for o in VISIBILI if tipo_ogg(o["id"]) in ("pianta", "seme", "insetto")]
min_ = [o for o in VISIBILI if tipo_ogg(o["id"]) == "minerale"]
write("oggetti/fattoria-e-miniera.md", "\n".join(["# Fattoria e Miniera", "",
      "La [Fattoria](../villaggio/fattoria.md) e la [Miniera](../villaggio/miniera.md) del villaggio consegnano a ogni cacciatore oggetti a caso tra quelli **sbloccati dal suo livello**. "
      "Molti si trovano anche nelle [spedizioni](spedizioni.md).", "",
      "## Fattoria", "", table(["Oggetto", "Tipo", "Dal livello"], [(olink(o["id"], ""), tipo_ogg(o["id"]), o["livello"]) for o in sorted(fat, key=lambda o: (o["livello"], o["nome"]))]), "",
      "## Miniera", "", table(["Oggetto", "Dal livello"], [(olink(o["id"], ""), o["livello"]) for o in sorted(min_, key=lambda o: (o["livello"], o["nome"]))])]))

s = ["# Oggetti delle spedizioni", "", "Cosa trova il Palico, luogo per luogo. Probabilità e quantità sono nella pagina di ogni luogo.", ""]
righe = []
for l in luoghi:
    ds = sorted([d for d in sped_drop if d["id_luogo"] == l["id"]], key=lambda d: (ORD[d["rarità"]], d["oggetto"]))
    righe.append((f"[{l['luogo']}](../spedizioni/{LSLUG[l['luogo']]}.md)", l["livello"], ", ".join(olink(d["id_oggetto"], "", d["oggetto"]) for d in ds)))
s += [table(["Luogo", "Dal livello", "Oggetti"], righe)]
write("oggetti/spedizioni.md", "\n".join(s))

righe = []
for a in sorted({g["id_abilita"] for g in gemme if g["fascia"] not in MG_FASCE}, key=lambda i: slug(AB[i]["nome"]) if i in AB else ""):
    gs = sorted(GEMME_AB[a], key=lambda g: g["punti"])
    righe.append((ab_link(a) if a in AB else gs[0]["abilità"], ", ".join(glink(g["id"], "") for g in gs), " / ".join(str(g["livello richiesto"]) for g in gs)))
write("oggetti/gemme.md", "\n".join(["# Gemme", "",
      f"Le {len(gemme)} gemme, per abilità. Regole e fasce nella pagina [Gemme](../gemme/index.md).", "",
      table(["Abilità", "Gemme", "Livello richiesto"], righe), "",
      "## Gemme Maestro e Dio", "", "Dal livello 400, valgono solo con un'arma della loro classe.", "",
      table(["Classe d'arma", "Gemme"], [(f"[{classi[c]}](../armi/{CSLUG[c]}.md)", ", ".join(glink(g["id"], "") for g in sorted(MG, key=lambda g: (g["fascia"] == "dio", g["id"])) if MG_CLASSE[g["id"]] == c))
                                         for c in sorted(set(MG_CLASSE.values()))])]))

# --- mercato
LIVP = [1, 100, 250, 500]   # i livelli dei prezzi del bot (colonne L1 … L500 del foglio market)
_LCOL = [1, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500]
righe = []
for r in CONSUMABILI:
    righe.append((olink(r[0], "../oggetti/", r[1]), "consumabile", r[2], f"{num(r[8])} zenny" if r[8] is not None else "5.000 × (8 × ciclo − 5)", r[5], r[6] or "senza limite"))
for r in GIOI_MKT.values():
    righe.append((olink(r[0], "../oggetti/", r[1]), "gioiello", r[2], f"{num(r[8])} zenny", r[5], r[6] or "senza limite"))
for r in TICK_MKT.values():
    righe.append((olink(r[0], "../oggetti/", r[1]), "ticket mostri", "posta una missione", f"{num(r[8])} zenny", r[5], f"{r[6]} (se ne hai meno di 5)"))
_te = MKT_ID.get(1430)
if _te:
    righe.append((olink(1430, "../oggetti/", _te[1]), "ticket", _te[2], f"{num(_te[8])} zenny", "fino a metà del livello più alto", _te[6]))
s = ["# Mercato", "",
     "Al mercato si **comprano** consumabili, gioielli e ticket, si **vendono** materiali, risorse, gioielli, gemme e talismani, "
     "si **riciclano** armi e armature e si **convertono** i vecchi ticket di un solo mostro.", "",
     "## In vendita", "",
     table(["Oggetto", "Tipo", "Effetto", "Prezzo base", "Dal livello", "Al giorno"], righe), "",
     "### Consumabili", "",
     "Il prezzo dei consumabili **cresce con il tuo livello** (la Palla pittura invece con il ciclo della caccia: 15.000 al ciclo 1, 55.000 al 2, 95.000 al 3…). "
     "Valgono solo per chi li usa e solo sul mostro in corso; non si rivendono e si comprano **senza limite al giorno**. Gli effetti che crescono col livello contano i livelli a centinaia: per esempio un Seme potenza al livello 250 dà attacco +7% per 9 attacchi.", "",
     selettore("prezzo", "Prezzi al livello", [(l, f"{l}") for l in LIVP])]
for k, l in enumerate(LIVP):
    s.append(blocco("prezzo", l, f"Livello {l}", table(["Consumabile", f"Prezzo al livello {l}"],
                                                       [(r[1], num(r[8 + _LCOL.index(l)]) + " zenny") for r in CONSUMABILI if r[8] is not None])))
s += ["### Gioielli", "",
      "Prezzo fisso, uguale a ogni livello, **senza limite al giorno** (dalla 0.11.8; prima 15 per tipo), con i bottoni da 1, 5 e 10. Comprati, vanno tra i materiali. "
      "Si trovano anche nelle spedizioni e nelle consegne di [Fattoria e Miniera](../villaggio/index.md#consegne-di-miniera-fattoria-e-calderone).", "",
      "### Ticket mostri", "",
      "Prezzo fisso, al massimo **5 al giorno per tipo** e solo se ne hai **meno di 5**. Si posta una missione su un mostro a scelta del gruppo, fino al record della Gilda.", "",
      "### Ticket esperienza", "",
      "**Tre al giorno**, a **100.000 zenny** l'uno, solo fino a **metà del livello del giocatore più alto** del server: ognuno dà subito **+25.000 esperienza**, senza i limiti dell'esperienza dei mostri (dalla 0.11.6).", "",
      "## Vendere", "",
      "- **Si vendono:** materiali dei mostri, risorse, gioielli e oggetti delle spedizioni, [gemme](../gemme/index.md) e [talismani](../talismani/index.md). Il prezzo è nella pagina di ogni [oggetto](../oggetti/index.md).",
      "- **Non si vendono:** armi e armature (ma si [riciclano](#riciclare-armi-e-armature)), ticket, Box di gilda e consumabili.",
      f"- **Prezzo massimo:** nessun oggetto si vende a più di **{num(max(list(VENDI.values()) + list(VENDI_GEMMA.values()) + list(VENDI_AMU.values())))} zenny**.",
      "- Gemme e talismani **non si vendono mentre sono equipaggiati o incastonati**.", "",
      "## Riciclare armi e armature", "",
      "Il bottone ♻️ **Ricicla** serve per le armi e le armature che non ti servono. Scegli **Armi** o **Armature**, poi il pezzo: la scheda mostra cosa *Ti torna*, e **Ricicla 1** lo ricicla.", "",
      "- Ti torna il **75%** dei materiali e degli zenny che il pezzo è costato al Fabbro, **compresi i gradi da cui l'hai migliorato** (un grado III conta anche il I e il II), arrotondati per difetto.",
      "- Il pezzo che **indossi** non si ricicla; le altre copie dello stesso pezzo sì.",
      "- Gemme e talismani non si riciclano: si vendono.", "",
      "Esempio: l'**Elmo Giaprey II** è costato il grado I più il passaggio al II; riciclandolo tornano 21 Giaprey: Scaglia, 3 Giaprey: Pelle e 11.625 zenny.", "",
      "## Convertire i ticket", "",
      "Il bottone 🔄 **Converti ticket** cambia gratis, uno per uno, i **vecchi ticket di un solo mostro** (fino alla 0.10.7) nel ticket mostri del loro gruppo "
      "(Teostra, il mostro 55, diventa un [Ticket mostri 41-60](../oggetti/ticket-mostri-41-60.md)). Finché non li converti servono ancora per una missione sul loro mostro."]
write("mercato/index.md", "\n".join(s))

# ---------------------------------------------------------------- villaggio + achievement
import csv
EDIFICI = ["Capo", "Fabbro", "Balista", "Miniera", "Fattoria", "Calderone", "Esca"]
EFFETTI_EDIFICI = {  # dal codice del bot 0.10.8
    "Capo": "Nessun altro edificio può superare il suo livello. Dal livello 1 attiva i **raid** al villaggio; più è alto, più vita ha il mostro del raid (dalla 0.12: 5 volte la vita di base, +10% ogni 2 livelli del Capo).",
    "Fabbro": "Ogni livello aumenta di **3** il danno che ogni difensore fa al mostro del raid (dalla 0.12.2; prima di 1): +30 al livello 10.",
    "Balista": "Livelli da 1 a **5** (dalla 0.12, al posto delle Barriere). Durante un raid colpisce **da sola** il mostro appena compare e poi **ogni 30 minuti**: **4 colpi** (minuti 0, 30, 60 e 90) da **3 × 2^livello** danni: 6, 12, 24, 48, 96 (dalla 0.12.2; nella 0.12 livello × 2^livello ogni ora). I livelli 4 e 5 chiedono anche una gemma rara di mostro.",
    "Miniera": "Consegna ogni **11 mostri meno il suo livello** uccisi dalla Gilda (10 al livello 1, **ogni mostro** al livello 10): a ogni cacciatore registrato (anche se non è presente) **3 minerali o oggetti gacha diversi** a caso tra quelli sbloccati dal suo livello, da **L+3 a L+4** pezzi ciascuno, con L il livello della Miniera (livello 1: 4-5, livello 3: 6-7), più **1-2 gioielli** (vedi sotto). Al livello 0 non consegna niente.",
    "Fattoria": "Consegna ogni **11 mostri meno il suo livello** uccisi dalla Gilda (10 al livello 1, **ogni mostro** al livello 10): a ogni cacciatore registrato (anche se non è presente) **3 oggetti diversi** tra piante, semi e insetti a caso tra quelli sbloccati dal suo livello, da **L+3 a L+4** pezzi ciascuno, con L il livello della Fattoria (livello 1: 4-5, livello 3: 6-7), più **1-2 gioielli** (vedi sotto). Al livello 0 non consegna niente.",
    "Calderone": "Livelli da 1 a **5**. Ogni **15 mostri meno il suo livello** uccisi dalla Gilda (14 al livello 1, 10 al livello 5) consegna a ogni cacciatore **1 materiale di mostro** a caso per livello del Calderone (×1-2 ciascuno; comune 60%, non comune 30%, raro 10%), dei mostri 1-20 al livello 1, 1-40 al 2 e così via. Permette anche di **scambiare materiali** (vedi [Calderone](#scambiare-materiali-al-calderone)) e di **riciclare** e **fondere** i [talismani](../talismani/index.md#al-calderone).",
    "Esca": "Non ha livelli: si costruiscono **esche**, fino a **10 pronte**. Se un raid non viene respinto, il mostro si avventa su un'esca: l'attacco è parato del tutto e l'esca viene distrutta.",
}
req = collections.defaultdict(lambda: collections.defaultdict(list))
for e in edifici:
    if e.get("edificio") in EDIFICI:
        req[e["edificio"]][e["livello_target"]].append(e)


def ogg_link(i, nome):
    """materiale -> pagina dell'oggetto"""
    return olink(i, "../oggetti/", nome)


BREVE_EDIFICI = {
    "Capo": "attiva i raid e decide la vita del loro mostro; nessun edificio lo supera",
    "Fabbro": "più danno ai mostri dei raid",
    "Balista": "colpisce da sola il mostro del raid: 4 colpi, uno ogni 30 minuti",
    "Miniera": "consegna minerali e gioielli a tutti ogni 11 mostri uccisi meno il suo livello",
    "Fattoria": "consegna piante, semi, insetti e gioielli a tutti ogni 11 mostri uccisi meno il suo livello",
    "Calderone": "consegna materiali di mostri ogni 15 mostri uccisi meno il suo livello e permette di scambiarli",
    "Esca": "para un raid perso; fino a 10 esche pronte",
}
RAID_VITA = [3, 6, 10, 15, 20, 25, 30, 40, 55, 70]


GIOIELLI_VILL = [(2, "suiko"), (4, "akito"), (6, "lucedisol"), (8, "scorrisangue"), (10, "lapislazuli")]


def _ogni(base, lv):
    n = max(base - lv, 1)
    return "mostro" if n == 1 else f"{n} mostri"


def _gioielli(lv):
    g = [n for l, n in GIOIELLI_VILL if lv >= l]
    return f"; +1-2 gioielli ({', '.join(g)})" if g else ""


def _raid_vita(lv):
    """0.12 (village.raid_hp): vita del catalogo ×5, +10% ogni 2 livelli del Capo."""
    return math.ceil(round(RAID_VITA[lv - 1] * 5 * (1 + 0.10 * ((lv + 1) // 2)), 6)) if lv <= len(RAID_VITA) else "—"


def valore_edificio(nome, lv):
    return {"Capo": f"vita del mostro dei raid {_raid_vita(lv)}; altri edifici fino al livello {lv}",
            "Fabbro": f"+{3 * lv} danno per colpo nei raid",
            "Balista": f"{3 * 2 ** lv} danni a colpo, 4 colpi per raid",
            "Miniera": f"ogni {_ogni(11, lv)}; {lv + 3}-{lv + 4} pezzi per oggetto{_gioielli(lv)}",
            "Fattoria": f"ogni {_ogni(11, lv)}; {lv + 3}-{lv + 4} pezzi per oggetto{_gioielli(lv)}",
            "Calderone": f"ogni {_ogni(15, lv)}; {lv} material{'e' if lv == 1 else 'i'} a consegna; scambi con i mostri 1-{20 * lv}"}.get(nome, "")


s = ["# Villaggio", "",
     "Il villaggio è della **gilda**: i cacciatori lo fanno crescere **donando materiali**. "
     f"Ci sono **{len(EDIFICI)} edifici**, ognuno dal livello 0 al **10** (il Calderone fino al **5**; l'Esca conta le esche pronte, fino a 10). "
     "Stato e donazioni da `/villaggio` o dal bottone **Villaggio** della bacheca di alma-village. Apri un edificio per i valori e i materiali di ogni livello.", "",
     "## Edifici", "",
     table(["Edificio", "Cosa fa"], [(f"[{n}]({slug(n)}.md)", BREVE_EDIFICI[n]) for n in EDIFICI]), "",
     "## Come si costruisce", "",
     "- Ogni livello chiede **3 materiali**: due dei mostri legati all'edificio e uno di fattoria, miniera o insetti.",
     "- Un solo giocatore può donare al massimo **un terzo circa** di ogni materiale: per ogni livello servono **almeno 3 cacciatori**.",
     "- **Nessun edificio supera il livello del Capo**. Si costruisce **un edificio alla volta**: pronto **2 ore** dopo l'ultima donazione.",
     "- Un edificio costruito **non torna mai al livello 0**: un raid perso lo fa scendere al massimo fino al livello 1.",
     "- L'**Esca** fa eccezione: costo fisso e basso, pronta subito, basta un giocatore, anche durante un'altra costruzione e qualunque sia il livello del Capo.", "",
     "## Consegne di Miniera, Fattoria e Calderone", "",
     "- **Fattoria** e **Miniera** consegnano ogni **11 mostri meno il loro livello** uccisi dalla Gilda (10 al livello 1, **ogni mostro** al livello 10), il **Calderone** ogni **15 meno il suo livello** (10 al livello 5). Se cadono sulla stessa uccisione arrivano in **un'unica consegna** (dalla 0.11.8; prima ogni 11, 22 e 33).",
     "- Fattoria e Miniera danno da **L+3 a L+4** pezzi di ogni oggetto (L = livello dell'edificio) e in più **1-2 gioielli** a caso tra quelli sbloccati: "
     f"{olink(1403, '../oggetti/', 'suiko')} dal livello **2**, {olink(1404, '../oggetti/', 'akito')} dal **4**, {olink(1405, '../oggetti/', 'lucedisol')} dal **6**, "
     f"{olink(1406, '../oggetti/', 'scorrisangue')} dall'**8**, {olink(1407, '../oggetti/', 'lapislazuli')} dal **10**.",
     "- Ogni cacciatore registrato riceve oggetti a caso tra quelli **sbloccati dal suo livello**, anche se non è presente; vanno **da soli nell'inventario**.",
     "- Nella **Cassetta delle lettere** la consegna è una riga sola; il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto.", "",
     "## Mensa ed Elezione", "",
     "Dal menu `/villaggio` la Gilda può far **salire** o **scendere** la caccia di un ciclo, con il **ticket sfida del ciclo in corso** "
     "(I nel ciclo 1, II nei cicli 2-3, III nei 4-5, IV nei 6-7, VI dall'8).", "",
     "- **Mensa**: ogni **5 ticket** donati, dal mostro successivo la caccia passa al **mostro 1 del ciclo sopra**, mai oltre il ciclo del record della Gilda né oltre il 10. "
     "Se la caccia finisce in un ciclo che vuole un altro tipo di ticket, i ticket donati tornano a chi li aveva dati.",
     "- **Elezione**: dal ciclo 2, con **1 ticket** sfida del ciclo indici un voto di **15 minuti** nel canale della caccia: 🟢 per scendere di un ciclo, 🔴 per restare. "
     "Vince la maggioranza; con un pareggio o nessun voto si resta. Se passa, si riparte dal **mostro 1 del ciclo sotto**.",
     "- Il mostro in corso tiene sempre il suo ciclo.", "",
     "## Raid", "",
     "Con il Capo almeno al livello 1, ogni tanto un mostro **attacca il villaggio** nel canale **alma-village**: tra le **7 e le 23** (l'ultimo parte alle 21), da **3 a 6 ore** dopo la fine del raid precedente, "
     "e solo se qualcuno ha attaccato o fatto una ricerca negli ultimi 15 minuti. Se la pausa finisce di notte, il raid parte la mattina, dopo il primo mostro ucciso.", "",
     "- Il bottone **Difendi** dà un colpo a testa per raid: il danno è **1 ogni 25 livelli** (minimo 1, 20 al livello 500) più **3 per livello** del [Fabbro](fabbro.md) (dalla 0.12.2; prima 1 ogni 50 livelli più 1 per livello).",
     "- La vita del mostro è **5 volte** quella di base del [Capo](capo.md), **+10% ogni 2 livelli** del Capo; il raid dura **2 ore** (dalla 0.12; prima 1 ora più 20 minuti per livello delle Barriere, ogni 5-8 ore).",
     "- La [Balista](balista.md) colpisce il mostro da sola appena compare e poi ogni 30 minuti (4 colpi). Il messaggio del raid si aggiorna da solo ogni 5 minuti con il tempo rimasto (dalla 0.12.5); a fine raid mostra la vita finale del mostro (0 se è stato abbattuto) e resta nel canale fino al raid successivo.",
     "- Il bottone **Segnala** (dalla 0.12.1, una volta per raid) chiama i cacciatori a difendere il villaggio.",
     "- Se il mostro non viene sconfitto in tempo: **15%** che se ne vada senza danni; altrimenti, se c'è un'[esca](esca.md) pronta, la distrugge; "
     "altrimenti un edificio a caso di livello 2 o più perde un livello."]
write("villaggio/index.md", "\n".join(s))

for nome in EDIFICI:
    testo = EFFETTI_EDIFICI[nome].replace("(#scambiare-materiali-al-calderone)", "(#scambiare-materiali)")
    p = [f"# {nome}", "", testo, ""]
    if nome == "Esca":
        lst = req[nome][min(req[nome])]
        p += ["## Costo", "", table(["Materiale", "Quantità per esca"], [(ogg_link(e["idOggetto"], e["oggetto"]), num(e["quantita_totale"])) for e in lst])]
    else:
        righe = []
        for lv in sorted(req[nome]):
            lst = req[nome][lv]
            righe.append((lv, valore_edificio(nome, lv),
                          "<br>".join(f"{ogg_link(e['idOggetto'], e['oggetto'])} ×{num(e['quantita_totale'])}" for e in lst), lst[0]["ciclo previsto"]))
        p += ["## Livelli", "", table(["Livello", "Valore", "Materiali da donare (totale della gilda)", "Ciclo indicativo"], righe), "",
              "*Il ciclo indicativo è il ciclo in cui, giocando con regolarità, la gilda ha di solito i materiali per quel livello.*"]
    if nome in ("Fattoria", "Miniera"):
        p += ["", f"Gli oggetti che può consegnare, con il livello del cacciatore da cui escono, sono in [Fattoria e Miniera](../oggetti/fattoria-e-miniera.md#{slug(nome)})."]
    if nome == "Calderone":
        p += ["", "## Scambiare materiali", "",
              "Dal menu `/villaggio` → **Calderone (scambia materiali)** si trasformano **10 materiali di un mostro** in **5 materiali della stessa rarità** "
              "(comune, non comune o raro) **di un altro mostro**. Il materiale che dai può essere di qualunque mostro; quello che ricevi è dei mostri "
              "**1-20** al livello 1 del Calderone, **1-40** al 2, **1-60** al 3, **1-80** al 4 e **1-100** al 5. "
              "Ogni cacciatore può fare **uno scambio ogni 3 ore**."]
    p += ["", "---", "", "[Villaggio](index.md)"]
    write(f"villaggio/{slug(nome)}.md", "\n".join(p))

# --- achievement e trofei
ach = list(csv.DictReader(open("/home/user/achievements_bot.csv", encoding="utf-8")))
tro = list(csv.DictReader(open("/home/user/trofei_bot.csv", encoding="utf-8")))
TRO = {t["id"]: t for t in tro}
CAT_ACH = {"Attacco": "attacchi andati a segno sui mostri", "Critici": "colpi critici inflitti",
           "Ricerca": "ricerche fatte sui mostri", "Bottino": "bottini raccolti",
           "Spedizione": "spedizioni completate", "Uccisioni": "mostri alla cui uccisione hai partecipato",
           "Livello": "livello del cacciatore", "Villaggio": "materiali donati al villaggio",
           "Cicli": "ciclo più alto in cui hai partecipato a un'uccisione"}
ordine = []
for a in ach:
    if a["category"] not in ordine:
        ordine.append(a["category"])
s = ["# Achievement", "",
     f"Ci sono **{len(ach)} achievement** in **{len(ordine)} categorie**, 7 per categoria. "
     "Si sbloccano da soli giocando: ognuno conta una statistica del cacciatore e si sblocca quando raggiungi la soglia, con un annuncio nel canale. "
     f"L'ultimo achievement di ogni categoria assegna anche un **[trofeo](#trofei)**.", "",
     "- Ogni achievement completato diventa un **titolo**, da scegliere con `/titolo`.",
     "- I progressi si vedono con `/obiettivi`, i trofei nella `/tessera_gilda`, le posizioni in `/leaderboard`.", "",
     table(["Categoria", "Cosa conta"], [(f"[{c}](#{slug(c)})", CAT_ACH.get(c, "")) for c in ordine]), ""]
for c in ordine:
    s += [f"## {c}", ""]
    righe = []
    for a in [a for a in ach if a["category"] == c]:
        t = TRO.get(a["trophy_id"]) if a["gives_trophy"] == "1" else None
        righe.append((a["name"], a["description"], f":material-trophy: {t['name']}" if t else ""))
    s += [table(["Achievement", "Come si sblocca", "Trofeo"], righe), ""]
s += ["## Trofei", "",
      "I trofei sono i riconoscimenti più difficili: si ottengono completando l'ultimo achievement di una categoria.", "",
      table(["Trofeo", "Come si ottiene", "Categoria"],
            [(f":material-trophy: {t['name']}", t["description"], t["category"]) for t in sorted(tro, key=lambda t: int(t["sort_order"]))])]
write("achievement/index.md", "\n".join(s))

# ---------------------------------------------------------------- giocatori (profilo del cacciatore)
LIV = sheet("bilancio_player")
MAXLV = max(r["livello"] for r in LIV)
_xp = {r["livello"]: r["xp_totale"] for r in LIV}
_liv_html = ['<table><thead><tr><th>Livello</th><th>PE totali</th><th>PE al livello dopo</th><th>Attacco base</th><th>Vita</th><th>Stamina</th></tr></thead><tbody>']
for r in LIV:
    _dopo = _xp.get(r["livello"] + 1)
    _liv_html.append(f'<tr data-blocco="livello" data-v="{r["livello"]}"><td>{r["livello"]}</td><td>{num(r["xp_totale"])}</td>'
                     f'<td>{num(_dopo - r["xp_totale"]) if _dopo is not None else "—"}</td><td>{num(r["attacco"])}</td><td>{num(r["vita"])}</td><td>{r["stamina"]}</td></tr>')
_liv_html.append("</tbody></table>")

# sblocchi per livello: livello -> categoria -> voci
SBL = collections.defaultdict(lambda: collections.defaultdict(list))
_box_visti = set()
for l in luoghi:
    SBL[l["livello"]]["Spedizione"].append(f"[{l['luogo']}](../spedizioni/{LSLUG[l['luogo']]}.md)")
    if l["id_box"] not in _box_visti:
        _box_visti.add(l["id_box"])
        SBL[l["livello"]]["Box dai mostri della caccia"].append(olink(l["id_box"], "../oggetti/", l["box"]))
for o in VISIBILI:
    if tipo_ogg(o["id"]) in ("pianta", "seme", "insetto") and o["livello"]:
        SBL[o["livello"]]["Fattoria"].append(olink(o["id"], "../oggetti/"))
    if tipo_ogg(o["id"]) == "minerale" and o["livello"]:
        SBL[o["livello"]]["Miniera"].append(olink(o["id"], "../oggetti/"))
for r in list(CONSUMABILI) + list(GIOI_MKT.values()):
    SBL[r[5]]["Mercato"].append(olink(r[0], "../oggetti/", r[1]))
SBL[1]["Mercato"] += ["[ticket mostri](mercato-ticket)", "[Ticket esperienza](../oggetti/ticket-esperienza.md)"]
SBL[1]["Mercato"] = [x.replace("(mercato-ticket)", "(../mercato/index.md#ticket-mostri)") for x in SBL[1]["Mercato"]]
_FN = {"base": "fascia base", "medio": "fascia media", "alto": "fascia alta", "combinata": "combinate", "essenza": "essenza", "essenza II": "essenza II", "essenza III": "essenza III", "maestro": "Maestro e Dio"}
_gem = collections.defaultdict(set)
for g in gemme:
    m = re.search(r"\s([IVX]+)$", g["nome"])
    _gem[g["livello richiesto"]].add(("maestro", "") if g["fascia"] in MG_FASCE else (g["fascia"], m.group(1) if m else ""))
for lv, v in _gem.items():
    SBL[lv]["Gemme"].append(", ".join(f"{gr} {_FN.get(f, f)}" if f not in ("essenza", "essenza II", "essenza III", "maestro") else _FN[f] for f, gr in sorted(v, key=lambda x: list(_FN).index(x[0]) if x[0] in _FN else 9)))
for a in amu_base:
    SBL[a["livello richiesto"]]["Talismani"].append(f"[{a['nome']}](../talismani/index.md#talismani-base) ({a['slot']} slot)")
for lv, rar in ((120, "Raro"), (201, "Epico"), (301, "Leggendario")):
    SBL[lv]["Talismani"].append(f"[casuali {rar}](../talismani/index.md#dai-box-di-gilda) dai Box di gilda (5%, +10% a ogni box senza talismano)")
_CAT_SBL = ["Spedizione", "Box dai mostri della caccia", "Fattoria", "Miniera", "Mercato", "Gemme", "Talismani"]

s = [f"""# Giocatori

Il profilo si apre con `/profilo` (o con il bottone **Profilo** della bacheca di alma-village); con `/profilo utente` vedi quello di un altro cacciatore.
Dal profilo, **Gestisci equipaggiamento** apre il menu per cambiare arma, armatura, talismano e gemme. Livello massimo: **{MAXLV}**.

## Statistiche per livello

Scegli il livello: esperienza, attacco base, vita e stamina senza abilità.

""", selettore("livello", "Livello", [(r["livello"], r["livello"]) for r in LIV]), "\n".join(_liv_html), "",
     "## Sblocchi", "",
     "Cosa si sblocca salendo di livello.", "",
     table(["Livello", "Cosa si sblocca"], [(lv, "<br>".join(f"**{c}:** " + ", ".join(SBL[lv][c]) for c in _CAT_SBL if SBL[lv].get(c))) for lv in sorted(SBL)]), "",
     f"""## Le statistiche del cacciatore

| Statistica | Da cosa dipende |
|---|---|
| **Attacco** | dal livello; in caccia si moltiplica per l'[arma](../armi/index.md) e per le abilità d'attacco |
| **Affinità** | probabilità di colpo critico: affinità dell'arma più abilità come {ab_link(3)} |
| **Critico** | quanto vale un colpo critico: ×1,2 con le armi base, di più con le armi che hanno un critico migliore e con {ab_link(2)}; con affinità negativa non ci sono critici ma *colpi deboli* (×0,8) |
| **Vita** | 100 + 20 × livello, aumentata da {ab_link(46)} |
| **Stamina** | il numero di attacchi per ogni mostro: 3 al livello 1, +1 ai livelli 31, 61 e 91 (6 dal 91; dalla 0.12, prima fino a 20); aumentata da {ab_link(62)} (sempre almeno +1) |
| **Difesa** | la somma della difesa dei pezzi di [armatura](../armature/index.md), aumentata da {ab_link(47)}; si sottrae all'attacco del mostro quando contrattacca |

Ogni attacco costa 1 stamina; il primo attacco con un'arma diversa dalla precedente costa 1 stamina in più.
{ab_link(48)} può non consumarla, {ab_link(80)} può restituirne 1 e {ab_link(81)} la consuma tutta in un solo colpo.

## Esperienza e livelli

- **I colpi non danno esperienza** (dalla 0.11.5): l'esperienza arriva **quando il mostro muore**. Tutti quelli che l'hanno colpito ricevono l'esperienza dell'uccisione (aumentata del 10% nella 0.11.5), la stessa per tutti. Se qualcuno ha rotto la [testa](../guida/03-stati-e-danni.md#parti-del-mostro), il bonus si aggiunge dopo.
- **Livello del mostro:** ogni mostro ha un **livello per l'esperienza**, che sale di **50 livelli per ciclo**: ciclo 1 dal 100 al 150, ciclo 4 dal 250 al 300, ciclo 5 dal 300 al 350, e dal ciclo 8 (mostro 100) è sempre 500. Vale per l'uccisione e la Ricerca:
    - se sei **sopra** il mostro, prendi tutta l'esperienza solo fino al **suo livello**; poi cala, fino al **10%** quando lo superi di **50 livelli** (esempio: un cacciatore al 250 prende tutta l'esperienza dal ciclo 4, uno al 300 dal ciclo 5; al 300 nei cicli 1-3 prende il 10%);
    - se sei molto **sotto** il mostro, prendi al massimo l'esperienza di un mostro adatto al tuo livello.
    - È solo il livello per l'esperienza: vita, attacco, difesa, esperienza e zenny dei mostri non dipendono da questo.
- **Limite dell'uccisione:** ogni uccisione e ogni Ricerca danno **al massimo il 120%** dell'esperienza che serve per il livello successivo, e fanno salire **al massimo di 1 livello**.
- Quale livello serve per ogni mostro e ciclo: vedi [Livelli per ciclo](livelli-per-ciclo.md).
- Il bottone **Ricerca**, al posto dell'attacco, dà l'esperienza dell'uccisione più quella di 2 colpi di stamina (con lo stesso limite).
- {ab_link(54)} aumenta l'esperienza guadagnata. I livelli sono tarati sulla **squadra**: il **250** arriva poco prima del **ciclo 5** e il **500** alla fine del **ciclo 10**; ogni livello costa sempre un po' più del precedente (vedi la tabella sopra).

## Il profilo

| Sezione | Contenuto |
|---|---|
| Titolo | il titolo scelto con `/titolo` (si sbloccano con gli [achievement](../achievement/index.md)) |
| :material-medal: Cacciatore | livello e posizione in classifica, PE attuali e per il livello successivo, zenny, nome del Palico |
| :material-sword-cross: Combattimento | attacco del livello, affinità, critico, vita, stamina e difesa |
| :material-chart-bar: Statistiche | mostri uccisi, ciclo più alto, attacchi, critici, ricerche, sacchi, spedizioni, materiali donati |
| Equipaggiamento | arma, armatura e talismano indossati, con le gemme |
| :material-star-four-points: Abilità attive | tutte le [abilità](../abilita/index.md) con il loro livello |
"""]
write("profilo/index.md", "\n".join(s))

# --- livello giusto per ogni ciclo (foglio esperienza_livelli, calcolato con alma/balance.py)
XPL = sheet("esperienza_livelli")
s = ["# Livelli per ciclo", "",
     "Ogni mostro della caccia ha un **livello per l'esperienza**, che sale di **50 livelli per ciclo** (dalla 0.11.5: il ciclo 4 va dal 250 al 300, il ciclo 5 dal 300 al 350; dal ciclo 8 è sempre 500). "
     "L'esperienza che prendi da un mostro, con l'uccisione e la Ricerca (i colpi non ne danno), "
     "dipende da quanto il tuo livello è vicino al suo:", "",
     "- **Esperienza piena** se il tuo livello è nell'intervallo della tabella.",
     "- Molto **sotto** prendi al massimo l'esperienza di un mostro adatto al tuo livello.",
     "- **Sopra** il livello del mostro l'esperienza cala, fino al **10%** quando lo superi di **50 livelli** (la colonna «10% dal livello»; oltre il 500 non si scende).",
     "- In più ogni uccisione o Ricerca dà al massimo il 120% dell'esperienza del tuo livello e fa salire al massimo di 1 livello.", "",
     "## Riepilogo per ciclo", "",
     "La colonna **Livello previsto** è dove arriva un cacciatore che gioca con la squadra (la tabella dei livelli è tarata così: il 250 poco prima del ciclo 5, il 500 alla fine del ciclo 10).", "",
     table(["Ciclo", "Livello dei mostri", "Livello previsto", "Esperienza piena con tutti i mostri del ciclo", "Esperienza piena con almeno un mostro del ciclo"],
           [(c, f"{min(r['livello_mostro'] for r in g)}–{max(r['livello_mostro'] for r in g)}",
             f"{g[0]['livello_previsto_squadra']}–{g[-1]['livello_previsto_squadra']}",
             (lambda a, b: f"dal {a} al {b}" if a <= b else "—")(max(r["piena_dal_livello"] for r in g), min(r["piena_fino_al_livello"] for r in g)),
             f"dal {min(r['piena_dal_livello'] for r in g)} al {max(r['piena_fino_al_livello'] for r in g)}")
            for c in CICLI for g in [[r for r in XPL if r["ciclo"] == c]]]), "",
     "## Mostro per mostro", "",
     "Scegli il ciclo: per ogni mostro il suo livello e i livelli del cacciatore che prendono tutta la sua esperienza.", "",
     selettore("ciclo", "Ciclo", [(c, f"Ciclo {c}") for c in CICLI])]
for c in CICLI:
    righe = [(r["grado"], f"[{r['mostro']}](../mostri/{MSLUG[r['grado']]}.md)", r["livello_mostro"], r["livello_previsto_squadra"],
              f"{r['piena_dal_livello']}–{r['piena_fino_al_livello']}", r["10%_dal_livello"] or "—", num(r["esperienza_uccisione"]))
             for r in XPL if r["ciclo"] == c]
    s.append(blocco("ciclo", c, f"Ciclo {c}", table(["Grado", "Mostro", "Livello del mostro", "Livello previsto", "Esperienza piena dal livello … al livello",
                                                     "10% dal livello", "Esperienza dell'uccisione"], righe)))
write("profilo/livelli-per-ciclo.md", "\n".join(s))

# --- guida: pagine scritte a mano, aggiunte al menu in ordine di nome file
guida = sorted(f for f in os.listdir(os.path.join(DOCS, "guida")) if f.endswith(".md") and f != "index.md")
def titolo(f):
    for riga in open(os.path.join(DOCS, "guida", f), encoding="utf-8"):
        if riga.startswith("# "):
            return riga[2:].strip().replace('"', "'")
    return f[:-3]
nav_guida = ("  - Guida:\n" + "\n".join(f'      - "{titolo(f)}": guida/{f}' for f in guida) + "\n") if guida else ""
# ---------------------------------------------------------------- pagine di sezione
def riga_guida(f, testo):
    return f"| [{titolo(f)}]({f}) | {testo} |" if f in guida else None


write("guida/index.md", "\n".join(x for x in [
    "# Guida", "",
    "Il manuale del cacciatore: le regole del gioco, dalla prima caccia alla gestione della Gilda. "
    "Se sei nuovo, leggi le pagine nell'ordine.", "",
    "| Pagina | Di cosa parla |", "|---|---|",
    riga_guida("01-come-si-gioca.md", "la Bacheca, la caccia, stamina e vita, fughe, ricompense, missioni"),
    riga_guida("02-comandi.md", "tutti i comandi del bot"),
    "| [Giocatori](../profilo/index.md) | statistiche per livello, sblocchi, esperienza e profilo |",
    riga_guida("03-stati-e-danni.md", "il calcolo dei danni, gli stati del mostro, le parti rotte, il contrattacco"),
    riga_guida("06-gruppi-di-caccia.md", "Gruppi di Caccia, Punti Gilda, Taverna, Guild War e Festival Rosso / Blu"),
    riga_guida("07-dungeon.md", "Dungeon: ticket, lista d'attesa, piani, sacco e talismani"),
    "| [Spedizioni](../spedizioni/index.md) | il Palico, i luoghi e cosa si trova |",
    "| [Villaggio](../villaggio/index.md) | gli edifici della Gilda, la Balista e i raid |",
    "| [Mercato](../mercato/index.md) | cosa si compra e cosa si vende |",
    "| [Achievement](../achievement/index.md) | obiettivi, titoli e trofei |",
    *[riga_guida(f, "") for f in guida if f not in ("01-come-si-gioca.md", "02-comandi.md", "03-stati-e-danni.md", "04-novita.md", "05-domande-frequenti.md", "06-gruppi-di-caccia.md", "07-dungeon.md")],
    riga_guida("05-domande-frequenti.md", "risposte brevi ai dubbi più comuni"),
    "| [Glossario](../glossario/index.md) | i termini del gioco |",
    riga_guida("04-novita.md", "cosa è cambiato nelle ultime versioni"),
] if x is not None))

write("equipaggiamento/index.md", "\n".join([
    "# Equipaggiamento", "",
    "Tutto quello che il cacciatore indossa: un'**arma**, cinque **pezzi di armatura** e un **talismano**. "
    "Pezzi e talismani hanno **slot** dove incastonare le **gemme**; armature, gemme e talismani danno punti nelle **abilità**.", "",
    "| Pagina | Cosa trovi |", "|---|---|",
    f"| [Armi](../armi/index.md) | le {len(classi)} classi, le combo e tutte le {len(armi)} armi con i rami di potenziamento |",
    f"| [Armature](../armature/index.md) | le {len(set_arm)} armature, pezzo per pezzo e tier per tier |",
    f"| [Abilità](../abilita/index.md) | le {len(abil)} abilità, cosa fanno e dove trovarle |",
    f"| [Gemme](../gemme/index.md) | le {len(gemme)} gemme, con materiali e livello richiesto |",
    "| [Talismani](../talismani/index.md) | talismani del Fabbro e dei Box di gilda |", "",
    '!!! tip "Prova prima di costruire"',
    "    Nella [Forgia di Gemma](/forgia/) puoi combinare arma, pezzi, gemme e talismano e vedere abilità e danni prima di spendere materiali.",
]))

# ---------------------------------------------------------------- glossario + tooltip
GLOSSARIO = {  # termine: (definizione, link dalla cartella docs)
    "Affinità": ("probabilità in % che un colpo sia critico; se è negativa è la probabilità di un colpo debole (×0,8)", "guida/03-stati-e-danni.md#come-si-calcola-un-colpo"),
    "Box di gilda": ("scatola con ticket mostri, oggetti delle spedizioni e a volte un talismano; si apre con `/apri box`", "spedizioni/index.md#box-di-gilda"),
    "Caccia": ("il mostro di turno nel canale: tutti lo attaccano insieme finché muore o scappa", "guida/01-come-si-gioca.md"),
    "Ciclo": ("dopo il mostro 100 la caccia passa al ciclo successivo e riparte dal mostro 1, più forte e con bottino migliore (fino al ciclo 10, che poi si ripete)", "mostri/index.md"),
    "Combo": ("la sequenza di colpi propria di ogni classe d'arma, con moltiplicatori ed effetti", "armi/index.md"),
    "Contrattacco": ("il danno che il mostro ti fa dopo ogni tuo attacco", "guida/03-stati-e-danni.md#il-contrattacco"),
    "Critico": ("colpo che fa più danni del normale; la probabilità è l'affinità", "guida/03-stati-e-danni.md#come-si-calcola-un-colpo"),
    "Esca": ("protezione del villaggio: para un raid perso e viene distrutta", "villaggio/esca.md"),
    "Essenza": ("abilità di set: si attiva indossando 2, 3 o 5 pezzi dello stesso set", "abilita/index.md#essenze"),
    "Gemma": ("pietra che dà punti abilità; si incastona negli slot", "gemme/index.md"),
    "Grado": ("la posizione del mostro nella sequenza della caccia, da 1 a 100", "mostri/index.md"),
    "Manichino": ("allenamento (`/dummy`) con lo stesso calcolo dei danni della caccia, senza ricompense", "guida/02-comandi.md"),
    "Palico": ("il tuo compagno felino: va in spedizione a raccogliere materiali", "spedizioni/index.md"),
    "Raid": ("attacco di un mostro al villaggio: va respinto con il bottone Difendi", "villaggio/index.md#raid"),
    "Ramo": ("linea di potenziamento delle armi (Iniziale, Fattoria, Status…)", "armi/index.md"),
    "Rango": ("la fascia di un'armatura, da D (la più bassa) a S", "armature/index.md"),
    "Ricerca": ("bottone che si attiva quando il mostro muore, solo per chi non l'ha attaccato: dà esperienza, zenny e qualche materiale", "guida/01-come-si-gioca.md"),
    "Slot": ("spazio per una gemma su armi, pezzi di armatura e talismani (da 0 a 3)", "gemme/index.md"),
    "Stamina": ("quanti attacchi puoi fare su un mostro (1 per attacco, da 3 a 6: +1 ai livelli 31, 61 e 91); torna piena a ogni nuovo mostro", "profilo/index.md"),
    "Stato": ("effetto sul mostro: veleno, sanguinamento, paralisi, sonno, KO…", "guida/03-stati-e-danni.md#gli-stati-del-mostro"),
    "Talismano": ("accessorio con slot per le gemme; si crea dal Fabbro o si trova nei Box di gilda", "talismani/index.md"),
    "Ticket mostri": ("serve a postare una missione su un mostro a scelta del suo gruppo (1-20, 21-40, 41-60, 61-80, 81-100)", "guida/01-come-si-gioca.md#le-missioni"),
    "Ticket sfida": ("serve per sbloccare i potenziamenti delle armi", "mostri/index.md#ticket"),
    "Tier": ("livello di potenziamento di un pezzo di armatura, da T1 a T5", "armature/index.md"),
    "Zenny": ("la moneta del gioco", "mercato/index.md"),
}
for r in sheet("glossario"):
    t, d = r["termine"], r["significato"]
    if t and t not in GLOSSARIO and t not in ("Set", "Scalino"):
        GLOSSARIO[t] = (re.sub(r" \([^)]*foglio[^)]*\)", "", d).replace(" (celle viola nei livelli)", ""), "abilita/index.md")
s = ["# Glossario", "", "I termini del gioco in ordine alfabetico: clicca un termine per la pagina che lo spiega. Nelle altre pagine, passando il mouse sulle parole sottolineate a puntini compare la definizione breve.", ""]
s.append(table(["Termine", "Significato"],
               [(f"[**{t}**](../{GLOSSARIO[t][1]})", GLOSSARIO[t][0][0].upper() + GLOSSARIO[t][0][1:] + ".") for t in sorted(GLOSSARIO, key=slug)]))
write("glossario/index.md", "\n".join(s))
os.makedirs(os.path.join(OUT, "includes"), exist_ok=True)
TOOLTIP = ["Affinità", "Ciclo", "Stamina", "Essenza", "Lucky", "Unlucky"]
with open(os.path.join(OUT, "includes", "abbreviazioni.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(f"*[{t}]: {re.sub(r'[`*]', '', GLOSSARIO[t][0])}" for t in TOOLTIP if t in GLOSSARIO) + "\n")

# ---------------------------------------------------------------- mkdocs.yml + stile
nav_mostri = "\n".join(
    f"      - Gradi {a}–{min(a + 19, len(MOSTRI))}:\n" + "\n".join(f"          - \"{MOSTRI[g]}\": mostri/{MSLUG[g]}.md" for g in range(a, min(a + 20, len(MOSTRI) + 1)))
    for a in range(1, len(MOSTRI) + 1, 20))
_ord = {"01-come-si-gioca.md": 1, "02-comandi.md": 2, "03-stati-e-danni.md": 4, "04-novita.md": 99}
_altre = [f for f in guida if f not in _ord]
nav_guida = "\n".join(
    ["  - Guida:", "      - guida/index.md",
     *[f'      - "{titolo(f)}": guida/{f}' for f in ("01-come-si-gioca.md", "02-comandi.md") if f in guida],
     "      - Giocatori:", "          - profilo/index.md", "          - Livelli per ciclo: profilo/livelli-per-ciclo.md",
     *[f'      - "{titolo(f)}": guida/{f}' for f in ("03-stati-e-danni.md",) if f in guida],
     "      - Spedizioni:", "          - spedizioni/index.md", *[f'          - "{l["luogo"]}": spedizioni/{LSLUG[l["luogo"]]}.md' for l in luoghi],
     "      - Villaggio:", "          - villaggio/index.md", *[f'          - "{n}": villaggio/{slug(n)}.md' for n in EDIFICI],
     "      - Mercato: mercato/index.md",
     "      - Achievement: achievement/index.md",
     *[f'      - "{titolo(f)}": guida/{f}' for f in _altre],
     "      - Glossario: glossario/index.md",
     *[f'      - "{titolo(f)}": guida/{f}' for f in ("04-novita.md",) if f in guida]]) + "\n"
nav_armi = "\n".join(f"          - \"{classi[c]}\": armi/{CSLUG[c]}.md" for c in sorted(classi))
nav_arm = nav_arm.replace("\n      ", "\n          ").replace("      - Rango", "          - Rango", 1)
nav_ab = nav_ab.replace("\n      ", "\n          ")
nav_ab = "          " + nav_ab.lstrip()
yml = f"""site_name: Codex di Alma
site_description: Codex di Alma, la wiki del bot di caccia per Discord
docs_dir: docs
site_dir: ../wiki
use_directory_urls: true
theme:
  name: material
  language: it
  features:
    - navigation.tabs
    - navigation.tabs.sticky
    - navigation.top
    - navigation.indexes
    - navigation.tracking
    - navigation.footer
    - navigation.path
    - toc.follow
    - search.suggest
    - search.highlight
    - search.share
    - content.tabs.link
    - content.tooltips
  icon:
    logo: material/book-open-page-variant
  font: false
  palette:
    - scheme: slate
      primary: custom
      accent: custom
      toggle:
        icon: material/weather-sunny
        name: Tema chiaro
    - scheme: default
      primary: custom
      accent: custom
      toggle:
        icon: material/weather-night
        name: Tema scuro
plugins:
  - search:
      lang: it
markdown_extensions:
  - abbr
  - admonition
  - pymdownx.details
  - pymdownx.snippets:
      base_path:
        - codex/includes
        - includes
      auto_append:
        - abbreviazioni.md
  - attr_list
  - md_in_html
  - def_list
  - tables
  - toc:
      permalink: true
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
extra:
  homepage: /
extra_css:
  - stile.css
extra_javascript:
  - js/selettore.js
nav:
  - Home: index.md
{nav_guida}  - Mostri:
      - mostri/index.md
{nav_mostri}
  - Equipaggiamento:
      - equipaggiamento/index.md
      - Armi:
          - armi/index.md
{nav_armi}
      - Armature:
          - armature/index.md
{nav_arm}
      - Abilità:
          - abilita/index.md
{nav_ab}
      - Gemme: gemme/index.md
      - Talismani: talismani/index.md
  - Oggetti:
      - oggetti/index.md
      - Drop dei mostri: oggetti/dai-mostri.md
      - Fattoria e Miniera: oggetti/fattoria-e-miniera.md
      - Spedizioni: oggetti/spedizioni.md
      - Gemme: oggetti/gemme.md
  - "Forgia ↗": /forgia/
  - "Homepage ↗": /
"""
# versione di stile e script nell'indirizzo: dopo ogni aggiornamento il browser li riscarica invece di usare quelli in cache
import hashlib
_VER = hashlib.md5(open(__file__, "rb").read()).hexdigest()[:8]
yml = yml.replace("\n  - stile.css\n", f"\n  - stile.css?v={_VER}\n").replace("\n  - js/selettore.js\n", f"\n  - js/selettore.js?v={_VER}\n")
with open(os.path.join(OUT, "mkdocs.yml"), "w", encoding="utf-8") as f:
    f.write(yml)
write("stile.css", """/* tabelle */
.md-typeset table:not([class]) { font-size: .78rem; }
.md-typeset table:not([class]) td { vertical-align: top; }
.md-typeset table:not([class]) tbody tr:nth-child(even) { background: var(--md-default-fg-color--lightest); }
.md-grid { max-width: 1400px; }
/* riquadro informativo (infobox) */
.md-typeset .infobox { float: right; clear: right; width: 17rem; margin: 0 0 1em 1.5em; padding: .4em .8em .2em;
  border: 1px solid var(--md-default-fg-color--lighter); border-radius: .3rem; background: var(--md-code-bg-color); font-size: .75rem; }
.md-typeset .infobox-titolo { margin: .2em 0 .4em; text-align: center; font-weight: 700; font-size: .85rem; color: var(--md-accent-fg-color); }
.md-typeset .infobox table:not([class]) { display: table; width: 100%; margin: 0 0 .4em; font-size: .72rem; box-shadow: none; border: 0; }
.md-typeset .infobox thead { display: none; }
.md-typeset .infobox .md-typeset__scrollwrap, .md-typeset .infobox .md-typeset__table { margin: 0; padding: 0; display: block; }
.md-typeset .infobox table:not([class]) td { padding: .25em .5em; line-height: 1.4; border-top: 1px solid var(--md-default-fg-color--lightest); }
.md-typeset .infobox table:not([class]) td:first-child { font-weight: 600; white-space: nowrap; width: 1%; }
.md-typeset .infobox tbody tr:nth-child(even) { background: none; }
@media screen and (max-width: 44.9375em) { .md-typeset .infobox { float: none; width: auto; margin: 0 0 1em; } }
.md-typeset h2 { clear: right; }
/* menu a tendina (selettore) e blocchi */
.md-typeset .selettore { margin: .6em 0; }
.md-typeset .selettore label { font-weight: 600; }
.md-typeset .selettore select { margin-left: .4em; padding: .25em .5em; font: inherit; font-weight: 400; color: var(--md-default-fg-color);
  background: var(--md-code-bg-color); border: 1px solid var(--md-default-fg-color--lighter); border-radius: .2rem; cursor: pointer; }
.md-typeset .blocco-titolo { font-weight: 700; margin-bottom: .2em; }
.js-sel .md-typeset .blocco-titolo { display: none; }
.md-typeset [hidden] { display: none !important; }
.md-typeset table.livelli { font-size: .78rem; }
/* albero dei potenziamenti delle armi */
.md-typeset .albero-wrap { overflow-x: auto; margin: .8em 0 1.2em; }
.md-typeset svg.albero { display: block; min-width: 640px; max-width: 100%; height: auto; font-family: var(--md-text-font-family); }
.md-typeset svg.albero .nodo { stroke-width: 1.5; fill: #eee8dc; stroke: #8a7a5c; }
.md-typeset svg.albero .nome { font-size: 14px; font-weight: 700; fill: #2a2118; }
.md-typeset svg.albero .sotto { font-size: 11.5px; fill: #4a3f33; }
.md-typeset svg.albero .arco { fill: none; stroke: var(--md-default-fg-color--light); stroke-width: 1.6; }
.md-typeset svg.albero .arco.altro { stroke-dasharray: 5 4; stroke-width: 1.2; opacity: .7; }
.md-typeset svg.albero .punta { fill: var(--md-default-fg-color--light); }
.md-typeset svg.albero .etichetta { font-size: 11px; font-weight: 600; fill: var(--md-default-fg-color--light); }
.md-typeset svg.albero a { cursor: pointer; }
.md-typeset svg.albero a:hover .nodo, .md-typeset svg.albero a.scelto .nodo { stroke: var(--md-accent-fg-color); stroke-width: 3; }
.md-typeset svg.albero .r-fattoria { fill: #e3e1d8; stroke: #7d7a6c; }
.md-typeset svg.albero .r-brutale { fill: #e8d2bd; stroke: #8f5f36; }
.md-typeset svg.albero .r-tuono { fill: #f6e7a4; stroke: #a8871a; }
.md-typeset svg.albero .r-status { fill: #d9ebc4; stroke: #5d8a33; }
.md-typeset svg.albero .r-acqua { fill: #c9def5; stroke: #3b6ea8; }
.md-typeset svg.albero .r-fuoco { fill: #f6c7b6; stroke: #b4472a; }
.md-typeset svg.albero .r-ghiaccio { fill: #d3f0f2; stroke: #3c99a3; }
.md-typeset svg.albero .r-drago { fill: #e0d0ee; stroke: #6d4592; }
.md-typeset svg.albero .r-finale { fill: #f1d9a0; stroke: #8c1f1f; stroke-width: 2.5; }
/* schede della home */
.md-typeset .grid.cards > ul > li { transition: border-color .2s, box-shadow .2s; }
.md-typeset .grid.cards > ul > li:hover { border-color: var(--md-accent-fg-color); }
/* ===== tema: gli stessi colori e caratteri della Forgia e della homepage ===== */
:root { --md-text-font-family: Barlow, system-ui, -apple-system, "Segoe UI", sans-serif; --md-code-font-family: ui-monospace, monospace;
  --alma-titoli: Cinzel, "Trajan Pro", Georgia, serif; }
[data-md-color-scheme="slate"] {
  --md-hue: 30;
  --md-default-bg-color: #15100b; --md-default-fg-color: #f1e6cf;
  --md-default-fg-color--light: #c9b597; --md-default-fg-color--lighter: #4a3926; --md-default-fg-color--lightest: #ffffff0a;
  --md-primary-fg-color: #2a1c0f; --md-primary-fg-color--light: #3a2816; --md-primary-fg-color--dark: #18110b; --md-primary-bg-color: #f5cf7a; --md-primary-bg-color--light: #c9a46a;
  --md-accent-fg-color: #e0a944; --md-accent-fg-color--transparent: #e0a9441a;
  --md-typeset-color: #f1e6cf; --md-typeset-a-color: #e0a944; --md-typeset-mark-color: #e0a94433;
  --md-code-bg-color: #251c13; --md-code-fg-color: #f1e6cf;
  --md-footer-bg-color: #18110b; --md-footer-bg-color--dark: #120d08; --md-footer-fg-color: #b19d80; --md-footer-fg-color--light: #b19d80; --md-footer-fg-color--lighter: #7d6a52;
  --md-shadow-z1: 0 4px 12px #0006; --md-shadow-z2: 0 8px 24px #0008; --md-shadow-z3: 0 12px 30px #000a;
  --md-admonition-bg-color: #1d160f; --md-admonition-fg-color: #f1e6cf;
  --md-typeset-table-color: #4a3926; --md-typeset-table-color--light: #ffffff08;
}
[data-md-color-scheme="default"] {
  --md-default-bg-color: #f6eedc; --md-default-fg-color: #2a2118; --md-default-fg-color--light: #6b5235; --md-default-fg-color--lighter: #c9b597; --md-default-fg-color--lightest: #2a21180d;
  --md-primary-fg-color: #2a1c0f; --md-primary-fg-color--light: #3a2816; --md-primary-fg-color--dark: #18110b; --md-primary-bg-color: #f5cf7a; --md-primary-bg-color--light: #c9a46a;
  --md-accent-fg-color: #b5651d; --md-accent-fg-color--transparent: #b5651d1a;
  --md-typeset-color: #2a2118; --md-typeset-a-color: #9a5416;
  --md-code-bg-color: #efe3c8; --md-code-fg-color: #2a2118;
  --md-footer-bg-color: #2a1c0f; --md-footer-bg-color--dark: #18110b;
}
.md-header { background: linear-gradient(180deg, #2a1c0f, #18110b); border-bottom: 1px solid #4a3926; box-shadow: none; }
.md-tabs { background: #18110b; border-bottom: 1px solid #4a3926; }
.md-header__title, .md-tabs__link { font-family: var(--alma-titoli); letter-spacing: .03em; }
.md-tabs__link--active, .md-tabs__link:hover { color: #f5cf7a; }
.md-header__topic:first-child { font-weight: 700; color: #f5cf7a; }
.md-search__form { background: #ffffff12; border: 1px solid #4a3926; border-radius: 6px; }
.md-typeset h1, .md-typeset h2, .md-typeset h3 { font-family: var(--alma-titoli); letter-spacing: .02em; }
[data-md-color-scheme="slate"] .md-typeset h1 { color: #f5cf7a; font-weight: 700; text-shadow: 0 2px 0 #000; }
[data-md-color-scheme="slate"] .md-typeset h2, [data-md-color-scheme="slate"] .md-typeset h3 { color: #c9a46a; }
[data-md-color-scheme="default"] .md-typeset h1 { color: #6b3f12; font-weight: 700; }
[data-md-color-scheme="default"] .md-typeset h2, [data-md-color-scheme="default"] .md-typeset h3 { color: #7a5226; }
.md-typeset a { text-decoration: none; border-bottom: 1px dotted currentColor; }
.md-typeset a:hover { color: var(--md-accent-fg-color); }
.md-typeset .headerlink, .md-typeset .md-button, .md-typeset .grid.cards a, .md-typeset .albero a { border-bottom: 0; }
.md-nav__link--active, .md-nav__link:hover { color: var(--md-accent-fg-color); }
/* tabelle e riquadri come le schede della Forgia */
.md-typeset table:not([class]) { border: 1px solid var(--md-default-fg-color--lighter); border-radius: 8px; overflow: hidden; }
[data-md-color-scheme="slate"] .md-typeset table:not([class]) { background: linear-gradient(180deg, #251c13, #1f170f); }
[data-md-color-scheme="slate"] .md-typeset table:not([class]) th { background: #2f2418; color: #c9a46a; }
[data-md-color-scheme="default"] .md-typeset table:not([class]) th { background: #ead9b6; color: #6b3f12; }
.md-typeset table:not([class]) td { border-top: 1px solid var(--md-default-fg-color--lighter); }
.md-typeset .infobox { border-color: var(--md-default-fg-color--lighter); border-radius: 10px; }
[data-md-color-scheme="slate"] .md-typeset .infobox { background: linear-gradient(180deg, #251c13, #1f170f); box-shadow: 0 10px 30px #0008, inset 0 1px 0 #ffffff0d; }
.md-typeset .infobox-titolo { font-family: var(--alma-titoli); color: #e0a944; }
[data-md-color-scheme="default"] .md-typeset .infobox-titolo { color: #9a5416; }
[data-md-color-scheme="slate"] .md-typeset .grid.cards > ul > li { background: linear-gradient(180deg, #251c13, #1f170f); border-color: #4a3926; border-radius: 10px; }
""")

write("js/selettore.js", """// menu a tendina del Codex: mostra solo i blocchi (o le righe) col valore scelto.
// Senza JavaScript si vedono tutti. Il valore si può passare nell'indirizzo (?tier=3) e resta finché la scheda è aperta.
(function () {
  document.documentElement.classList.add("js-sel");
  function chiave(k) { return "codex:" + location.pathname + ":" + k; }
  function mostra(s) {
    var k = s.getAttribute("data-sel"), v = s.value;
    document.querySelectorAll('[data-blocco="' + k + '"]').forEach(function (el) { el.hidden = el.getAttribute("data-v") !== v; });
    try { sessionStorage.setItem(chiave(k), v); } catch (e) {}
  }
  function avvia() {
    document.querySelectorAll("select[data-sel]").forEach(function (s) {
      var k = s.getAttribute("data-sel"), v = new URLSearchParams(location.search).get(k);
      if (!v) { try { v = sessionStorage.getItem(chiave(k)); } catch (e) {} }
      if (v && s.querySelector('option[value="' + v + '"]')) s.value = v;
      s.addEventListener("change", function () { mostra(s); segna(k, s.value); });
      mostra(s); segna(k, s.value);
    });
    // link che scelgono un valore (es. i rami nell'albero delle armi): niente ricarica della pagina
    document.querySelectorAll("[data-imposta]").forEach(function (a) {
      a.addEventListener("click", function (e) {
        var k = a.getAttribute("data-imposta"), v = a.getAttribute("data-v"), s = document.querySelector('select[data-sel="' + k + '"]');
        if (!s || !s.querySelector('option[value="' + v + '"]')) return;
        e.preventDefault(); s.value = v; mostra(s); segna(k, v);
        s.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }
  function segna(k, v) {
    document.querySelectorAll('[data-imposta="' + k + '"]').forEach(function (a) { a.classList.toggle("scelto", a.getAttribute("data-v") === v); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", avvia); else avvia();
})();
""")

# ---- Testi senza storia delle patch + tabella "Modifiche" in fondo alle pagine -------------------------------
# Le descrizioni dicono solo come funziona ora: i "(dalla 0.12.5; prima ×1,5)" e simili si tolgono qui, e la storia
# va nella tabella in fondo, presa dalle patch notes del bot (dalla 0.10.1: con la 0.10.0 è ripartito tutto da zero).
import subprocess
_V = r"\*{0,2}0\.\d+(?:[.-]\d+)*\*{0,2}"
_STORICO = re.compile(r"^(prima\b|era\b|invece\b|al posto\b|non più\b|niente più\b|nella\b|fino alla\b|aumentat|ridott|divise così|" + _V + ")", re.I)


def _parte(p):
    con_v = bool(re.search(_V, p))
    p = p.strip()
    p = re.sub(r"^(dalla|dal|dalle)\s+" + _V + r"[,:]?\s*", "", p, flags=re.I)
    p = re.sub(r"^" + _V + r"[,:]?\s*", "", p)
    p = re.sub(r",?\s*\b(dalla|nella)\s+" + _V + r"\b.*$", "", p, flags=re.I)
    p = re.sub(r"^[,;:\s]+", "", p)
    if not p or _STORICO.match(p) or (con_v and re.search(r"\bprima\b", p)) or re.search(r"\b(nella|fino alla)\s+" + _V, p, re.I):
        return ""
    return p


def _paren(m):
    dentro = m.group(1)
    if not (re.search(_V, dentro) or re.match(r"\s*(prima|era|invece di)\b", dentro, re.I)):
        return m.group(0)
    parti = [x for x in (_parte(p) for p in dentro.split(";")) if x]
    return f" ({'; '.join(parti)})" if parti else ""


def pulisci(t):
    """toglie dai testi i riferimenti alle versioni e ai valori di prima"""
    t = re.sub(r"\s?\(([^()]*(?:\([^()]*\)[^()]*)*)\)", _paren, t)
    t = re.sub(r"(^|[.!?]\s+|^\s*[-*]\s+|\|\s*|\*)(?:Dalla|Dal|Nella)\s+" + _V + r",?\s+(\S)",
               lambda m: m.group(1) + m.group(2).upper(), t, flags=re.M)
    t = re.sub(r"(^|[.!?]\s+|^\s*[-*]\s+|\|\s*|\*)(?:dalla|Dalla)\s+" + _V + r"[;:,]\s*(\S)", lambda m: m.group(1) + m.group(2).upper(), t, flags=re.M)
    t = re.sub(r",\s*(?:dalla|dal)\s+" + _V + r",\s*", " ", t)
    t = re.sub(r"([,;:]?\s)(?:dalla|dal|nella)\s+" + _V + r"(?:,\s*|\s+)", r"\1", t)
    t = re.sub(r",\s*dalla\s+" + _V + r"(?=[;.)])", "", t)
    t = re.sub(r"(?<=\S) +([,;.])", r"\1", t)
    return t


def _vkey(v):
    a = [int(x) for x in re.findall(r"\d+", v)]
    return a[:-1] + [0, a[-1]] if "-" in v else a   # 0.12-2 = 0.12 (parte 2), prima della 0.12.1


def _patch_notes():
    repo, ref = os.environ.get("ALMA_BOT", "/home/user/alma-bot"), os.environ.get("REF", "origin/0.12")
    r = subprocess.run(["git", "-C", repo, "ls-tree", "--name-only", f"{ref}:patch_notes"], capture_output=True, text=True)
    if r.returncode:
        return None
    out = []
    # note scritte qui prima che il bot le abbia (es. la 0.13 prima del commit): strumenti/novita/<versione>.md
    loc = os.path.join(os.path.dirname(OUT), "strumenti", "novita")
    bot = {f[:-3] for f in r.stdout.split() if f.endswith(".md")}
    extra = {f[:-3] for f in os.listdir(loc) if f.endswith(".md")} - bot if os.path.isdir(loc) else set()
    for v in sorted(bot | extra, key=_vkey):
        if _vkey(v) <= [0, 10, 0]:
            continue
        t = (open(os.path.join(loc, v + ".md"), encoding="utf-8").read() if v in extra else
             subprocess.run(["git", "-C", repo, "show", f"{ref}:patch_notes/{v}.md"], capture_output=True, text=True).stdout)
        sez = ""
        for l in t.splitlines():
            x = l.strip()
            if m := re.match(r"__(.+?)__$", x) or re.match(r"\*\* *(.+?) *\*\*$", x):
                sez = m.group(1).strip()
            elif x.startswith("* "):
                out.append((re.sub(r"-(\d+)$", r" (parte \1)", v), _vkey(v), sez, x[2:].strip()))
    return out


_ALIAS = {"falcione insetto": "falcione", "doppie lame": "duals (doppie lame)", "duals": "duals (doppie lame)",
          "corno": "corno da caccia", "lancia fucile": "lancia-fucile", "hbg": "balestra pesante", "lbg": "balestra leggera"}
# sezioni delle patch notes -> (cartella delle pagine, pagine a cui va un punto che non nomina nessuna pagina della cartella)
_SEZ = [(r"^armature", "armature", "tutte"), (r"^(armi|danni rifatti|effetti dei rami|stamina e armi)", "armi", ["armi/index.md"]),
        (r"gemme", "oggetti", ["gemme/index.md"]), (r"^(abilità|nuove abilità|status e abilità)", "abilita", ["abilita/index.md"]),
        (r"^(villaggio|raid)", "villaggio", ["villaggio/index.md"]), (r"^(spedizioni|miaosmith)", "spedizioni", ["spedizioni/index.md"]),
        (r"^market", "oggetti", ["mercato/index.md"]),
        (r"^(mostri|materiali dei mostri|parti del mostro|ticket|bottino)", "mostri", ["mostri/index.md"])]
_FAMIGLIE = ("box di gilda", "ticket sfida", "ticket mostri")


def storia_e_pulizia():
    N = _patch_notes()
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "").strip().lower())
    pag, tutte = {}, collections.defaultdict(list)
    cartelle = ("abilita", "armi", "armature", "oggetti", "mostri", "villaggio", "spedizioni")
    for d in cartelle:
        for f in sorted(os.listdir(os.path.join(DOCS, d))):
            if not f.endswith(".md"):
                continue
            rel = f"{d}/{f}"
            if f != "index.md":
                pag.setdefault(norm(open(os.path.join(DOCS, rel), encoding="utf-8").readline()[2:]), rel)
                tutte[d].append(rel)
    lunghi = [(n, p) for n, p in pag.items() if (" " in n or "-" in n) and len(n) >= 8]
    storia = collections.defaultdict(list)
    for i, (nome, k, sez, b) in enumerate(N or []):
        hit = set()
        s = norm(sez); s = _ALIAS.get(s, s)
        if s in pag:
            hit.add(pag[s])
        for bb in re.findall(r"\*\*(.+?)\*\*", b):
            n = norm(bb); n = _ALIAS.get(n, n)
            if n in pag:
                hit.add(pag[n])
            elif n in _FAMIGLIE:
                hit.update(p for t, p in pag.items() if t.startswith(n + " "))
        low = b.lower()
        hit.update(p for n, p in lunghi if re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", low))
        for rx, d, gen in _SEZ:
            if re.search(rx, s) and (not hit if gen == "tutte" else not any(h.startswith(d + "/") for h in hit)):
                hit.update(tutte[d] + [f"{d}/index.md"] if gen == "tutte" else gen)
                break
        for p in hit:
            storia[p].append((tuple(k), -i, nome, b))
    salta = {"index.md", "guida/04-novita.md"}
    for root, _, files in os.walk(DOCS):
        for f in files:
            if not f.endswith(".md"):
                continue
            rel = os.path.relpath(os.path.join(root, f), DOCS)
            if rel in salta or rel.startswith("guida/"):
                continue
            path = os.path.join(DOCS, rel)
            t = open(path, encoding="utf-8").read()
            corpo, sep, coda = t.partition("\n<!-- Pagina generata")
            corpo = pulisci(corpo).rstrip()
            if storia.get(rel):
                righe = sorted(set(storia[rel]), reverse=True)
                corpo += ("\n\n## Modifiche\n\nCome è cambiato nelle versioni del bot (dalla più recente); tutte le note in "
                          f"[Novità]({os.path.relpath('guida/04-novita.md', os.path.dirname(rel))}).\n\n| Versione | Modifica |\n|---|---|\n"
                          + "\n".join(f"| {v} | {html_esc(b).replace('|', '/')} |" for _, _, v, b in righe))
            open(path, "w", encoding="utf-8").write(corpo + ("\n" + sep + coda if sep else "\n"))


html_esc = lambda x: x.replace("<", "&lt;").replace(">", "&gt;")
storia_e_pulizia()


print("ok", len(MOSTRI), "mostri,", len(classi), "classi,", len(luoghi), "luoghi")
