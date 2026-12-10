# Sito di Alma

| Percorso | Cosa |
|---|---|
| `/` | homepage (`index.html`) |
| `/forgia/` | Forgia di Gemma, simulatore di set (file unico con i dati) |
| `/forgia/#bacheca` | Bacheca della Forgia: build condivise dai giocatori (servizio `_pi/bacheca.py`) |
| `/wiki/` | Codex di Alma: **pagine pubblicate**, costruite in automatico da `codex/` |
| `codex/` | sorgenti del Codex (Markdown): **qui si modifica** |
| `strumenti/` | lo script che genera le pagine del Codex dal database |
| `_pi/` | configurazione nginx e servizio della bacheca per il Raspberry Pi |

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

## Bacheca della Forgia (una volta sola, sul Pi)

La bacheca salva le build in un piccolo database SQLite (`/var/lib/alma-bacheca/bacheca.db`), gestito dal servizio
`alma-bacheca` (Python, nessuna libreria da installare). nginx lo raggiunge su `/forgia/api/`.

```bash
cd /var/www/alma && git pull
sudo cp _pi/alma-bacheca.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now alma-bacheca
sudo cp _pi/nginx-alma.conf /etc/nginx/sites-available/alma && sudo nginx -t && sudo systemctl reload nginx
```

Dopo un `git pull` che cambia `_pi/bacheca.py`: `sudo systemctl restart alma-bacheca`.

Moderazione: ognuno può eliminare le build pubblicate dal proprio browser. Per toglierne una a mano:

```bash
sudo python3 /var/www/alma/_pi/bacheca.py lista                       # ultime 50 (id | data | utente | nome | arma)
sudo python3 /var/www/alma/_pi/bacheca.py elimina 12                    # toglie la build con id 12
```
