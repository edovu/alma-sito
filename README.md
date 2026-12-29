# Sito di Alma

| Percorso | Cosa |
|---|---|
| `/` | homepage (`index.html`) |
| `/forgia/` | Forgia di Gemma, simulatore di set (file unico con i dati) |
| `/forgia/#bacheca` | Bacheca della Forgia: build condivise dai giocatori (servizio `_pi/bacheca.py`) |
| `/infodati/` | Infodati: il report di ogni giorno (`/infodati/AAAA-MM-GG`, `/infodati/oggi`), dal database di alma-stats (servizio `_pi/infodati.py`) |
| `/admin/` | Dashboard: parametri e catalogo del bot senza riavviarlo, moderazione della Bacheca, **con login** (servizio `_pi/admin.py`) |
| `/forgia/#inventario` | Il mio cacciatore: i dati del giocatore, chiesti al bot con il codice personale (`/forgia/api/giocatore`) |
| `/wiki/` | Codex di Alma: **pagine pubblicate**, costruite in automatico da `codex/` |
| `codex/` | sorgenti del Codex (Markdown): **qui si modifica** |
| `_pi/` | configurazione nginx e servizio della bacheca per il Raspberry Pi |

`codex/`, `_pi/` e `.github/` non sono pubblicati dal sito. Le pagine generate del Codex, le Novità e la Forgia
si rifanno con `dati/script/aggiorna.py` del branch `dati` di alma-bot.

## Modificare il Codex

Le pagine stanno in `codex/docs/`: aprile su GitHub e modificale con la matita.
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

Dalla 0.12.7 del bot basta lo script del bot, che aggiorna anche il sito (`git pull` di `/var/www/alma`, riavvio di
`alma-bacheca`, `alma-infodati` e `alma-admin` se cambia il loro `.py`, avviso se cambiano la configurazione di nginx o i file `.service`):

```bash
~/Desktop/alma-bot/deploy/aggiorna.sh
```

Dalla 0.13 si può aggiornare anche **da Discord**: `/aggiorna` (solo il proprietario) chiede conferma, spegne il bot e lascia la richiesta in `alma-dati/aggiorna.richiesta`; sul Pi l'unità `alma-aggiorna.path` lancia `deploy/aggiorna_da_discord.sh`, che esegue `deploy/aggiorna.sh` (sito compreso) e riaccende il bot. L'esito arriva nel canale dei log. Le unità si installano dal README del bot.

Solo il sito, a mano:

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

Moderazione: ognuno può **modificare ed eliminare** le build pubblicate dal proprio browser. Chi entra nella
**Dashboard** (`/admin/`, pagina **Bacheca**) vede tutte le build e può eliminarne qualsiasi: la Dashboard parla con
un indirizzo interno della bacheca (`/interno/build`, solo da 127.0.0.1) che nginx non inoltra. In alternativa, a mano:

```bash
sudo python3 /var/www/alma/_pi/bacheca.py lista                       # ultime 50 (id | data | utente | nome | arma)
sudo python3 /var/www/alma/_pi/bacheca.py elimina 12                    # toglie la build con id 12
```

## Il mio cacciatore: collegamento al bot

La Forgia chiede i dati del giocatore a `GET /forgia/api/giocatore`, con il codice personale nell'intestazione
`X-Codice` (il codice si ottiene nel bot: **Profilo → 🔗 Collega la Forgia**). nginx inoltra la richiesta al bot,
che ascolta solo in locale sulla porta **8091** e risponde con lo stesso JSON del file "Esporta per la Forgia"
(formato `alma-forgia` v1). Il codice non passa mai nell'indirizzo, quindi non finisce nei log.

Dopo un `git pull` che cambia `_pi/nginx-alma.conf`:

```bash
sudo cp /var/www/alma/_pi/nginx-alma.conf /etc/nginx/sites-available/alma && sudo nginx -t && sudo systemctl reload nginx
```

Se il bot è spento la Forgia mostra "Il bot non risponde" e si può sempre usare il file.

## Infodati: il report di ogni giorno (una volta sola, sul Pi)

`/infodati/` elenca i giorni con dati; `/infodati/AAAA-MM-GG` è il report di quel giorno (uccisioni, fughe, posizione
della gilda con partenza e record, cacce per ora e per giorno con un commento a parole, cacciatori, level up, cicli, mostri fuggiti,
ricompense, tutte le cacce); `/infodati/oggi` porta
al giorno in corso, che si aggiorna da solo ogni minuto. Le pagine sono costruite al momento dal servizio `alma-infodati`
(`_pi/infodati.py`, Python, nessuna libreria da installare), che legge **in sola lettura** il database del kit
alma-stats. Nessun file di dati viene pubblicato: solo le pagine HTML.

1. Il bot registra il canale di log con `AlmaStats` (kit alma-stats) nel file `/var/lib/alma-stats/alma_stats.db`.
   La cartella deve esistere e appartenere all'utente con cui gira il bot:

   ```bash
   sudo install -d -o UTENTE_DEL_BOT -m 755 /var/lib/alma-stats
   ```

   Per partire con i dati già raccolti (9–15 dicembre), copia lì il database del kit:
   `cp alma-stats/dati/alma_stats.db /var/lib/alma-stats/` (come utente del bot, a bot fermo).
2. Servizio e nginx:

   ```bash
   cd /var/www/alma && git pull
   sudo cp _pi/alma-infodati.service /etc/systemd/system/
   sudo systemctl daemon-reload && sudo systemctl enable --now alma-infodati
   sudo cp _pi/nginx-alma.conf /etc/nginx/sites-available/alma && sudo nginx -t && sudo systemctl reload nginx
   ```

Dopo un `git pull` che cambia `_pi/infodati.py`: `sudo systemctl restart alma-infodati`.

I level up vengono dalla tabella `build` di alma-stats: compaiono quando il bot chiama `AlmaStats.build(giocatore, livello)` a ogni salita di livello.
Le armature più usate vengono dalle righe `build` con `dettagli.tipo = "equip"` e `dettagli.pezzi = [{slot, nome, set, tier}]`
(un'istantanea dell'equipaggiamento mandata dal bot); le armi dalle righe degli attacchi.

Prova senza server: `ALMA_STATS_DB=/var/lib/alma-stats/alma_stats.db python3 _pi/infodati.py 2026-12-14 > prova.html`.

**Nomi dei giocatori.** Il report mostra i nomi come nel canale di log. Per nasconderli (diventano "Cacciatore 1, 2…"):
`sudo systemctl edit alma-infodati`, aggiungi `[Service]` e `Environment=INFODATI_NOMI=nessuno`, poi
`sudo systemctl restart alma-infodati`. I testi degli errori non vengono mai mostrati, solo quanti sono.


## Dashboard: parametri e catalogo senza riavviare il bot (una volta sola, sul Pi)

`/admin/` cambia i **parametri** del gioco (consegne del villaggio, durata della caccia, raid…) e le **righe del catalogo**
(prezzi, quantità, drop…) mentre il bot gira: valgono subito e restano **solo sul Pi** (un aggiornamento del bot non le
annulla; ogni riga del catalogo può tornare al valore del repo). Ogni modifica finisce nello **Storico** con il nome di chi
l'ha fatta. Il servizio `alma-admin` (`_pi/admin.py`, solo libreria standard) non tocca il database: parla con l'API interna
del bot (solo `127.0.0.1`, chiave `ALMA_ADMIN_TOKEN`). Il login lo fa nginx; da fuori si entra con utente e password.

Serve il bot **0.12** o successivo (ha l'API della dashboard).

1. Chiave condivisa tra bot e dashboard (la generi sul Pi e non la scrivi da nessun'altra parte):
   ```
   T=$(openssl rand -hex 32)
   printf '\nALMA_ADMIN_TOKEN=%s\n' "$T" >> ~/Desktop/alma-bot/.env
   echo "ALMA_ADMIN_TOKEN=$T" | sudo tee /etc/alma-admin.env > /dev/null && sudo chmod 600 /etc/alma-admin.env
   unset T
   sudo systemctl restart alma-bot
   ```
2. Utente e password del login (ripeti senza `-c` per aggiungere altre persone; una password lunga):
   ```
   sudo apt install -y apache2-utils
   sudo htpasswd -c /etc/nginx/alma-admin.htpasswd NOME
   sudo chown root:www-data /etc/nginx/alma-admin.htpasswd && sudo chmod 640 /etc/nginx/alma-admin.htpasswd
   ```
3. Servizio e nginx:
   ```
   cd /var/www/alma
   sudo cp _pi/alma-admin.service /etc/systemd/system/
   sudo systemctl daemon-reload && sudo systemctl enable --now alma-admin
   sudo cp _pi/nginx-alma.conf /etc/nginx/sites-available/alma && sudo nginx -t && sudo systemctl reload nginx
   ```

Dopo un `git pull` che cambia `_pi/admin.py`: `sudo systemctl restart alma-admin`.

Sicurezza: la pagina passa solo da HTTPS (Tailscale Funnel); nginx limita le richieste (anche i login sbagliati) a 30 al
minuto; i moduli sono firmati, quindi un altro sito non può far partire modifiche a tuo nome. Per togliere l'accesso a
qualcuno: `sudo htpasswd -D /etc/nginx/alma-admin.htpasswd NOME`.

Prova senza bot, con dati finti: `ADMIN_FINTO=1 ADMIN_FINTO_CATALOGO=~/Desktop/alma-bot/catalogo python3 _pi/admin.py`
e apri `http://127.0.0.1:8093/admin/`.

