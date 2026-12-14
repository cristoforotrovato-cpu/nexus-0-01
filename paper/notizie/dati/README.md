# Dataset di lavoro — Notizie #001 «Il conto» v3

Elaborazione della redazione Nexus 0.01 a corredo del paper «Il conto» v2.0
(14 dicembre 2026). Licenza di questa elaborazione: **CC BY 4.0** — i valori
restano dei rispettivi titolari/fonte, citati riga per riga.

## File

- `serie-investimenti-2020-2026.csv` — le serie armonizzate del confronto
  2020–2026, **senza fondere metri diversi**: investimenti privati e corporate
  AI (Stanford AI Index), capex aggregato dei quattro hyperscaler (aggregato
  Nexus da bilanci), ricavi data centre NVIDIA, spesa militare mondiale SIPRI.
  Ogni riga dichiara definizione, natura (consuntivo / previsione / guidance)
  e fonte.
- `gartner-edizioni-2026.csv` — la previsione Gartner edizione per edizione:
  lo stesso anno 2026 letto da quattro edizioni successive (gennaio, maggio,
  settembre, novembre 2026). Gartner non pubblica una serie storica a
  perimetro costante: questa tabella è il modo onesto di mostrarne i totali.

## Licenze e attribuzioni delle fonti

- **Stanford HAI — AI Index Report 2026**: report sotto **CC BY-ND 4.0**.
  I valori sono riprodotti come pubblicati, con attribuzione; il grafico
  Nexus è un'elaborazione originale dei valori pubblicati (nessuna modifica
  delle figure del report). Dati sottostanti: Quid.
- **Bilanci SEC (Form 10-K, comunicati risultati)**: fatti e cifre dai filing
  pubblici delle aziende; aggregazioni e somme sono elaborazione Nexus,
  dichiarate come tali.
- **SIPRI**: dati citati con attribuzione alla fonte (Fact Sheet annuali,
  valori di prima pubblicazione per edizione; SIPRI ridetermina gli anni
  passati a ogni edizione).
- **Gartner**: cifre dai comunicati stampa pubblici, citate con edizione e
  data; la metodologia completa è nel report commerciale Gartner, non
  pubblica.

## Avvertenze d'uso

1. Le serie **non si sommano tra loro**: spesa (Gartner), investimenti in
   aziende (AI Index) e capex (bilanci) misurano cose diverse.
2. Il capex aggregato somma Microsoft su **anno fiscale** (chiusura 30/06)
   con le altre tre su anno solare: è un aggregato dichiarato, non un totale
   di anno solare.
3. La guidance 2026 è un **range (720–740)** da definizioni aziendali non
   omogenee (Microsoft e Meta includono i leasing finanziari, Amazon è al
   netto di proceeds/incentives): nel grafico è un punto a 730 marcato
   «guidance».

## Formato dei file (nota tecnica, 14/12/2026)

- Separatore `;`, decimali con la virgola, codifica UTF-8. I campi che contengono a loro volta un `;` (per lo più le note) sono tra virgolette doppie, secondo lo standard CSV: la correzione del 14/12/2026 ha aggiunto le virgolette mancanti in 17 righe, **senza cambiare nessun valore** (verifica generale, rapporto di Pascal).
- Lettura consigliata: `pandas.read_csv(file, sep=";", decimal=",")` oppure `csv.reader(f, delimiter=";")`.
- La riga della guidance capex 2026 riporta in `valore_mld_usd` il testo «720-740 (range)»: è un intervallo dichiarato, non un numero, e va escluso dalle somme (vedi il punto 3 dei limiti qui sopra).
- Gli script `annesso-computazionale-pascal.py` e `annesso-verifica-cassius.py` hanno gli input scritti nel codice, ricopiati da questi CSV: i valori coincidono (verifica generale del 14/12/2026). Lo script di Pascal scrive `annesso-risultati-pascal.json` nella cartella in cui viene eseguito; quello di Cassius scrive nella cartella temporanea del sistema (`cassius-annesso/output.txt`).
