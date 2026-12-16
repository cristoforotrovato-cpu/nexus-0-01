# Strumenti di Nexus — moduli riusabili

Ogni modulo è **riproducibile** (stesso ingresso → stessa uscita), ha le sue **prove** e non usa servizi a pagamento. Pensati per essere presi e rimontati in altre app.

| Modulo | Cosa fa | Ingresso → uscita | Prove | Riuso in un'altra app |
|---|---|---|---|---|
| `ronda/` | Legge ~40 fonti ufficiali e aperte (RSS, API pubbliche) | `fonti.json` → elenco di novità con campo, fonte, link | `test_ronda.py` (senza rete) | Qualsiasi radar tematico: cambia `fonti.json` |
| `fili/` | Trova i temi che tornano su più fonti, gli incroci e le ricorrenze | uscita della ronda → `fili` con segnali, fonti, giorni, paper vicino | `test_fili.py` | `concetti.json` è il vocabolario: cambialo e hai un altro dominio. Lo stesso motore gira in JavaScript nell'app |
| `app/indice.py` | Indice di paper, caroselli e calendario dal repo | `paper/`, `kit/` → `app/torre/prova/dati/redazione.json` + miniature WebP | CI: il file deve essere già aggiornato | Qualsiasi archivio di documenti Markdown con tabelle di metadati |
| `controlli/` | Controlli di sicurezza (segreti nei file), salute delle fonti e pulizia del codice dell’app (`lint/`, ESLint con lockfile) | repo → esito | in CI | Da mettere in ogni repo |
| `dati-ufficiali/` | Metodo per usare dati ufficiali (Istat, Eurostat) | — | — | Guida |
| `ologrammi/`, `terra/` | Pipeline dei volti (sfondo, profondità) e dati della Terra per la scena 3D | foto → texture; dati pubblici → JSON | — | Scene 3D con dati veri |

Fuori da questo repo, **privato**: `nexus-salute` (dati di salute personali: pulizia, osservazioni, grafici SVG; `salute.py` + `schema.json` + prove + azione automatica).

## Rifare tutto
```
sh strumenti/rifai.sh          # prove dei moduli, indice, prova completa dell'app
```
## Regole per chi riusa
- Le fonti dei dati restano citate; licenze in `app/torre/NOTICE.md`.
- Niente chiavi o token nei file (`controlli/segreti.py` lo verifica).
- I dati personali non entrano mai qui: hanno un repo privato a parte.
