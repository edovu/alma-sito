"""Genera codex/docs/guida/04-novita.md dalle patch notes del bot (git show origin/refactoring:patch_notes/<v>.md).
Uso: python3 novita.py <cartella alma-bot> <file di uscita> 0.10.4 0.10.3 ...  (nome=file: 0.11.4=0.12 legge patch_notes/0.12.md e la chiama 0.11.4; nome=@percorso legge un file locale)
Formati: nuovo (## Patch x / __Sezione__ / * punto) e vecchio (** Alma x ** / ** Sezione ** / * punto)."""
import os, re, subprocess, sys

repo, uscita, versioni = sys.argv[1], sys.argv[2], sys.argv[3:]
out = ["# Novità", "", "Le note delle ultime versioni del bot, dalla più recente.", ""]
esc = lambda t: t.replace("<", "&lt;").replace(">", "&gt;")
for v in versioni:
    nome, _, v = v.partition("=") if "=" in v else (v, "", v)
    if v.startswith("@"):   # nota scritta a mano (es. più patch del bot unite in una)
        t = open(v[1:], encoding="utf-8").read()
    else:
        t = subprocess.run(["git", "-C", repo, "show", f"{os.environ.get('REF', 'origin/refactoring')}:patch_notes/{v}.md"],
                           capture_output=True, text=True, check=True).stdout
    for l in t.splitlines():
        x = l.strip()
        if not x:
            continue
        if m := re.match(r"#+ *Patch +(.+)$", x) or re.match(r"\*\* *Alma +(.+?) *\*\*$", x):
            out += [f"## Versione {nome}", ""]
        elif m := re.match(r"__(.+?)__$", x) or re.match(r"\*\* *(.+?) *\*\*$", x):
            out += ["", f"### {m.group(1)}", ""]
        elif x.startswith("* "):
            out.append("- " + esc(x[2:]))
        else:
            out += ["", esc(x)]
    out.append("")
open(uscita, "w").write(re.sub(r"\n{3,}", "\n\n", "\n".join(out)))
