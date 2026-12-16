"""Genera il Codex di Alma (MkDocs Material) dal database RPG_DB_v2.xlsx.
Uscita: /home/user/alma-sito/codex (sorgenti mkdocs). La build in /wiki la fa la GitHub Action del repository.
Le pagine scritte a mano (cartella docs/guida) non vengono toccate.
Regola: nessuna percentuale di drop, solo parole (comune, raro, ...).
"""
import os, re, shutil, unicodedata, collections
import openpyxl

DB = "/home/user/RPG_DB_v2.xlsx"
OUT = "/home/user/alma-sito/codex"
DOCS = os.path.join(OUT, "docs")

wb = openpyxl.load_workbook(DB, read_only=True, data_only=True)


def sheet(name):
    rows = list(wb[name].iter_rows(values_only=True))
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:] if any(v is not None for v in r)]


def slug(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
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

# moltiplicatori di classe (motore del bot 0.11)
CLASSE = {1: (1.3, 2.5, "cariche 1,3 / 1,6 / 2,0; supercarica 2,5 senza critico"),
          2: (1.3, 1.8, "1,3 / 1,6 / 1,8; critico di base ×1,5"),
          3: (1.5, 2.9, "totale per n colpi 1,5 / 2,0 / 2,4 / 2,7 / 2,9"),
          4: (1.4, 2.0, "1,4 / 1,4 / 2,0"), 5: (1.4, 2.2, "note 1,4; recital 2,2"), 6: (1.4, 2.0, "1,4 / 1,4 / 2,0"),
          7: (1.4, 2.4, "+0,05 per ogni attacco già fatto sul mostro (max 20)"), 8: (1.65, 1.65, ""), 9: (1.3, 2.6, "scarica 2,6"),
          10: (1.4, 2.24, "+60% al 3° colpo, +25% dal 4° al 6°"), 11: (1.4, 1.4, "più spari che ignorano la difesa"),
          12: (1.3, 1.3, "+0,1 per ogni stato sul mostro"), 13: (1.15, 1.55, "+0,04 al minuto (max 10)"),
          14: (1.15, 2.5, "da 1,15 (vita piena) a 2,5 (vita 0)"), 15: (1.45, 1.45, "")}

# ---------------------------------------------------------------- pulizia
GENERATE = ["index.md", "stile.css", "spedizioni", "mostri", "armi", "armature", "abilita", "gemme", "talismani",
            "oggetti", "mercato", "villaggio", "achievement", "profilo", "glossario", "equipaggiamento", "guida/index.md"]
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
    card("account-circle", "Profilo e livelli", "profilo/index.md", "Livello, esperienza, vita, stamina, attacco e difesa."),
    card("sword-cross", "Stati e danni", "guida/03-stati-e-danni.md", "Come si calcola un colpo, gli stati del mostro e il contrattacco."),
    card("map-marker-path", "Spedizioni", "spedizioni/index.md", f"Il Palico e i {len(luoghi)} luoghi da esplorare."),
    card("home-group", "Villaggio", "villaggio/index.md", "Gli edifici della Gilda, le esche e i raid."),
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
BOXFREQ = lambda p: "raro" if p >= 4 else "molto raro"
ORD = {"comune": 0, "non comune": 1, "raro": 2, "box": 3}
s = ["# Spedizioni", "",
     "Il tuo **Palico** va in spedizione in un luogo a raccogliere materiali mentre tu cacci. Ogni luogo si sblocca a un livello "
     "e, oltre ai materiali, può dare un **Box di gilda** (che contiene i ticket per postare le missioni, oggetti delle spedizioni e, a volte, un talismano).", "",
     "## Come funziona", "",
     "- Il Palico si manda con `/spedizione` o dal bottone **Spedizione** della Bacheca, e sta via **20 minuti**.",
     "- **Un viaggio alla volta**: prima di ripartire va riscattato il bottino. Puoi richiamarlo durante il viaggio, ma il viaggio va perso.",
     "- Al ritorno il tuo nome compare nella **Cassetta delle lettere** sotto la Bacheca: **Riscatta** (lì o nel menu Spedizione) consegna il bottino.",
     "- Ogni oggetto del luogo viene tirato **uno per uno** con la sua probabilità, quindi da un viaggio tornano più oggetti, in quantità variabili.",
     "- Il Palico **non torna mai senza materiali**: se non ha trovato niente, porta l'oggetto più comune del luogo.",
     "- Quando trova un **Box di gilda**, ne porta **1** (94%), **2** (5%) o **3** (1%).",
     "- **Bonus del livello:** ogni 50 livelli del cacciatore, ogni oggetto trovato è **+2** (livello 150: +6). Conta il livello al momento del ritiro; i Box di gilda non hanno bonus. La scheda del luogo mostra le quantità con il bonus.",
     "- Puoi dare un nome al Palico con `/rinomina`.", "",
     "## Luoghi", "",
     table(["Luogo", "Livello minimo", "Box di gilda"],
           [(f"[{l['luogo']}](#{slug(l['luogo'])})", l["livello"], f"{l['box']} ({pct(l['chance_box_%'])})") for l in luoghi]),
     ""]
for l in luoghi:
    s += [f"## {l['luogo']}", "", f"**Livello minimo:** {l['livello']}", ""]
    righe = []
    for d in sorted([d for d in sped_drop if d["id_luogo"] == l["id"]], key=lambda d: ORD[d["rarità"]]):
        q = f"{d['qta_min']}" if d["qta_min"] == d["qta_max"] else f"{d['qta_min']}–{d['qta_max']}"
        righe.append((d["oggetto"], d["rarità"], pct(d["chance_%"]), q))
    s += [table(["Oggetto", "Rarità", "Probabilità", "Quantità"], righe), ""]
write("spedizioni/index.md", "\n".join(s))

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


TS_PCT = "1% ogni 4 gradi del mostro: 1% dai mostri 1-4, 2% dai mostri 5-8… fino al 25% dal mostro 97"
s = ["# Mostri", "",
     f"Il gioco ha **{len(MOSTRI)} mostri**, in ordine di grado (dal più facile al più difficile). "
     f"Una volta battuti tutti si passa al **ciclo** successivo: gli stessi mostri tornano più forti, "
     f"danno più esperienza e lasciano materiali più rari. I cicli sono **10** (1000 mostri in tutto): dopo il ciclo 10 si ripete il 10. "
     f"Dal **mostro 101** (cioè dal ciclo 2) i mostri hanno vita **×1,21**, difesa **×1,155**. Dalla 0.11.1 la difesa di tutti i mostri della caccia è **−5%** (già compresa nei valori delle schede). L'attacco invece cresce poco a poco lungo tutti i 1000 mostri, da +0% al mostro 1 fino a +15% al mostro 1000; l'esperienza scende poco a poco, da −0% fino a −70% al mostro 1000, ma non cala mai da un mostro al successivo (dal mostro 819 resta ferma). Le tabelle comprendono già tutto. "
     f"Ogni mostro ha un **livello consigliato** (nella sua pagina, per ogni ciclo), che conta anche per l'[esperienza](../profilo/index.md#esperienza-e-livelli). "
     f"La [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione) del Villaggio fanno salire o scendere la caccia di un ciclo.", "",
     "## Rarità dei materiali per ciclo", "",
     "Ogni mostro ha tre materiali: uno comune, uno non comune e uno raro. Quando il mostro muore, per chi l'ha colpito "
     "**ogni materiale si tira a parte**, con la probabilità della tabella.", "",
     "- **Oltre il 100%** il materiale esce sicuro e il resto è la probabilità di avere **2 pezzi in più** "
     "(120% = sicuro + 20% di 2 pezzi in più). Il massimo è **200%**.",
     "- **Quantità di ogni uscita** (dalla 0.11.1): un numero a caso **da 1 al massimo**. Il massimo è 3 pezzi, +1 ogni 100 livelli, "
     "a volte 1-3 in più per fortuna e +2 se il materiale supera il 100% e il tiro riesce, il tutto **moltiplicato per il ciclo**. "
     "L'abilità [Fortuna](../abilita/fortuna.md) aggiunge poi +1/+2 di ogni oggetto.",
     "- [Benedizione](../abilita/benedizione.md): se un materiale non esce, il tiro si ritenta una volta.",
     "- Il sacco abbandonato e la [parte recisa](../guida/03-stati-e-danni.md#parti-del-mostro) danno invece un solo materiale: nei primi cicli quasi sempre il comune, nei cicli alti più spesso il non comune e il raro.", "",
     table(["Ciclo", "Comune", "Non comune", "Raro"],
           [(c, *(pct_mat(x) for x in prob_materiali(c))) for c in range(1, 11)]),
     "",
     "## Ticket sfida", "",
     f"Ogni mostro della caccia sconfitto può dare un ticket sfida a chi l'ha colpito ({TS_PCT}). Quale ticket esce dipende dal ciclo:", ""]
grp = collections.OrderedDict()
for r in ticket_sfida:
    k = (str(r["ciclo_da"]) if r["ciclo_a"] == r["ciclo_da"] else f"{r['ciclo_da']}–{r['ciclo_a']}") if r["ciclo_a"] else f"{r['ciclo_da']} e oltre"
    grp.setdefault(k, []).append(f"{r['ticket']} ({pct(r['quota_%'])})")
s += [table(["Cicli", "Ticket possibili"], [(k, ", ".join(v)) for k, v in grp.items()]), "",
      "## Elenco dei mostri", "",
      table(["Grado", "Mostro", "Livello consigliato (ciclo 1)", "Materiali"],
            [(g, f"[{n}]({MSLUG[g]}.md)", STAT[n][0]["livello_ideale"],
              ", ".join(x[1].split(": ", 1)[-1] for x in sorted(DROP[g], key=lambda x: ORD[x[0]])))
             for g, n in sorted(MOSTRI.items())])]
write("mostri/index.md", "\n".join(s))

for g, n in sorted(MOSTRI.items()):
    st = sorted(STAT[n], key=lambda r: r["ciclo"])
    sets = [f"[{x['nome']}](../armature/{SSLUG[x['id_set']]}.md)" for x in set_arm if x["mostro"] == n]
    mats = sorted(DROP[g], key=lambda x: ORD[x[0]])
    p = [f"# {n}", "",
         infobox(n, [("Grado", f"{g} su {len(MOSTRI)}"),
                     ("Livello consigliato", f"{st[0]['livello_ideale']} (ciclo 1)"),
                     ("Vita al ciclo 1", num(st[0]["vita"])),
                     ("Materiali", "<br>".join(x[1].split(": ", 1)[-1] for x in mats)),
                     ("Ticket", f"[{ticket_di(g)}](../oggetti/gioielli-box-ticket.md#ticket-mostri)"),
                     ("Armatura", "<br>".join(sets))]),
         f"Il **{n}** è il mostro di **grado {g}** su {len(MOSTRI)} della caccia. Al primo ciclo è adatto a cacciatori "
         f"intorno al livello {st[0]['livello_ideale']}; a ogni ciclo vita, difesa e attacco crescono (vedi [statistiche](#statistiche-per-ciclo))."]
    p += ["", "## Materiali", ""]
    p.append(table(["Materiale", "Rarità"], [(x[1], x[0]) for x in sorted(DROP[g], key=lambda x: ORD[x[0]])]))
    # armi
    usi = collections.defaultdict(set)
    for _, _, oid in DROP[g]:
        for c, ramo in USO_ARMI.get(oid, ()):
            usi[ramo].add(c)
    if usi:
        p += ["", "## Armi che usano i suoi materiali", ""]
        for ramo, cs in sorted(usi.items()):
            p.append(f"- **Ramo {ramo}:** " + ", ".join(f"[{classi[c]}](../armi/{CSLUG[c]}.md#{slug(ramo)})" for c in sorted(cs)))
    if sets:
        p += ["", "## Armature", "", ", ".join(sets)]
    p += ["", "## Statistiche per ciclo", "",
          table(["Ciclo", "Vita", "Difesa", "Attacco", "Esperienza", "Zenny", "Livello consigliato"],
                [(r["ciclo"], num(r["vita"]), num(r["difesa"]), num(r["attacco"]), num(r["xp"]), num(r["zenny"]), r["livello_ideale"]) for r in st])]
    prev = f"[← {MOSTRI[g-1]}]({MSLUG[g-1]}.md)" if g > 1 else ""
    nxt = f"[{MOSTRI[g+1]} →]({MSLUG[g+1]}.md)" if g < len(MOSTRI) else ""
    p += ["", "## Vedi anche", "", "- [Elenco dei mostri](index.md) e [rarità dei materiali per ciclo](index.md#rarita-dei-materiali-per-ciclo)",
          "- [Materiali dei mostri](../oggetti/materiali-mostri.md): prezzi di vendita e a cosa servono",
          "", "---", "", f"{prev}{' · ' if prev and nxt else ''}{nxt}"]
    write(f"mostri/{MSLUG[g]}.md", "\n".join(p))

# ---------------------------------------------------------------- armi
DESC_CLASSE = {
    1: "Colpi lenti e potenti: le cariche crescono, e i critici fanno arrivare prima la carica più forte.",
    2: "Combo di tre colpi sempre più forti con oli che applicano stati; i critici fanno più danni che con le altre armi.",
    3: "Catene di colpi multipli che fanno sanguinare ed esplodere il mostro.",
    4: "Combo di colpi sempre più forti che mandano il mostro KO.",
    5: "Due note e poi un recital: il recital è il colpo più forte e dà un buff a tutta la squadra (attacco, critico o difesa secondo le note).",
    6: "Perfora la difesa del mostro e ne riduce i colpi.",
    7: "Più attacchi metti a segno sul mostro, più fai danni.",
    8: "Danno costante e alto a ogni colpo, con gli estratti che potenziano attacco, difesa e critico.",
    9: "Carica scudo e lama e poi scarica; un critico sulla scarica la trasforma in ascia.",
    10: "Applica una fiala, poi si trasforma in spada: il terzo colpo è molto forte e i successivi restano potenziati.",
    11: "Oltre ai colpi normali spara colpi che ignorano la difesa del mostro.",
    12: "Proiettili con stati a caso; più stati ha il mostro, più fa danni.",
    13: "Più dura la caccia, più diventa forte.",
    14: "Più il mostro ha poca vita, più fa danni; schiva i contrattacchi e carica fiale di stato.",
    15: "Ryuki che abbassa la difesa e lo fa esplodere al quinto colpo.",
}

def ramo_base(v):
    """'Iniziale III' -> 'Iniziale'"""
    if not v:
        return "—"
    return re.sub(r"\s+[IVX]+$", "", str(v))

s = ["# Armi", "",
     f"Ci sono **{len(classi)} classi d'arma**. Ogni classe ha **{len(rami)} rami** di potenziamento, e ogni ramo ha **6 versioni** (da I a VI).", "",
     "## Come si calcola il danno", "",
     "Il danno di un colpo dipende dal tuo **attacco** (che cresce con il livello e con le abilità), dall'**attacco dell'arma** "
     "e da come la usi: ogni classe ha la sua combo. Dal danno si toglie la **difesa del mostro**.", "",
     "Un colpo può essere **critico**: la probabilità è l'**affinità** dell'arma più quella delle abilità, "
     "e il danno critico cresce con il valore *critico* dell'arma e con le abilità.", "",
     "!!! tip \"Prova i numeri\"", "    Nella [Forgia di Gemma](/forgia/) scegli arma, armatura e livello e vedi il danno esatto.", "",
     "## Le classi", "",
     table(["Classe", "Come funziona"], [(f"[{classi[c]}]({CSLUG[c]}.md)", DESC_CLASSE[c]) for c in sorted(classi)]),
     "",
     "## I rami", "",
     "Tutte le classi hanno gli stessi rami. Si parte dal ramo Iniziale e, arrivati a una certa versione, si può passare a un ramo nuovo: "
     "dall'Iniziale VI si va a Status e Drago, dalla Fattoria VI a Tuono (Fulmine) e Acqua (Marea), dal Brutale VI a Fuoco (Fiamma) e Ghiaccio (Gelo); "
     "il ramo Finale (Fatalis) si crea da un **qualunque VI elementale** (Fulmine, Marea, Fiamma, Gelo o Drago). "
     "La prima versione di un ramo elementale chiede 3 materiali di mostri diversi di quell'elemento ed è almeno il 5% più forte del VI da cui parte.", "",
     table(["Ramo", "Nome nell'arma", "Caratteristica", "Status", "Si sblocca da", "Mostri"],
           [(r["ramo"], r["nome nell'arma"], r["caratteristica"],
             " / ".join(x + "%" for x in str(r["status % I-VI"]).split("/")) if r["status % I-VI"] else "—",
             ramo_base(r["parte da"]), r["mostri"]) for r in rami]),
     "",
     "## Le voci di un'arma", "",
     "| Voce | Significato |", "|---|---|",
     "| Attacco | quanto l'arma aumenta il tuo attacco (la prima arma non lo aumenta) |",
     "| Affinità | probabilità di critico in più (può essere negativa) |",
     "| Critico | danno in più dei colpi critici |",
     "| Slot | quante gemme si possono incastonare |",
     "| Status | probabilità di paralizzare o addormentare il mostro a ogni attacco (a ogni colpo con le Doppie lame); solo ramo Status, che avvelena sempre al primo colpo |",
     "| Deriva da | l'arma da potenziare per ottenerla |"]
write("armi/index.md", "\n".join(s))

# combo delle armi (dal codice del bot 0.11: alma/combos.py, alma/combat.py e alma/status.py). I moltiplicatori si applicano
# sopra l'attacco del livello × l'attacco dell'arma. La combo è per giocatore e per classe d'arma, e finisce col mostro.
COMBO = {
 1: """Lo Spadone carica i colpi: **carica 1 → 2 → 3**, poi si ricomincia.

| Colpo | Danno |
|---|---|
| Carica 1 | ×1,3 |
| Carica 2 | ×1,6 |
| Carica 3 | ×2,0 |
| Supercarica | ×2,5 (non può essere critico) |

- **Critico sulla carica 1 o 2**: il prossimo colpo è subito una carica 3.
- **Critico sulla carica 3**: il prossimo colpo è una **supercarica**, poi si torna alla carica 1.
- Senza critici il giro è sempre 1 → 2 → 3.
- [Carica su](../abilita/carica-su.md) fa ×1,1 su ogni carica; [Concentrazione](../abilita/concentrazione.md) dà +10/+20 di affinità sulle cariche 1-3.""",
 2: """Giro di **3 colpi** sempre più forti, con gli **oli**.

| Colpo | Danno |
|---|---|
| 1 | ×1,3 |
| 2 | ×1,6 |
| 3 | ×1,8 |

- A ogni colpo 1 del giro la Spada e scudo prende un **olio nuovo** a caso (diverso dal precedente) tra **fatica, paralisi, sonno, esplosione e veleno**, e **ogni colpo** prova ad applicarlo (vedi [stati](../guida/03-stati-e-danni.md)).
- **Critico**: vale ×1,5 di base invece di ×1,2 e applica anche un **secondo olio** a caso.""",
 3: """Ogni attacco è una **catena da 1 a 5 colpi**; ogni colpo tira il critico per conto suo.

| Colpi nell'attacco | Danno totale dell'attacco |
|---|---|
| 1 | ×1,5 |
| 2 | ×2,0 |
| 3 | ×2,4 |
| 4 | ×2,7 |
| 5 | ×2,9 |

- **Prossimo attacco**: 30% di probabilità di un colpo in più (+10% se l'attacco ha fatto almeno un critico); se no si torna a 1 colpo.
- Ogni colpo ha il 25% di aggiungere 1 stack di **sanguinamento** e il 25% di un colpo d'**esplosione**.
- Con le Doppie lame del ramo **Status** la probabilità di paralisi o sonno si tira **per ogni colpo** dell'attacco (3 colpi = 3 tiri); il veleno al primo colpo resta sicuro.
- La difesa del mostro si toglie una volta sola da tutto l'attacco.
- [Concentrazione](../abilita/concentrazione.md) +10%/+20% alla probabilità di allungare la catena.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) l'attacco è sempre di 1 colpo.""",
 4: """Giro di **3 colpi** che mandano il mostro **KO**.

| Colpo | Danno | KO |
|---|---|---|
| 1 | ×1,4 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 2 | ×1,4 | 15% di probabilità; se va a segno, +1 minuto prima della fuga |
| 3 | ×2,0 | sempre |

- **Critico**: manda il mostro KO.
- Il KO vale la **soglia di tolleranza**: dopo il primo, il mostro resiste ai colpi da KO finché non ne riceve 3, poi 6, 12… (vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro del Ko](../abilita/maestro-del-ko.md) +15% di probabilità di KO, [Concentrazione](../abilita/concentrazione.md) +10/+20 di affinità, [Carica su](../abilita/carica-su.md) ×1,1 su ogni colpo.""",
 5: """**Due note e poi un recital**, che dà un bonus a tutta la squadra.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,4 | nota a caso: rossa, blu o bianca |
| 2 | ×1,4 | seconda nota a caso |
| 3 – recital | ×2,2 | bonus per tutta la squadra fino alla fine del mostro |

| Note | Bonus di squadra |
|---|---|
| due rosse | attacco +15% |
| due blu | affinità +15 |
| rossa e bianca | attacco +10% |
| blu e bianca | affinità +10 |
| rossa e blu | attacco +10% e affinità +10 |
| due bianche | difesa +10% |

- L'ordine delle note non conta.
- I bonus **non si sommano**: per ogni tipo (attacco, affinità, difesa) resta il più forte fino alla fine del mostro; tipi diversi convivono.
- **Critico**: manda il mostro KO (con la soglia di tolleranza, vedi [stati](../guida/03-stati-e-danni.md)).
- [Maestro d'orchestra](../abilita/maestro-d-orchestra.md) raddoppia i bonus (+20%, o +30% con due note uguali); con [Maestro del Ko](../abilita/maestro-del-ko.md) anche il recital manda il mostro KO.
- [Incoraggiare](../abilita/incoraggiare.md) aumenta il danno del Corno quando un bonus è attivo.""",
 6: """Giro di **3 colpi** che passano la difesa del mostro.

| Colpo | Danno | Difesa del mostro |
|---|---|---|
| 1 | ×1,4 | conta al 20% |
| 2 | ×1,4 | conta al 70% |
| 3 – carica potenziata | ×2,0 | conta al 70% |

- **Sorpresa**: il primo colpo in assoluto che il mostro riceve fa +30% di danno (non cambia la difesa).
- **Critico**: ignora un altro 30% della difesa che resta.
- La difesa del mostro non scende mai sotto zero: con [Attacco perforante](../abilita/attacco-perforante.md) al livello 3 o più il 1° colpo può ignorarla del tutto.
- Finché usi la Lancia, i contrattacchi del mostro fanno il 7% di danni in meno.""",
 7: """Ogni colpo vale **×1,4, più 0,05 per ogni attacco** che hai già fatto con la Spada lunga su quel mostro, fino a 20 attacchi (×2,4).

- **Critico**: conta come **2 attacchi**.
- Contro un mostro KO: un altro +10%.""",
 8: """Il Falcione raccoglie **estratti**: ogni colpo vale **×1,65**.

- A ogni attacco ottieni un estratto, che dura 5 attacchi. Un estratto che **non hai** è **5 volte** più probabile di uno già attivo: con un estratto attivo, riprendere lo stesso capita 1 volta su 11; senza estratti, ogni colore è 1 su 3.

| Estratto | Effetto |
|---|---|
| rosso | attacco +10% |
| giallo | difesa +10% contro i contrattacchi |
| bianco | affinità +10 |

- **Tutti e tre insieme**: diventano +15% ciascuno e durano 10 attacchi, e finché durano non arrivano estratti nuovi; in più, a ogni attacco, 33% di probabilità di un **estratto verde** che cura il **5%** della vita massima.
- **Critico**: avvelena il mostro (uno stack di veleno in più).""",
 9: """Giro di **3 colpi**: carica lo scudo, carica la lama, scarica.

| Colpo | Danno | Effetto |
|---|---|---|
| 1 | ×1,3 | **scudo carico**: difesa +10% |
| 2 | ×1,3 | **lama carica**: da qui +5% a tutti i colpi |
| 3 – scarica | ×2,6 | |

- **Critico sulla scarica**: la lama diventa un'**ascia caricata** per 3 colpi, ognuno ×1,8 con 3-5 fiale (+2% ciascuna); il 3° colpo dell'ascia fa +15%. Poi lama e scudo si scaricano e si riparte dal colpo 1.
- [Carica su](../abilita/carica-su.md) +0,25 alla scarica; [Cartucciera](../abilita/cartucciera.md) +0,25/+0,5 alla scarica.""",
 10: """Giro di **6 colpi**, ognuno ×1,4: applica una fiala, poi si trasforma in spada.

| Colpo | Effetto |
|---|---|
| 1 | **fiala** a caso: esplosione, paralisi, fatica o veleno, applicata al mostro |
| 2 | carica la spada |
| 3 – trasformazione | +60% |
| 4, 5, 6 | +25% |

- **Critico**: riapplica la fiala del giro.
- [Carica su](../abilita/carica-su.md) +20% alla trasformazione.""",
 11: """Ogni colpo vale **×1,4** e può **sparare**; giro di 6 colpi.

- A ogni attacco, 50% di probabilità di uno **sparo**: +30% del colpo, ignora la difesa e aggiunge 1 stack di **sanguinamento**.
- Al colpo 4 piazza l'**esplosivo** sul mostro: dal colpo 4 al 6 gli spari possibili sono 2 per attacco.
- **Critico**: spara sempre almeno una volta e mette a segno un colpo d'**esplosione**.
- [Artiglieria](../abilita/artiglieria.md) potenzia gli spari, [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità di sparare.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) non spara.""",
 12: """Ogni colpo vale **×1,3**, più **+0,1 per ogni stato** attivo sul mostro.

- A ogni attacco, 50% di probabilità di un **proiettile speciale** a caso tra paralisi, sonno, fatica, sanguinamento, veleno ed esplosione.
- **Critico**: applica **2 stati** a caso.
- [Cartucciera](../abilita/cartucciera.md) +10%/+20% di probabilità del proiettile.""",
 13: """Diventa più forte più dura la caccia.

- Danno ×1,15, più +0,04 per ogni minuto da quando il mostro è comparso, fino a 10 minuti (×1,55).
- 10% di probabilità di un **colpo potenziato** che fa danno doppio.
- **Critico**: della difesa del mostro conta solo il **60%**.
- [Balistica](../abilita/balistica.md) conta 1,5/3 minuti in più; [Artiglieria](../abilita/artiglieria.md) e [Cartucciera](../abilita/cartucciera.md) aumentano il danno.
- Con [Tutto per tutto](../abilita/tutto-per-tutto.md) niente colpo potenziato.""",
 14: """Più **forte quando il mostro ha poca vita**, e schiva i contrattacchi.

- Danno da ×1,15 (mostro a vita piena) a ×2,5 (mostro quasi morto), in proporzione alla vita che gli manca.
- Finché usi l'Arco, 30% di probabilità di **schivare** il contrattacco. Dopo una schivata (anche con [Evasione](../abilita/evasione.md)) il colpo successivo fa **×1,3**.
- A ogni colpo, 10% di probabilità di **caricare una fiala** per il colpo dopo: esplosione, paralisi, fatica, sonno o veleno.
- **Critico**: carica sempre una fiala (se non ce n'è già una).
- [Balistica](../abilita/balistica.md) alza il massimo; [Cartucciera](../abilita/cartucciera.md) +10%/+20% di danno.""",
 15: """Giro di **5 colpi**, ognuno ×1,45, con il **ryuki**.

| Colpo | Effetto |
|---|---|
| 1 | applica il **ryuki** sul mostro: difesa −10% fino alla fine del mostro |
| 2, 3, 4 | normali |
| 5 | **esplosione del ryuki**: ×2 (il ryuki resta); un altro +10% se sul mostro c'è un'esplosione in carica |

- **Critico**: sanguinamento (+1 stack) e un colpo d'**esplosione**.""",
}

for c in sorted(classi):
    _tipo = {**{k: "da taglio" for k in (1, 2, 3, 6, 7, 9, 10, 11)}, 4: "contundente", 5: "contundente", 15: "da taglio e contundente",
             12: "a distanza", 13: "a distanza", 14: "a distanza"}.get(c, "")
    _mie = [a for a in armi if a["classe"] == c]
    p = [f"# {classi[c]}", "",
         infobox(classi[c], [("Tipo", _tipo), ("Armi", len(_mie)),
                             ("Rami", ", ".join(sorted({a["ramo"] for a in _mie}, key=lambda r: [x["ramo"] for x in rami].index(r) if r in [x["ramo"] for x in rami] else 99))),
                             ("Combo", "[vedi sotto](#combo)")]),
         *([f'!!! note ""\n    Nel bot questa classe si chiama **{classi[c].split(" (")[0]}**: è la stessa cosa delle **{ALIAS_CLASSE[classi[c].split(" (")[0]]}**.', ""] if classi[c].split(" (")[0] in ALIAS_CLASSE else []),
         f"**{classi[c]}** è una delle {len(classi)} classi d'arma. {DESC_CLASSE[c]}", "", "## Combo", "", COMBO[c].strip(), ""]
    mie = [a for a in armi if a["classe"] == c]
    for r in rami:
        lista = sorted([a for a in mie if a["ramo"] == r["ramo"]], key=lambda a: a["versione"])
        if not lista:
            continue
        p += [f"## {r['ramo']}", "", f"*{r['caratteristica'][0].upper()}{r['caratteristica'][1:]}.*" +
              (f" Si sblocca dal ramo {ramo_base(r['parte da'])}." if r["parte da"] else ""), ""]
        righe = []
        for a in lista:
            mats = []
            for k in (1, 2, 3):
                if a.get(f"mat{k}"):
                    mats.append(f"{a[f'mat{k}']} ×{num(a[f'qta{k}'])}")
            da = ARMI_ID.get(a["upgrades_from"])
            stat = f"{num(a['status_%'])}%" if a["status_%"] else "—"
            altre = [ARMI_ID[x]["nome"] for x in EXTRA_DA.get(a["id"], []) if x in ARMI_ID]
            righe.append((a["nome"], piu_pct(a["attack"]), f"{a['affinity']:+d}%" if a["affinity"] else "—",
                          piu_pct(a["crit"]), a["slot"] or "—", stat, "<br>".join(mats), num(a["prezzo"]),
                          "<br>o ".join(([da["nome"]] if da else []) + altre) or "—"))
        p += [table(["Arma", "Attacco", "Affinità", "Critico", "Slot", "Status", "Materiali", "Zenny", "Deriva da"], righe), ""]
    write(f"armi/{CSLUG[c]}.md", "\n".join(p))

# ---------------------------------------------------------------- armature + abilità
TIPI = {1: "Elmo", 2: "Torso", 3: "Guanti", 4: "Cinta", 5: "Stivali"}
RANGHI = ["D", "C", "B", "A", "S"]
TIPOSET = {"grande": "mostro grande", "piccolo": "mostro piccolo", "entry level": "iniziale", "fattoria": "fattoria"}
AB = {a["id"]: a for a in abil}
ABSLUG = {a["id"]: slug(a["nome"]) for a in abil}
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
for g in gemme:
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
     f"Ci sono **{len(set_arm)} armature**. Ognuna ha fino a **5 pezzi**: Elmo, Torso, Guanti, Cinta e Stivali. "
     "Ogni pezzo si potenzia in **5 tier** (da T1 a T5): a ogni tier sale la difesa, crescono i punti abilità e spesso si aprono slot per le gemme.", "",
     "## Come funzionano le abilità", "",
     "- Ogni pezzo dà dei **punti** in una o più abilità. I punti di tutti i pezzi, delle gemme e del talismano si **sommano**.",
     "- Ogni abilità ha un **livello massimo**: i punti oltre il massimo non servono.",
     "- Non serve indossare pezzi dello stesso set: puoi **mischiare** pezzi di armature diverse per avere le abilità che preferisci.",
     "- Alcuni pezzi hanno un'abilità **negativa** (per esempio Pacifico o Maledizione): è il prezzo da pagare per pezzi molto forti.",
     "- Le [abilità combinate](../abilita/index.md#combinata) (come Furia o Lampo) crescono con i tier: **al T1 non ci sono** (al loro posto 2 punti dell'abilità base); "
     "al T2 solo nei set dall'81 al 100, al massimo 1 punto per set; dal T3 un punto anche in quasi tutti gli altri set. "
     "[Attacco forte](../abilita/attacco-forte.md) c'è solo dal T3.", "",
     "## Essenze", "",
     "Alcuni set di mostri iconici hanno un'**essenza**: un'abilità speciale che si attiva indossando più pezzi dello **stesso set**.", "",
     "| Pezzi dello stesso set | Livello dell'essenza |", "|---|---|",
     "| 2 | 1 |", "| 3 o 4 | 2 |", "| 5 | 3 |", "",
     "Per [Anima Rossa](../abilita/anima-rossa.md) e [Anima Blu](../abilita/anima-blu.md) basta **1 pezzo**.", "",
     "Le **gemme essenza** (dal livello 300) contano come pezzi in più, ma solo se l'essenza è già attiva con i pezzi indossati (almeno 2). "
     "Alcune essenze **potenziano** un'abilità normale (+1 / +1 / +2 livelli; Lagiacrus, Glavenus, Zinogre e Seregios +1 / +2 / +2) e le permettono di superare il suo massimo.", "",
     "## Rango", "",
     "Il rango (da D a S) indica quanto è avanzato il mostro da cui viene l'armatura: le armature di rango più alto si costruiscono più avanti nel gioco.", "",
     "!!! tip \"Prova i set\"", "    Nella [Forgia di Gemma](/forgia/) puoi mettere insieme pezzi, gemme e talismano e vedere subito le abilità attive.", ""]
for rg in RANGHI:
    gruppo = sorted([x for x in set_arm if x["rango"] == rg], key=lambda x: (x["grado_mostro"], x["id_set"]))
    if not gruppo:
        continue
    s += [f"## Rango {rg}", ""]
    righe = []
    for x in gruppo:
        tot = abilita_set(x["id_set"])
        abs_ = ", ".join(f"{ab_link(i, '../abilita/')} {v}" for i, v in sorted(tot.items(), key=lambda kv: -kv[1]))
        ess = x["abilità_set (essenza/anima/fattoria)"]
        ess = ab_link(ABNOME[ess], "../abilita/") if ess in ABNOME else "—"
        m = x["mostro"]
        mm = f"[{m}](../mostri/{MSLUG[NOME2G[m]]}.md)" if m in NOME2G else (m or "—")
        righe.append((f"[{x['nome']}]({SSLUG[x['id_set']]}.md)", mm, len(PEZZI_SET[x["id_set"]]), abs_, ess))
    s += [table(["Armatura", "Mostro", "Pezzi", "Abilità (punti al T5, tutti i pezzi)", "Essenza"], righe), ""]
write("armature/index.md", "\n".join(s))

# --- una pagina per set
for x in set_arm:
    xid = x["id_set"]
    m = x["mostro"]
    ess = x["abilità_set (essenza/anima/fattoria)"]
    _pz = sorted(PEZZI_SET[xid], key=lambda z: z["idTipo"])
    _t5 = [max(TIER_P[z["id_pezzo"]], key=lambda t: t["tier"]) for z in _pz if TIER_P[z["id_pezzo"]]]
    p = [f"# {x['nome']}", "",
         infobox(x["nome"], [("Rango", x["rango"]), ("Tipo", TIPOSET.get(x["tipo"], x["tipo"])),
                             ("Mostro", f"[{m}](../mostri/{MSLUG[NOME2G[m]]}.md) (grado {NOME2G[m]})" if m in NOME2G else ""),
                             ("Pezzi", len(_pz)),
                             ("Difesa al T5", num(sum(t["difesa"] or 0 for t in _t5)) if _t5 else ""),
                             ("Slot al T5", sum(t["n_slot"] or 0 for t in _t5) if _t5 else ""),
                             ("Essenza", ab_link(ABNOME[ess]) if ess in ABNOME else "")]),
         f"**{x['nome']}** è un'armatura di **rango {x['rango']}**"
         + (f", fatta con i materiali del [{m}](../mostri/{MSLUG[NOME2G[m]]}.md)" if m in NOME2G else "")
         + ". Ogni pezzo si potenzia dal tier T1 al T5: più difesa, più slot e più punti abilità."]
    if ess in ABNOME:
        a = AB[ABNOME[ess]]
        v = vals(a)
        p += ["", f"!!! abstract \"{ess}\"", f"    Si attiva indossando almeno {a['pezzi_min'] or 2} pezz{'o' if a['pezzi_min'] == 1 else 'i'} di questo set.", ""]
        if v and a["max"] > 1 and "potenzia " not in effetto(a):
            for i, n in zip(range(1, a["max"] + 1), ["2 pezzi", "3-4 pezzi", "5 pezzi"]):
                p.append(f"    - **Livello {i}** ({n}): {lv_testo(a, i)}")
        else:
            p.append(f"    {lv_testo(a, 1)[0].upper()}{lv_testo(a, 1)[1:]}.")
        p.append(f"\n    [Dettagli dell'abilità]({'../abilita/' + ABSLUG[a['id']]}.md)")
    tot = abilita_set(xid)
    if tot:
        p += ["", "**Abilità con tutti i pezzi al T5:** " + ", ".join(f"{ab_link(i)} {v}" for i, v in sorted(tot.items(), key=lambda kv: -kv[1]))]
    for pz in sorted(PEZZI_SET[xid], key=lambda z: z["idTipo"]):
        tl = sorted(TIER_P[pz["id_pezzo"]], key=lambda t: t["tier"])
        p += ["", f"## {pz['nome']}", ""]
        righe = []
        for t in tl:
            ab = [f"{ab_link(t[f'id_ab{k}'])} {t[f'pt{k}']}" for k in (1, 2, 3) if t.get(f"id_ab{k}")]
            if t["id_neg"]:
                ab.append(f"{ab_link(t['id_neg'])} {t['pt_neg']} *(negativa)*")
            mats = [f"{t[f'mat{k}']} ×{num(t[f'qta{k}'])}" for k in range(1, 6) if t.get(f"mat{k}")]
            righe.append((f"T{t['tier']}", num(t["difesa"]), t["n_slot"] or "—", "<br>".join(ab) or "—",
                          "<br>".join(mats), num(t["zenny"])))
        p.append(table(["Tier", "Difesa", "Slot", "Abilità", "Materiali", "Zenny"], righe))
    p += ["", "## Vedi anche", "", "- [Elenco delle armature](index.md)", "- [Forgia di Gemma](/forgia/): prova questo set con arma, gemme e talismano"]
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
s = ["# Abilità", "",
     f"Ci sono **{len(abil)} abilità**. Si ottengono con i pezzi di armatura, le gemme e i talismani: i punti si sommano fino al livello massimo di ogni abilità.", "",
     "| Termine | Significato |", "|---|---|",
     "| Lucky | si tira la probabilità due volte e si tiene il risultato migliore |",
     "| Unlucky | si tira la probabilità due volte e si tiene il risultato peggiore |",
     "| Combinata | abilità che dà livelli di altre abilità; si sommano a quelli che hai già, fino al massimo di ciascuna |",
     "| Essenza | abilità di set: livello 1 con 2 pezzi, livello 2 con 3-4 pezzi, livello 3 con 5 pezzi (Anima Rossa e Anima Blu: basta 1 pezzo) |",
     "| Potenziamento | alcune essenze danno +1 / +1 / +2 livelli (Lagiacrus, Glavenus, Zinogre e Seregios +1 / +2 / +2) a un'abilità normale, anche oltre il suo massimo (fino a max + 2) |", ""]
for cat in CAT_ORD:
    lista = sorted([a for a in abil if a["categoria"] == cat], key=lambda a: a["nome"])
    if not lista:
        continue
    s += [f"## {cat}", "", f"*{CAT_DESC[cat][0].upper()}{CAT_DESC[cat][1:]}.*", ""]
    righe = []
    for a in lista:
        fonti = []
        if FONTE_ARM.get(a["id"]) or NEG_ARM.get(a["id"]):
            fonti.append("armature")
        if ESS_SET.get(a["id"]):
            fonti.append("set")
        if GEMME_AB.get(a["id"]):
            fonti.append("gemme")
        if DA_COMB.get(a["id"]):
            fonti.append("combinate")
        righe.append((f"[{a['nome']}]({ABSLUG[a['id']]}.md)", a["max"], a["armi"], ", ".join(fonti)))
    s += [table(["Abilità", "Livello max", "Armi", "Dove si trova"], righe), ""]
write("abilita/index.md", "\n".join(s))

# --- una pagina per abilità
for a in abil:
    i = a["id"]
    _fonti = [t for t, ok in (("armature", FONTE_ARM.get(i) or ESS_SET.get(i)), ("gemme", GEMME_AB.get(i)), ("abilità combinate", DA_COMB.get(i))) if ok]
    p = [f"# {a['nome']}", "",
         infobox(a["nome"], [("Categoria", f"[{a['categoria']}](index.md#{slug(a['categoria'])})"),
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
    if a["id"] == 81:
        p += ["", "## Esempi e consigli", "",
              "Il colpo vale **(1 + 0,5 × stamina consumata) × il valore dell'abilità**:", "",
              table(["Stamina consumata", "Livello 1 (×0,9)", "Livello 2 (×1)", "Livello 3 (×1,1)"],
                    [(st, *("×" + f"{(1 + 0.5 * st) * v:.2f}".rstrip("0").rstrip(".").replace(".", ",") for v in (0.9, 1, 1.1))) for st in (1, 3, 5, 10, 20)]), "",
              "Con Tutto per tutto ogni attacco usa **tutta la stamina**, che torna piena al mostro successivo: si fa quindi **un solo colpo per mostro**, "
              "ed è sempre il **primo colpo della combo** dell'arma. Conviene un'arma con un primo colpo forte "
              "(vedi le [combo delle armi](../armi/index.md)):", "",
              "- **Arco**: da ×1,15 fino a ×2,5 sul mostro quasi morto;",
              "- **Falcione** ×1,65;",
              "- **Balestra pesante**: da ×1,15 fino a ×1,55 a caccia avanzata;",
              "- **Doppie lame** ×1,5; **Tonfa** ×1,45;",
              "- ×1,4: Lancia (+30% se è il primo colpo sul mostro), Spada lunga, Spadascia, Martello, Lancia-fucile, Corno;",
              "- ×1,3: Spadone, Spada e scudo, Lama caricata, Balestra leggera.", "",
              "Con [Ripresa](ripresa.md) puoi recuperare 1 stamina e fare un secondo colpo, che con 1 stamina vale ×1,35–1,65."]
    p += ["", "## Dove si trova", ""]
    trovato = False
    if ESS_SET.get(i):
        trovato = True
        p += ["**Essenza dei set:** " + ", ".join(f"[{SET_ID[x]['nome']}](../armature/{SSLUG[x]}.md)" for x in ESS_SET[i])
              + (" (basta 1 pezzo)" if AB[i]["pezzi_min"] == 1 else " (2 pezzi = liv 1, 3-4 pezzi = liv 2, 5 pezzi = liv 3)"), ""]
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
            p += ["La gemma essenza conta come un pezzo in più del set, solo se l'essenza è già attiva con i pezzi indossati.", ""]
    if DA_COMB.get(i):
        trovato = True
        righe = [(ab_link(c, ""), ", ".join(f"liv {lv}: +{n}" for lv, n in sorted(d.items()))) for c, d in DA_COMB[i].items()]
        p += ["### Abilità combinate", "", table(["Combinata", "Livelli dati"], righe), ""]
    if not trovato:
        p.append("Al momento non si trova su armature o gemme.")
    p += ["", "## Vedi anche", "", f"- [Tutte le abilità {a['categoria'].lower()}](index.md#{slug(a['categoria'])})",
          "- [Come funzionano i punti abilità](../armature/index.md#come-funzionano-le-abilita)",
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
         ("essenza", "Gemme essenza", "dal livello 300; contano come un pezzo in più del set, solo se l'essenza è già attiva con i pezzi indossati (almeno 2)")]

s = ["# Gemme", "",
     f"Ci sono **{len(gemme)} gemme**. Ogni gemma dà punti in un'abilità e si incastona negli **slot** di armi, pezzi di armatura e talismani.", "",
     "## Come funzionano", "",
     "- Ogni pezzo ha da **0 a 3 slot**. **Qualunque gemma entra in qualunque slot.**",
     "- I punti delle gemme si **sommano** a quelli dell'armatura e del talismano, fino al livello massimo dell'abilità.",
     "- Il **livello richiesto** serve solo per **creare** la gemma al Fabbro: una volta creata, la puoi usare a qualunque livello.",
     "- La gemma **II** si crea potenziando la gemma **I** della stessa abilità, e la **III** potenziando la II (non tutte le abilità hanno la III).",
     "- Le gemme si possono **vendere** al mercato, ma non mentre sono incastonate.", "",
     "!!! tip \"Prova le gemme\"", "    Nella [Forgia di Gemma](/forgia/) puoi incastonare le gemme e vedere subito quali abilità si attivano.", "",
     "## Fasce", "",
     table(["Fascia", "Gemme", "Quando"], [(f"[{t}](#{slug(t)})", sum(1 for g in gemme if g["fascia"] == k), d) for k, t, d in FASCE]), ""]
for k, t, d in FASCE:
    lista = sorted([g for g in gemme if g["fascia"] == k], key=lambda g: (g["abilità"], g["punti"]))
    s += [f"## {t}", "", f"*{d[0].upper()}{d[1:]}.*", ""]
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
     "se chi lo apre è almeno al **livello 120**. La rarità dipende dal **livello del cacciatore** che apre il box, non dal box. "
     "La scheda del box nel bot mostra quale rarità puoi trovare.", "",
     table(["Livello del cacciatore", "Contiene un talismano", "Rarità"],
           [("sotto il 120", "—", "—"), ("120-200", "5%", "Raro"), ("201-300", "5%", "Epico"), ("oltre il 300", "5%", "Leggendario")]),
     "",
     "*Per ora nessun box dà talismani Comuni.*", "",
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

# --- oggetti/index.md
s = ["# Oggetti", "",
     "Tutto quello che finisce nella borsa del cacciatore: materiali dei mostri, risorse, gioielli, box, ticket e consumabili. "
     "Per ogni oggetto trovi dove si ottiene, a cosa serve e quanto vale al mercato.", "",
     "| Pagina | Cosa contiene |", "|---|---|",
     "| [Materiali dei mostri](materiali-mostri.md) | i 300 materiali lasciati dai mostri (3 per mostro) |",
     "| [Risorse](risorse.md) | piante, minerali e insetti: dalla Fattoria, dalla Miniera e dalle spedizioni |",
     "| [Gioielli, box e ticket](gioielli-box-ticket.md) | gioielli, Box di gilda, ticket mostro e ticket sfida |",
     "| [Consumabili](consumabili.md) | oggetti da usare durante la caccia, si comprano al mercato |", "",
     "Nella colonna **Serve per** trovi in quante ricette compare l'oggetto (armi, pezzi di armatura, gemme, talismani, edifici del villaggio)."]
write("oggetti/index.md", "\n".join(s))

# --- materiali dei mostri
s = ["# Materiali dei mostri", "",
     "Ogni mostro lascia tre materiali: uno **comune**, uno **non comune** e uno **raro**. "
     "Allo scalco ognuno si tira a parte; nei cicli più alti escono più spesso e anche più volte (vedi [Mostri](../mostri/index.md#rarita-dei-materiali-per-ciclo)).", ""]
righe = []
for g, n in sorted(MOSTRI.items()):
    for rar, nome, oid in sorted(DROP[g], key=lambda x: ORD[x[0]]):
        righe.append((nome, f"[{n}](../mostri/{MSLUG[g]}.md)", rar, uso(oid), vend(oid)))
s += [table(["Materiale", "Mostro", "Rarità", "Serve per", "Vendita"], righe)]
write("oggetti/materiali-mostri.md", "\n".join(s))

# --- risorse
s = ["# Risorse", "",
     "Le risorse si raccolgono nella **Fattoria** e nella **Miniera** del villaggio e durante le **spedizioni**. "
     "La colonna *Dal livello* indica il livello da cui la risorsa diventa disponibile.", ""]
for titolo, rng in CAT_RIS:
    lista = [o for o in oggetti if o["id"] in rng and o["id"] not in GACHA and o["id"] not in CONS_ID]
    s += [f"## {titolo}", "", table(["Risorsa", "Dal livello", "Dove si trova", "Serve per", "Vendita"],
                                    [(o["nome"], o["livello"] or "—", fonte(o), uso(o["id"]), vend(o["id"])) for o in lista]), ""]
semi = [o for o in oggetti if o["id"] in (1051, 1052)]
s += ["## Semi", "", "I semi sono anche [consumabili](consumabili.md): si possono usare in caccia.", "",
      table(["Seme", "Dal livello", "Dove si trova", "Vendita"], [(o["nome"], o["livello"], fonte(o), vend(o["id"])) for o in semi])]
write("oggetti/risorse.md", "\n".join(s))

# --- gioielli, box e ticket
gio = [o for o in oggetti if 1401 <= o["id"] <= 1407]
box = [o for o in oggetti if o["id"] in (1408, 1409, 1410, 1411, 1412, 1418)]
tsf = [o for o in oggetti if 1413 <= o["id"] <= 1417]
s = ["# Gioielli, box e ticket", "",
     "## Gioielli e oggetti rari delle spedizioni", "",
     "I gioielli servono soprattutto per creare **gemme** e **talismani**. Si ottengono anche smontando i [talismani casuali](../talismani/index.md).", "",
     table(["Oggetto", "Dal livello", "Dove si trova", "Serve per", "Vendita"],
           [(o["nome"], o["livello"] or "—", fonte(o) + (f"<br>[Market](../mercato/index.md#gioielli): {num(GIOI_MKT[o['id']][8])} zenny, dal livello {GIOI_MKT[o['id']][5]}" if o["id"] in GIOI_MKT else ""),
             uso(o["id"]), vend(o["id"])) for o in gio]), "",
     "## Box di gilda", "",
     "I Box di gilda si trovano nelle [spedizioni](../spedizioni/index.md). Aprendoli (`/apri box` o il bottone 🎁 **Box di gilda** della Bacheca) si ottengono "
     "**2 ticket mostri** del loro grado (il Box leggendario **3**), **2 oggetti comuni e 1 non comune** a caso tra quelli delle spedizioni dove si trova quel box, "
     "con le loro quantità, e a volte un [talismano casuale](../talismani/index.md#dai-box-di-gilda). I box non si possono vendere.", "",
     "### Dai mostri della caccia", "",
     "Chi colpisce un mostro della caccia che viene ucciso (non dalle missioni) può trovare anche un box. Conta il **tuo livello**, non quello del mostro: "
     "si tira per ogni box che il tuo Palico può già trovare in spedizione, uno per uno. Il box più alto che hai sbloccato esce all'**1%**, quello prima al **2%**, tutti gli altri al **3%**.", "",
     table(["Livello", "Box possibili"], [("1", "bronzo 1%"), ("35", "argento 1%, bronzo 2%"), ("90", "oro 1%, argento 2%, bronzo 3%"),
                                          ("150", "platino 1%, oro 2%, argento e bronzo 3%"), ("180", "diamante 1%, platino 2%, oro, argento e bronzo 3%"),
                                          ("200", "leggendario 1%, diamante 2%, gli altri 3%")]), "",
     "*Il livello è quello che sblocca il luogo di spedizione dove si trova il box.*", "",
     "### Dove si trovano", ""]
righe = []
for o in box:
    m = re.search(r"contiene (\d) (Ticket mostri \d+-\d+)", o["fonte"] or "")
    cont = f"{m.group(1)} {m.group(2)}" if m else "—"
    sp = (o["fonte"] or "").split("Spedizione: ")[-1]
    righe.append((o["nome"], cont, ", ".join(LUOGO_LINK.get(x.strip(), x.strip()) for x in sp.split(","))))
s += [table(["Box", "Contiene", "Spedizioni"], righe), "",
      "## Ticket mostri", "",
      "Un ticket mostri serve a **postare una missione**: fa comparire accanto alla caccia un mostro **a tua scelta** del suo gruppo di 20, così puoi cacciarlo quando vuoi per farmare i suoi materiali "
      "(vedi [Le missioni](../guida/01-come-si-gioca.md#le-missioni)). Si scelgono solo i mostri già raggiunti dalla Gilda, fino al ciclo del suo record.", "",
      "Chi colpisce un mostro della caccia che viene ucciso ha il **10%** di ricevere il ticket del suo grado; gli altri arrivano dai Box di gilda "
      "e dal [Market](../mercato/index.md#ticket-mostri), al massimo 3 al giorno per tipo e solo se ne hai meno di 5.", ""]
righe = []
for i, o in sorted(TICKET_GRADO.items()):
    a, b = map(int, re.search(r"(\d+)-(\d+)", o["nome"]).groups())
    righe.append((o["nome"], f"[{MOSTRI[a]}](../mostri/{MSLUG[a]}.md) … [{MOSTRI[b]}](../mostri/{MSLUG[b]}.md) (mostri {a}-{b})",
                  ", ".join(BOX_DI.get(o["nome"], [])) or "—", num(TICK_MKT[i][8]) + " zenny" if i in TICK_MKT else "—"))
s += [table(["Ticket", "Mostri", "Nei box", "Market"], righe), "",
      "### Vecchi ticket di un solo mostro", "",
      "Fino alla 0.10.7 ogni mostro aveva il suo ticket (es. *Ticket mostro: Teostra*). Non si trovano più, ma chi li ha può ancora usarli per postare una missione sul loro mostro. "
      "Al 🛒 **Market** il bottone 🔄 **Converti ticket** li cambia **gratis**, uno per uno, nel ticket del loro grado: Teostra, il mostro 55, diventa un Ticket mostri 41-60.", "",
      "## Ticket sfida", "",
      f"Ogni mostro della caccia sconfitto può dare un ticket sfida a chi l'ha colpito ({TS_PCT}). Servono a **sbloccare i potenziamenti delle armi** e, quelli del ciclo in corso, per la [Mensa e l'Elezione](../villaggio/index.md#mensa-ed-elezione) del Villaggio. "
      "I ticket di livello più alto escono solo dai cicli più avanzati (vedi [Mostri](../mostri/index.md#ticket-sfida)).", "",
      table(["Ticket", "Da quale ciclo"], [(o["nome"], "dal ciclo " + re.search(r"dal ciclo ([^·]+)", o["fonte"]).group(1).strip()) for o in tsf])]
write("oggetti/gioielli-box-ticket.md", "\n".join(s))

# --- consumabili
LIVP = [1, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500]
s = ["# Consumabili", "",
     "I consumabili si **comprano al mercato** e si usano durante la caccia. Gli effetti valgono solo per chi li usa e "
     "**solo sul mostro in corso**: finiscono quando il mostro muore o scappa. I consumabili non si possono rivendere.", "",
     table(["Oggetto", "Effetto", "Durata", "Dal livello", "Al giorno", "Note"],
           [(r[1], r[2], r[3], r[5], f"max {r[6]}", r[7]) for r in CONSUMABILI]), "",
     "## Prezzi", "",
     "Il prezzo **cresce con il livello del cacciatore**. Prezzi in zenny:", "",
     table(["Oggetto"] + [f"L{l}" for l in LIVP], [(r[1], *[num(r[8 + i]) for i in range(len(LIVP))]) for r in CONSUMABILI if r[8] is not None]), "",
     *[f"La **{r[1]}** ha un prezzo diverso: dipende dal **ciclo della caccia**, non dal livello: "
       "5.000 × (8 × ciclo − 5) zenny (ciclo 1: 15.000, ciclo 2: 55.000, ciclo 3: 95.000)." for r in CONSUMABILI if r[8] is None]]
write("oggetti/consumabili.md", "\n".join(s))

# --- mercato
s = ["# Mercato", "",
     "Al mercato si **comprano** i consumabili, si **vendono** materiali, risorse, gioielli, gemme e talismani, si **riciclano** armi e armature e si **convertono** i vecchi ticket di un solo mostro.", "",
     "## Comprare", "",
     "Si comprano i [consumabili](../oggetti/consumabili.md), i [gioielli](#gioielli) e i [ticket mostri](#ticket-mostri).", "",
     "### Consumabili", "",
     "Il prezzo dipende dal tuo livello e ogni consumabile ha un limite di acquisti al giorno.", "",
     table(["Oggetto", "Effetto", "Dal livello", "Al giorno", "Prezzo a L1", "Prezzo a L100", "Prezzo a L500"],
           [(r[1], r[2], r[5], r[6], *((num(r[8]), num(r[10]), num(r[18])) if r[8] is not None else ("in base al ciclo", "", ""))) for r in CONSUMABILI]), "",
     "### Gioielli", "",
     "I gioielli servono al Fabbro per [gemme](../gemme/index.md) e [talismani](../talismani/index.md). Si trovano anche nelle [spedizioni](../spedizioni/index.md); "
     "al Market hanno un **prezzo fisso**, uguale a ogni livello, e se ne comprano al massimo **15 al giorno per tipo**. Comprati, vanno tra i materiali (non tra gli oggetti della caccia).", "",
     table(["Gioiello", "Serve per", "Dal livello", "Al giorno", "Prezzo"],
           [(r[1], r[2], r[5], r[6], num(r[8]) + " zenny") for r in GIOI_MKT.values()]), "",
     "### Ticket mostri", "",
     "Con i [ticket mostri](../oggetti/gioielli-box-ticket.md#ticket-mostri) si posta una missione su un mostro a scelta del loro gruppo di 20, fino al record della Gilda. "
     "Prezzo fisso, dal livello 1, al massimo **2 al giorno per tipo** e solo se ne hai **meno di 5** (non si supera quota 5).", "",
     table(["Ticket", "Al giorno", "Prezzo"], [(r[1], r[6], num(r[8]) + " zenny") for r in TICK_MKT.values()]), "",
     "### Ticket esperienza", "",
     "Il **Ticket esperienza** costa **200.000 zenny**, se ne compra **uno al giorno** e solo **sotto il livello 120**. "
     "Si usa appena comprato: dà subito **+20.000 esperienza**, senza i limiti dell'esperienza dei mostri (serve a chi è rimasto indietro), "
     "e lo annuncia in chat a tutti.", "",
     "## Vendere", "",
     "- **Si vendono:** materiali dei mostri, risorse, gioielli e oggetti rari, [gemme](../gemme/index.md) e [talismani](../talismani/index.md).",
     "- **Non si vendono:** armi, armature (ma si [riciclano](#riciclare-armi-e-armature)), ticket mostri, ticket sfida, Box di gilda e consumabili.",
     f"- **Prezzo massimo:** nessun oggetto si vende a più di **{num(max(list(VENDI.values()) + list(VENDI_GEMMA.values()) + list(VENDI_AMU.values())))} zenny**.",
     "- Gemme e talismani **non si vendono mentre sono equipaggiati o incastonati**.", "",
     "| Cosa vendi | Dove trovi i prezzi |", "|---|---|",
     "| Materiali dei mostri | [Materiali dei mostri](../oggetti/materiali-mostri.md) |",
     "| Piante, minerali, insetti, semi | [Risorse](../oggetti/risorse.md) |",
     "| Gioielli, Stoffa sinistra, Spazzatura | [Gioielli, box e ticket](../oggetti/gioielli-box-ticket.md) |",
     "| Gemme | [Gemme](../gemme/index.md) (colonna Vendita) |",
     "| Talismani | [Talismani](../talismani/index.md) (colonna Vendita) |", "",
     "## Riciclare armi e armature", "",
     "Il bottone ♻️ **Ricicla** serve per le armi e le armature che non ti servono (per esempio un pezzo fatto due volte per sbaglio). "
     "Scegli **Armi** o **Armature**, poi il pezzo: la scheda mostra cosa *Ti torna*, e **Ricicla 1** lo ricicla.", "",
     "- Ti torna il **75%** dei materiali e degli zenny che il pezzo è costato al Fabbro, **compresi i gradi da cui l'hai migliorato** (un grado III conta anche il I e il II). Ogni materiale e gli zenny sono arrotondati per difetto.",
     "- Il pezzo che **indossi** non si ricicla; le altre copie dello stesso pezzo sì.",
     "- Gemme e talismani non si riciclano: si vendono.", "",
     "Esempio: l'**Elmo Giaprey II** è costato il grado I più il passaggio al II; riciclandolo tornano 21 Giaprey: Scaglia, 3 Giaprey: Pelle e 11.625 zenny. "
     "I costi di ogni pezzo sono nelle pagine delle [armi](../armi/index.md) e delle [armature](../armature/index.md).", "",
     "## Convertire i ticket", "",
     "Il bottone 🔄 **Converti ticket** mostra i **vecchi ticket di un solo mostro** che hai (fino alla 0.10.7) e cosa ricevi. "
     "**Converti tutti** li cambia insieme, gratis e uno per uno, nel [ticket mostri](../oggetti/gioielli-box-ticket.md#ticket-mostri) del loro grado "
     "(Teostra, il mostro 55, diventa un Ticket mostri 41-60). Finché non li converti servono ancora per una missione sul loro mostro."]
write("mercato/index.md", "\n".join(s))

# ---------------------------------------------------------------- villaggio + achievement
import csv
EDIFICI = ["Capo", "Fabbro", "Barriere", "Miniera", "Fattoria", "Calderone", "Esca"]
EFFETTI_EDIFICI = {  # dal codice del bot 0.10.8
    "Capo": "Nessun altro edificio può superare il suo livello. Dal livello 1 attiva i **raid** al villaggio; più è alto, più vita ha il mostro del raid.",
    "Fabbro": "Ogni livello aumenta di 1 il danno che ogni difensore fa al mostro del raid.",
    "Barriere": "Ogni livello allunga il raid di 2 minuti (la base è 1 ora), così c'è più tempo per difendersi.",
    "Miniera": "Ogni **22 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 minerali o oggetti gacha diversi** a caso tra quelli sbloccati dal suo livello: da **L+1 a L+2** pezzi ciascuno, con L il livello della Miniera (livello 1: 2-3, livello 3: 4-5). Al livello 0 non consegna niente.",
    "Fattoria": "Ogni **11 mostri** uccisi dalla Gilda consegna a ogni cacciatore registrato (anche se non è presente) **3 oggetti diversi** tra piante, semi e insetti, a caso tra quelli sbloccati dal suo livello: da **L+1 a L+2** pezzi ciascuno, con L il livello della Fattoria (livello 1: 2-3, livello 3: 4-5). Al livello 0 non consegna niente.",
    "Calderone": "Livelli da 1 a **5**. Ogni **33 mostri** uccisi dalla Gilda consegna a ogni cacciatore **1 materiale di mostro** a caso per livello del Calderone (×1-2 ciascuno; comune 60%, non comune 30%, raro 10%), dei mostri 1-20 al livello 1, 1-40 al 2 e così via. Permette anche di **scambiare materiali**: vedi [Calderone](#scambiare-materiali-al-calderone).",
    "Esca": "Non ha livelli: si costruiscono **esche**, fino a **10 pronte**. Se un raid non viene respinto, il mostro si avventa su un'esca: l'attacco è parato del tutto e l'esca viene distrutta.",
}
req = collections.defaultdict(lambda: collections.defaultdict(list))
for e in edifici:
    if e.get("edificio") in EDIFICI:
        req[e["edificio"]][e["livello_target"]].append(e)


def ogg_link(i, nome):
    """materiale -> pagina dove si trova"""
    if i <= 300:
        for g, lst in DROP.items():
            if any(x[2] == i for x in lst):
                return f"[{nome}](../mostri/{MSLUG[g]}.md)"
    if 1400 <= i < 1500:
        return f"[{nome}](../oggetti/gioielli-box-ticket.md)"
    if 1500 <= i < 1600:
        return f"[{nome}](../oggetti/consumabili.md)"
    return f"[{nome}](../oggetti/risorse.md)"


s = ["# Villaggio", "",
     "Il villaggio è della **gilda**: i cacciatori lo fanno crescere **donando materiali**. "
     f"Ci sono **{len(EDIFICI)} edifici**, ognuno dal livello 0 al **10** (il Calderone fino al **5**; l'Esca invece conta le esche pronte, fino a 10). Stato e donazioni da `/villaggio` o dal bottone **Villaggio** della Bacheca.", "",
     "## Regole", "",
     "- Ogni livello chiede **3 materiali**: due dei mostri legati all'edificio e uno di fattoria, miniera o insetti.",
     "- Un solo giocatore non può donare più di **un terzo circa** di ogni materiale: per ogni livello servono **almeno 3 cacciatori** che donano.",
     "- **Nessun edificio può superare il livello del Capo**: prima si alza il Capo, poi gli altri.",
     "- Quando tutti i materiali sono stati donati, l'edificio è pronto dopo **2 ore**. Si costruisce **un edificio alla volta**.",
     "- Un edificio costruito **non torna mai al livello 0**: un raid perso lo può far scendere al massimo fino al livello 1.",
     "- L'**Esca** fa eccezione: costo fisso e basso, pronta subito, senza limite per giocatore (basta uno), anche mentre un altro edificio è in costruzione e qualunque sia il livello del Capo.",
     "- I materiali richiesti seguono la crescita della gilda: i primi livelli chiedono materiali comuni dei primi cicli, gli ultimi materiali rari dei cicli avanzati.",
     "", "## Consegne di Miniera, Fattoria e Calderone", "",
     "- La **Fattoria** consegna ogni **11** mostri uccisi dalla Gilda, la **Miniera** ogni **22**, il [Calderone](#calderone) ogni **33**. Se cadono sulla stessa uccisione arrivano in **un'unica consegna**.",
     "- Ogni cacciatore registrato riceve **3 oggetti diversi** a caso tra quelli raccolti **sbloccati dal suo livello**, anche se non è presente: da **L+1 a L+2** pezzi ciascuno, dove L è il livello dell'edificio (livello 1: 2-3, livello 2: 3-4, livello 3: 4-5). Al livello 0 l'edificio non consegna niente.",
     "- I materiali vanno **da soli nell'inventario**: non c'è niente da riscattare.",
     "- Nella **Cassetta delle lettere** la consegna è una riga sola (es. «🌾 Fattoria (livello 2) del Villaggio — Consegna 3 minuti fa a 12 cacciatori») e resta finché non arriva la consegna successiva. Il bottone 📦 **La mia consegna** mostra solo a te cosa hai ricevuto.", "",
     "## Scambiare materiali al Calderone", "",
     "Dal menu `/villaggio` → **Calderone (scambia materiali)** il [Calderone](#calderone) trasforma **10 materiali di un mostro** in **5 materiali della stessa rarità** "
     "(comune, non comune o raro) **di un altro mostro**. Il materiale che dai può essere di qualunque mostro; quello che ricevi è dei mostri **1-20** al livello 1 del Calderone, "
     "**1-40** al 2, **1-60** al 3, **1-80** al 4 e **1-100** al 5.", "",
     "Scegli rarità e gruppo del materiale da dare, il materiale, poi il gruppo di mostri e il materiale da avere, e premi **Trasforma (10 → 5)**. "
     "Ogni cacciatore può fare **uno scambio ogni 3 ore**: finché non passano, il bottone è disattivato e il menu dice quando potrai rifarlo.", "",
     "## Mensa ed Elezione", "",
     "Dal menu `/villaggio` la Gilda può far **salire** o **scendere** la caccia di un ciclo. Non sono edifici: non hanno livelli né materiali. "
     "Usano il **ticket sfida del ciclo in corso**: I nel ciclo 1, II nei cicli 2-3, III nei 4-5, IV nei 6-7, V dall'8 (vedi [ticket sfida](../oggetti/gioielli-box-ticket.md#ticket-sfida)).", "",
     "- **Mensa**: ognuno dona quanti ticket vuole. Ogni **5 ticket** donati, dal mostro successivo la caccia passa al **mostro 1 del ciclo sopra** "
     "(dal mostro 50 del ciclo 2 al mostro 1 del ciclo 3), mai oltre il ciclo del record della Gilda né oltre il ciclo 10. "
     "Se la caccia finisce in un ciclo che vuole un altro tipo di ticket, i ticket donati tornano a chi li aveva dati.",
     "- **Elezione**: dal ciclo 2, con **1 ticket** sfida del ciclo indici un voto (uno alla volta). Nel canale della caccia si vota per **15 minuti**: "
     "🟢 per scendere di un ciclo, 🔴 per restare. Vince la maggioranza; con un pareggio o nessun voto si resta. "
     "Se passa, dal mostro successivo si riparte dal **mostro 1 del ciclo sotto**.",
     "- Il mostro in corso tiene sempre il suo ciclo. La pagina **Stato** del Villaggio mostra i ticket donati alla Mensa, il cambio in attesa e l'elezione in corso.", "",
     "## Raid", "",
     "Con il Capo almeno al livello 1, ogni tanto un mostro **attacca il villaggio**: tra le **7 e le 23**, da 5 a 8 ore dopo la fine del raid precedente, "
     "e solo se qualcuno ha attaccato o fatto una ricerca negli ultimi 15 minuti. Se la pausa finisce di notte, il raid parte la mattina, subito dopo il primo mostro ucciso.", "",
     "- Il bottone **Difendi** dà un colpo a testa per raid.",
     "- Il danno di ogni colpo è il tuo livello diviso 50 (minimo 1) più il livello del **Fabbro**.",
     "- La vita del mostro dipende dal livello del **Capo**: " + ", ".join(f"{v} al {i}" for i, v in enumerate([3, 6, 10, 15, 20, 25, 30, 40, 55, 70], 1)) + ".",
     "- Il raid dura **1 ora** più 2 minuti per ogni livello delle **Barriere**.",
     "- Se il mostro non viene sconfitto in tempo:",
     "    1. **15%** di probabilità che se ne vada senza fare danni;",
     "    2. altrimenti, se c'è un'**esca** pronta, para l'attacco e viene distrutta;",
     "    3. altrimenti un edificio a caso tra quelli di livello 2 o più perde un livello (se sono tutti al livello 1, nessun danno).", "",
     "## Edifici", "",
     table(["Edificio", "Cosa fa"], [(f"[{n}](#{slug(n)})", EFFETTI_EDIFICI[n]) for n in EDIFICI]), ""]
for nome in EDIFICI:
    s += [f"## {nome}", ""]
    if nome in EFFETTI_EDIFICI:
        s += [EFFETTI_EDIFICI[nome], ""]
    if nome == "Esca":
        lst = req[nome][min(req[nome])]
        s += ["Ogni esca costa sempre: " + ", ".join(f"{ogg_link(e['idOggetto'], e['oggetto'])} ×{num(e['quantita_totale'])}" for e in lst) + ".", ""]
        continue
    righe = []
    for lv in sorted(req[nome]):
        lst = req[nome][lv]
        righe.append((lv, "<br>".join(f"{ogg_link(e['idOggetto'], e['oggetto'])} ×{num(e['quantita_totale'])}" for e in lst),
                      lst[0]["ciclo previsto"]))
    s += [table(["Livello", "Materiali da donare (totale della gilda)", "Ciclo indicativo"], righe), ""]
s += ["*Il ciclo indicativo è il ciclo in cui, giocando con regolarità, la gilda ha di solito i materiali per quel livello.*"]
write("villaggio/index.md", "\n".join(s))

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

# ---------------------------------------------------------------- profilo del cacciatore
LIV = sheet("bilancio_player")
MAXLV = max(r["livello"] for r in LIV)
def riga_liv(r):
    return (r["livello"], num(r["xp_totale"]), num(r["attacco"]), num(r["vita"]), r["stamina"])
TAPPE = [1, 2, 3, 5, 10, 20, 30, 40, 50, 75, 100, 150, 200, 250, 300, 350, 400, 450, 500]
TESTA_LIV = ["Livello", "PE totali", "Attacco base", "Vita", "Stamina"]
s = [f"""# Profilo del cacciatore

Il profilo si apre con `/profilo` (o con il bottone **Profilo** della Bacheca della Gilda); con `/profilo utente` vedi quello di un altro cacciatore.
Dal profilo, il bottone **Gestisci equipaggiamento** apre il menu per cambiare arma, armatura, talismano e gemme.

## Cosa mostra

| Sezione | Contenuto |
|---|---|
| Titolo | il titolo scelto con `/titolo` (si sbloccano con gli [achievement](../achievement/index.md)) |
| :material-medal: Cacciatore | livello e posizione in classifica, punti esperienza (PE) attuali e quelli per il livello successivo, zenny, nome del Palico |
| :material-sword-cross: Combattimento | attacco del livello, affinità, moltiplicatore del critico, vita, stamina e difesa |
| :material-chart-bar: Statistiche | mostri uccisi, ciclo più alto raggiunto, attacchi, critici, ricerche, sacchi saccheggiati, spedizioni, materiali donati al villaggio |
| Equipaggiamento | arma, armatura e talismano indossati, con le gemme incastonate |
| :material-star-four-points: Abilità attive | tutte le [abilità](../abilita/index.md) con il loro livello, sommando armatura, gemme, talismano e arma |

## Le statistiche del cacciatore

| Statistica | Da cosa dipende |
|---|---|
| **Attacco** | dal livello (vedi la [tabella dei livelli](livelli.md)); in caccia si moltiplica per l'[arma](../armi/index.md) e per le abilità d'attacco |
| **Affinità** | probabilità di colpo critico: affinità dell'arma più abilità come {ab_link(3)} |
| **Critico** | quanto vale un colpo critico: ×1,2 con le armi base, di più con le armi che hanno un critico migliore e con {ab_link(2)}; con affinità negativa non ci sono critici ma *colpi deboli* (×0,8) |
| **Vita** | 100 + 20 × livello, aumentata da {ab_link(46)} |
| **Stamina** | il numero di attacchi per ogni mostro: 3 al livello 1, poi sale fino a 20 al livello {MAXLV}; aumentata da {ab_link(62)} (sempre almeno +1) |
| **Difesa** | la somma della difesa dei pezzi di [armatura](../armature/index.md), aumentata da {ab_link(47)}; si sottrae all'attacco del mostro quando contrattacca |

Ogni attacco costa 1 stamina, qualunque sia l'arma; il primo attacco con un'arma diversa dalla precedente costa 1 stamina in più.
{ab_link(48)} può non consumarla, {ab_link(80)} può restituirne 1 e {ab_link(81)} la consuma tutta in un solo colpo.

## Esperienza e livelli

- **In caccia**, ogni colpo dà esperienza in base al **tuo attacco** e all'**attacco dell'arma**: classe dell'arma, abilità e critici non contano, così a pari livello e arma ogni classe dà la stessa esperienza.
- **Quando il mostro muore**, tutti quelli che l'hanno colpito ricevono l'esperienza dell'uccisione, la stessa per tutti. Se qualcuno ha rotto la [testa](../guida/03-stati-e-danni.md#parti-del-mostro), il bonus si aggiunge dopo.
- **Livello del mostro:** ogni mostro ha un livello, il **livello consigliato** della sua pagina (diverso per ogni ciclo). Vale per i colpi, l'uccisione e la Ricerca:
    - se sei **sopra** il mostro, prendi tutta l'esperienza fino a **10 livelli** sopra (o il 10% del suo livello, se è di più); poi cala, fino al **10%** dopo altri 20 livelli (o il 20%, se è di più). Esempio con un mostro di livello 100: tutto fino al 110, poi cala fino al 10% al 130;
    - se sei **sotto** il mostro, prendi al massimo l'esperienza dell'ultimo mostro con livello consigliato fino al tuo livello ×1,2.
- **Limite dell'uccisione:** ogni uccisione e ogni Ricerca danno l'esperienza del mostro, ma **al massimo il 120%** di quella che serve per passare dal tuo livello al successivo (al livello 1 servono 164 punti, quindi al massimo 197), e fanno salire **al massimo di 1 livello**: l'esperienza in più si perde e ti fermi appena prima del livello successivo. L'esperienza dei singoli colpi non ha questo limite.
- Il bottone **Ricerca**, al posto dell'attacco, dà l'esperienza dell'uccisione più quella di 2 colpi di stamina (con lo stesso limite: al massimo il 120% del tuo livello e 1 livello).
- {ab_link(54)} aumenta l'esperienza guadagnata.
- Dal livello **100** per salire di livello serve più esperienza: +15% al 100, che cresce fino a +75% al livello 499 (sono già nella [tabella dei livelli](livelli.md)).
- Il livello massimo è {MAXLV}.

Alcune tappe (tutti i livelli nella [tabella dei livelli](livelli.md)):

""", table(TESTA_LIV, [riga_liv(r) for r in LIV if r["livello"] in TAPPE])]
write("profilo/index.md", "\n".join(s))
write("profilo/livelli.md", "# Tabella dei livelli\n\nEsperienza totale necessaria, attacco base, vita e stamina a ogni livello (senza abilità).\n\n"
      + table(TESTA_LIV, [riga_liv(r) for r in LIV]))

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
    "| [Profilo](../profilo/index.md) | livello, esperienza, statistiche e la tabella dei livelli |",
    riga_guida("03-stati-e-danni.md", "il calcolo dei danni, gli stati del mostro, le parti rotte, il contrattacco"),
    "| [Spedizioni](../spedizioni/index.md) | il Palico, i luoghi e cosa si trova |",
    "| [Villaggio](../villaggio/index.md) | gli edifici della Gilda, le esche e i raid |",
    "| [Mercato](../mercato/index.md) | cosa si compra e cosa si vende |",
    "| [Achievement](../achievement/index.md) | obiettivi, titoli e trofei |",
    *[riga_guida(f, "") for f in guida if f not in ("01-come-si-gioca.md", "02-comandi.md", "03-stati-e-danni.md", "04-novita.md", "05-domande-frequenti.md")],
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
    "Box di gilda": ("scatola con ticket mostri, oggetti delle spedizioni e a volte un talismano; si apre con `/apri box`", "oggetti/gioielli-box-ticket.md#box-di-gilda"),
    "Caccia": ("il mostro di turno nel canale: tutti lo attaccano insieme finché muore o scappa", "guida/01-come-si-gioca.md"),
    "Ciclo": ("dopo il mostro 100 la caccia passa al ciclo successivo e riparte dal mostro 1, più forte e con bottino migliore (fino al ciclo 10, che poi si ripete)", "mostri/index.md"),
    "Combo": ("la sequenza di colpi propria di ogni classe d'arma, con moltiplicatori ed effetti", "armi/index.md"),
    "Contrattacco": ("il danno che il mostro ti fa dopo ogni tuo attacco", "guida/03-stati-e-danni.md#il-contrattacco"),
    "Critico": ("colpo che fa più danni del normale; la probabilità è l'affinità", "guida/03-stati-e-danni.md#come-si-calcola-un-colpo"),
    "Esca": ("protezione del villaggio: para un raid perso e viene distrutta", "villaggio/index.md#esca"),
    "Essenza": ("abilità di set: si attiva indossando 2, 3 o 5 pezzi dello stesso set", "abilita/index.md#set"),
    "Gemma": ("pietra che dà punti abilità; si incastona negli slot", "gemme/index.md"),
    "Grado": ("la posizione del mostro nella sequenza della caccia, da 1 a 100", "mostri/index.md"),
    "Manichino": ("allenamento (`/dummy`) con lo stesso calcolo dei danni della caccia, senza ricompense", "guida/02-comandi.md"),
    "Palico": ("il tuo compagno felino: va in spedizione a raccogliere materiali", "spedizioni/index.md"),
    "Raid": ("attacco di un mostro al villaggio: va respinto con il bottone Difendi", "villaggio/index.md#raid"),
    "Ramo": ("linea di potenziamento delle armi (Iniziale, Fattoria, Status…)", "armi/index.md"),
    "Rango": ("la fascia di un'armatura, da D (la più bassa) a S", "armature/index.md"),
    "Ricerca": ("bottone che si attiva quando il mostro muore, solo per chi non l'ha attaccato: dà esperienza, zenny e qualche materiale", "guida/01-come-si-gioca.md"),
    "Slot": ("spazio per una gemma su armi, pezzi di armatura e talismani (da 0 a 3)", "gemme/index.md"),
    "Stamina": ("quanti attacchi puoi fare su un mostro (1 per attacco, da 3 a 20 col livello); torna piena a ogni nuovo mostro", "profilo/index.md"),
    "Stato": ("effetto sul mostro: veleno, sanguinamento, paralisi, sonno, KO…", "guida/03-stati-e-danni.md#gli-stati-del-mostro"),
    "Talismano": ("accessorio con slot per le gemme; si crea dal Fabbro o si trova nei Box di gilda", "talismani/index.md"),
    "Ticket mostri": ("serve a postare una missione su un mostro a scelta del suo gruppo (1-20, 21-40, 41-60, 61-80, 81-100)", "guida/01-come-si-gioca.md#le-missioni"),
    "Ticket sfida": ("serve per sbloccare i potenziamenti delle armi", "oggetti/gioielli-box-ticket.md#ticket-sfida"),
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
     "      - Profilo:", "          - profilo/index.md", "          - Tabella dei livelli: profilo/livelli.md",
     *[f'      - "{titolo(f)}": guida/{f}' for f in ("03-stati-e-danni.md",) if f in guida],
     "      - Spedizioni: spedizioni/index.md", "      - Villaggio: villaggio/index.md", "      - Mercato: mercato/index.md",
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
  palette:
    - scheme: slate
      primary: brown
      accent: amber
      toggle:
        icon: material/weather-sunny
        name: Tema chiaro
    - scheme: default
      primary: brown
      accent: amber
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
      - Materiali dei mostri: oggetti/materiali-mostri.md
      - Risorse: oggetti/risorse.md
      - Gioielli, box e ticket: oggetti/gioielli-box-ticket.md
      - Consumabili: oggetti/consumabili.md
  - "Forgia ↗": /forgia/
  - "Homepage ↗": /
"""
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
/* schede della home */
.md-typeset .grid.cards > ul > li { transition: border-color .2s, box-shadow .2s; }
.md-typeset .grid.cards > ul > li:hover { border-color: var(--md-accent-fg-color); }
""")

print("ok", len(MOSTRI), "mostri,", len(classi), "classi,", len(luoghi), "luoghi")
