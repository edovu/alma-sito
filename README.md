# Sito di Alma

| Percorso | Cosa |
|---|---|
| `/` | homepage (`index.html`) |
| `/forgia/` | Forgia di Gemma, simulatore di set (file unico con i dati) |
| `/wiki/` | Codex di Alma: **pagine pubblicate**, costruite in automatico da `codex/` |
| `codex/` | sorgenti del Codex (Markdown): **qui si modifica** |
| `strumenti/` | lo script che genera le pagine del Codex dal database |
| `_pi/` | configurazione nginx per il Raspberry Pi |

`codex/`, `strumenti/`, `_pi/` e `.github/` non sono pubblicati dal sito.

## Modificare il Codex

Ogni pagina del Codex ha in alto a destra l'icona della **matita**: apre la pagina su GitHub, già pronta da modificare.
Dopo il salvataggio ("Commit changes"), GitHub ricostruisce il Codex da solo in un paio di minuti (scheda **Actions**)
e il Pi lo pubblica al prossimo `git pull`.

| Cosa vuoi cambiare | Dove |
|---|---|
| Una **guida scritta a mano** (cartella `codex/docs/guida/`) | modificala liberamente: non viene mai sovrascritta |
| Una **nuova guida** | crea un file `.md` in `codex/docs/guida/` che inizia con `# Titolo`: compare da solo nel menu "Guida" (in ordine di nome del file, es. `01-primi-passi.md`) |
| Un **dato** (valori, materiali, nomi) | va corretto nel database del bot: le pagine generate si rigenerano dal database |
| Un **testo** di una pagina generata | puoi correggerlo qui; prima di rigenerare, le tue modifiche vengono controllate e riportate nel generatore |

Le pagine generate finiscono con il commento `<!-- Pagina generata dal database del bot ... -->`.

Non modificare a mano la cartella `wiki/`: viene ricostruita a ogni modifica di `codex/`.

## Aggiornare il Pi

```bash
cd /var/www/alma && git pull
```
