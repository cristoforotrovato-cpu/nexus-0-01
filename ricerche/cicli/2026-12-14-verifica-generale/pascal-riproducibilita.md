# Riproducibilità di codice e dati — Pascal (Sigma), 14/12/2026

Perimetro: verifica-rcd, annessi computazionali di «Il conto», pipeline/*.py (solo statico), aritmetica a campione di due paper. Nessun file esistente modificato. Gli script che scrivono output sono stati eseguiti su copie nella cartella temporanea di sessione (verifica-rcd) o con output spostato fuori dal repository (annesso-risultati-pascal.json).

Ambiente: Python 3.13.18. `pip install -r verifica-rcd/requirements.txt` FALLISCE (scipy==1.11.4 non ha build per Python 3.13). Ho usato scipy 1.18.1: i numeri sono identici, ma la versione fissata del README non è quella con cui l'ho verificato.

## Tabella

| # | Oggetto | Dichiarato | Ricalcolato | Esito | Nota |
|---|---|---|---|---|---|
| 1 | verifica-rcd: rCD medio perseguiti / non perseguiti | 4,22 / 1,60 | 4,2222 / 1,6 | OK | |
| 2 | verifica-rcd: Mann-Whitney U | 45,0 | 45,0 | OK | |
| 3 | verifica-rcd: p una coda | 0,0014 | 0,001443 (asintotico con cc); 0,0005 esatto | OK | Convenzione identificata nel README; con altre convenzioni 0,0005-0,0013 |
| 4 | verifica-rcd: Welch t | 7,01 | 7,0097 | OK | |
| 5 | verifica-rcd: Cohen d | 3,51 (volume); README: 3,16 | 3,1615 pesato; 3,505 non pesato | DIVERGE (già segnalato) | Divergenza volume-vs-ricalcolo dichiarata nel README (nota 2), non nuova. Nel README la tabella dice «3,50» per il non pesato, il JSON 3,505: coerente all'arrotondamento |
| 6 | verifica-rcd: soglia 2,25, separazione perfetta | 2,25 | perfetta (min 3,00; max 2,00) | OK | Soglia derivata dagli stessi dati (README) |
| 7 | verifica-rcd: LOO p max | 0,0030 | 0,002981 | OK | |
| 8 | verifica-rcd: MC seed 20261212; senza pendenti | p=0,0004; U=35, p esatto 0,0013 | p=0,00042; U=35, 0,001263 | OK | |
| 9 | verifica-rcd: risultati_verifica.json vs nuova esecuzione | identico | identico salvo ultima cifra di welch_p_due_code (1.665631012381261e-05 vs ...624e-05) | OK | Rumore float di versione scipy; irrilevante |
| 10 | verifica-rcd: esecuzione in sé | «un comando» | lo script SOVRASCRIVE risultati_verifica.json nel repository a ogni run | OK con avvertenza | Rieseguendo in-place si modifica un file tracciato (solo la cifra del punto 9) |
| 11 | annesso Pascal: replica Cahn (50/150/210 → 200/600/840; 750×2=1500) | §10.1 | identico | OK | |
| 12 | annesso Pascal: griglia R e A (1.875/1.500/1.250; 625…250); rapporti 1,50x, 1,67x, 2,50x | §10.2 | identico | OK | |
| 13 | annesso Pascal: YoY e CAGR (privati +97,0/−22,3/−7,7/+45,2/+127,5; CAGR +23,8/+15,8; capex +28,4/+20,9; corporate −0,0) | §10.3 tabella | identico | OK | Il «tempo di raddoppio» corporate 22-24 viene stampato come −1525,7 anni dallo script, il paper lo riporta correttamente «n.d.»; lo script Cassius stampa «n/a» |
| 14 | annesso Pascal: moltiplicatori ×4,03; ×8,19/8,30/8,42; ×4,67; ×2,62 | §10.3 | identico | OK | Il ×8 vale solo con guidance 2026, già dichiarato nel paper |
| 15 | annesso Pascal: revisioni Gartner +2,68/+2,88/+2,83%; +218,2 mld; +8,63%; 22,1 mld/mese; 0,84%/mese | §10.4 | identico (ricontrollato: 2746/2527,845−1 = 8,630%) | OK | |
| 16 | annesso Pascal: estrapolazione 4.400 / 4.478 | §10.4 | 4.399,5 / 4.477,5 | OK | |
| 17 | annesso Pascal: copertura 62,5 / 50,0 / 41,7 anni; 6,0 / 8,0 / 10,0% | §10.5 | identico | OK | |
| 18 | «Il conto» §2.1: «in undici mesi la previsione 2026 è cresciuta dell'8,7%» | 8,7%, undici mesi | +8,63% in 301 giorni (9,9 mesi) | DIVERGE | §10.4 e tabella a 301 giorni dicono 8,63% / 9,9 mesi: il §2.1 è incoerente col §10.4 (8,7 vs 8,6; «undici mesi» vs 9,9 mesi dalla prima edizione di gennaio). Da correggere nel paper (non nello script) |
| 19 | annesso-verifica-cassius.py: esecuzione | stampa tutti i calcoli | si ferma con FileNotFoundError su `/tmp/cassius-annesso/output.txt` (percorso fisso non creato dallo script) | NON RIPRODUCIBILE (as is) | Stampa fino al punto 2d (valori coincidenti con Pascal, tutti), poi crash alla scrittura. Con il percorso reindirizzato a una cartella esistente gira e dà gli stessi numeri. Non copre Gartner (punti 3-5) |
| 20 | annesso-computazionale-pascal.py: esecuzione | «script riproducibile, solo libreria standard» | gira; scrive `annesso-risultati-pascal.json` in cwd (file non presente nel repository, io l'ho spostato fuori) | OK con avvertenza | Input hard-coded nello script: non legge i CSV, di cui dichiara di essere la fonte |
| 21 | CSV: serie-investimenti righe/colonne/unità | README: serie armonizzate, mld USD | 31 righe dati, 8 colonne in testata; valori privati/corporate/capex = input degli script | OK sui valori; DIVERGE sul formato | Separatore `;` ma campi di testo con `;` non quotati: 12 righe su 31 hanno 9-12 campi invece di 8 (es. riga 2020 e 2025 privati, tutte le capex, NVIDIA FY2026, SIPRI 2024-25). Un csv.reader standard le sfasa. Inoltre la colonna `valore_mld_usd` contiene «720-740 (range)» (testo) per capex 2026, e SIPRI è in mld USD correnti ma le colonne non lo dichiarano oltre la definizione. Decimali con virgola |
| 22 | CSV: gartner-edizioni righe/colonne/unità | README: 4 edizioni, anno 2026 | 11 righe dati (3+3+3+2), 7 colonne in testata; totali in mld USD (milioni convertiti) | OK sui valori; DIVERGE sul formato | 5 righe su 11 con 8 o 12 campi per `;` non quotati nelle note. Novembre: solo 2026 e 2027 (nessuna base 2025), coerente col paper. README parla di «quattro edizioni letto lo stesso anno 2026»: corretto (4 valori 2026) |
| 23 | pipeline/*.py: dipendenze esterne | riproducibili | vedi sezione sotto | NON RIPRODUCIBILE | Nessun font, immagine di sfondo o dipendenza di directory è nel repository |
| 24 | Ancoraggio: 45% − 25% | «venti punti percentuali» | 20 | OK | |
| 25 | Mathur: 157 + 29 + 17 | 203 | 203 | OK | |
| 26 | Mathur: 203 + 5 = 208 (4+1); 208 + 26 = 234; 234 − 203 = 31; Sneaking 14+7+5 = 26 | 208 / 234 / 31 / 26 | 208 / 234 / 31 / 26 | OK | |
| 27 | Mathur: 1.254 / 11.286 | 11,1% | 11,111% | OK | Denominatore assunto (dichiarato nel paper) |
| 28 | Mathur: (679 + 481) / 1.818; (632+393+313) / 1.818 | 63,8%; 1.338 e 73,6% | 1.160 → 63,81%; 1.338 → 73,60% | OK | |
| 29 | Mathur: 15 tipi Tabella 1 sommano 1.818; 7 categorie sommano 1.818 (scarsità 632+47=679; urgenza 393+88=481; misdirection 169+67+9+25=270) | 1.818 | 1.818 / 1.818 | OK | Aritmetica interna del paper; non verifica il dataset sorgente |
| 30 | Mathur: 148/399; 73/75; 1.609+111+62+23+13 | 37,1%; 97%; 1.818 | 37,09%; 97,33%; 1.818 | OK | 97% è arrotondamento per difetto di 97,3% (accettabile) |

## Pipeline: controllo statico (non eseguita)

Tutti i percorsi sono relativi a `pipeline/` e NESSUNO esiste nel repository (`ls` e `find` confermano: nessun .ttf, nessun JetBrains/Inter, nessuna immagine di scena). Pillow e ffmpeg sono presenti nell'ambiente, ma non sono dichiarati in alcun requirements.

Percorsi mancanti:
- `diario-post1-v2/fonts/` (Inter-Regular/Medium/SemiBold/Bold.ttf) — usato da tutti e 7 gli script (`FONTS_V2 = BASE/../diario-post1-v2/fonts`).
- `log001-v10/fonts/` (JetBrainsMono-Regular/SemiBold.ttf) — build_cover_scena, build_log002, animate_log002, prompt_chiusura.
- `pipeline/fonts/` (JetBrains Mono) — build_decisioni001_v3, animate_decisioni001_v3.
- `brand/nexus-mark-cyan.png` — prompt_chiusura.
- `pipeline/media-generation-log-copertina-scena-plancia-0-3daaa4cd-cd28-4c21-ac87-68abfae3833d.webp` — build_cover_scena.
- `pipeline/media-generation-log002-vignetta-0222-0-d223e7fa-6804-4d27-ac13-44f44273bd18.webp` — build_log002.
- `pipeline/cover-bg.jpg` — build_decisioni001_v3.
- Artefatti intermedi che gli script `animate_*` e `prompt_chiusura` assumono già generati: `slide-1.jpg`…`slide-8.jpg`, `slide-1-plate.jpg`, `anim_geometry.json` (prodotti dai `build_*`, non versionati).
- Directory di output `../log002-animati`, `../decisioni001-v3-animati` (fuori da `pipeline/`, fuori dalla struttura versionata; da creare). Le uscite dei build finiscono dentro `pipeline/` stessa (OUT = BASE).
- Dipendenze implicite: Pillow, ffmpeg nel PATH (animate_*, prompt_chiusura), nessun requirements.txt per la pipeline.
- Ordine di esecuzione non documentato nel codice (build → animate → prompt_chiusura, che a sua volta rinomina slide-7 in slide-7-prompt-v1).

## Soglie dichiarate (prima di guardare i dati)

- Coincidenza numerica: OK se lo scarto è entro l'arrotondamento dell'ultima cifra pubblicata; DIVERGE se la differenza supera quell'arrotondamento o l'incoerenza è interna al testo.
- NON RIPRODUCIBILE: lo script non porta a termine l'esecuzione, o dipende da risorse assenti dal repository.

## Cosa i numeri non dicono

- Che i dati d'ingresso siano giusti: gli script di Pascal e Cassius hanno gli input hard-coded, e i due script coincidono perché partono dagli stessi valori (stesso anno-ancora). La coincidenza dimostra l'aritmetica, non la fonte; il confronto con i CSV l'ho fatto sui valori principali (privati, corporate, capex, Gartner), non su ogni cella.
- La riproducibilità del risultato rCD è aritmetica su 14 casi selezionati sull'esito: non dice nulla sulla tenuta fuori campione (problema aperto già dichiarato nel README).
- Aver verificato rCD con scipy 1.18.1 e non con la 1.11.4 fissata: non so se i p-value coincidano alla quarta cifra con la versione dichiarata (qui coincidono con scipy recente; la versione fissata non è installabile su Python 3.13).
- Dell'aritmetica dei due paper ho ricontrollato 7 gruppi di calcoli derivati; non ho riaperto i dati sorgente (CSV Mathur, NBER/Dubé-Misra) né le fonti primarie dell'ancoraggio.
- Sulle immagini e i video della pipeline non so se siano riproducibili in modo identico: mancano i font, quindi non lo posso dire nemmeno dopo averle ricostruite.
