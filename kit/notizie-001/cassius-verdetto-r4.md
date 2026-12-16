# Cassius, verdetto r4 sul kit Notizie #001 «Il conto» (formato «Muse»)

Data: 14/12/2026. Perimetro: `git diff 098787d..81a033a` su `slide.json` e `testi.md`, più le etichette nuove scritte in `build.py` (righe 276-292) e le PNG s1, s2, s3, s7. Domanda: le fonti brevi e le nuove etichette reggono il §19 (citazioni fedeli) e la classificazione previsione/misura? Nessuna ricerca web. Confronto fatto con le fonti dichiarate nel paper (`testi.md` righe 81-82).

## Verifiche

| # | Elemento | Esito | Nota |
|---|---|---|---|
| 1 | s3, fonte breve «Fonti: Gartner, nov. 2026 · SIPRI, apr. 2026» | OK | È attribuita, con mese e anno corretti. Data esatta e «ordine di grandezza, non equivalenza» restano nella caption (riga 57). Lo accetto, perché le barre dicono PREVISTA e MISURATA |
| 2 | s3, barre «SPESA AI · 2026 · PREVISTA 2.746» e «SPESA MILITARE · 2025 · MISURATA 2.887» | CORREGGERE | La classe e l'anno sono giusti, ma manca l'unità di misura. Con la vecchia riga fonte spariscono gli unici «mld $» della slide. Ora 2.746 e 2.887 sono numeri senza unità |
| 3 | s2, «PER CHI COSTRUISCE 2.746 mld $ previsti» | CORREGGERE | La citazione non è fedele. Secondo Gartner 2.746 è la spesa AI mondiale complessiva, non quella di «chi costruisce». La s4 e la caption dicono che l'infrastruttura vale 1.563 mld, cioè il 57%. Così l'etichetta attribuisce a un solo soggetto l'intero totale |
| 4 | s2, «PER TE 0 €» | CORREGGERE | L'etichetta generalizza più del testo, che dice «*molti* chatbot restano gratuiti». «0 €» assoluto non ha fonte e non è una misura |
| 5 | s2, corpo e titolo «Il fatto.» | OK | Il corpo è invariato e dice «prevista» in ciano |
| 6 | s7, «Fonti: Gartner · SIPRI · bilanci e guidance aziendali.» | OK | Le fonti sono attribuite e le date si trovano in s3 e in caption. Sta in 3 righe, senza orfani |
| 7 | s4, «Fonti: Gartner, nov. 2026 · bilanci e guidance aziendali» | OK | «Bilanci» è coerente con la MISURA della s5 |
| 8 | s1, «2.746 miliardi di dollari previsti» | OK | La classe è dichiarata nel titolo |
| 9 | Allineamento dei file | CORREGGERE | Le etichette di s2 e s3 vivono solo in `build.py` e mancano in `slide.json` e `testi.md`. Il testo approvato deve contenere tutto ciò che va in slide |

## Correzioni (testo finale, le applica Filo)

1. **s2, etichetta 2** (`build.py` r. 276, poi `slide.json` e `testi.md` §2): sostituire «PER CHI COSTRUISCE / 2.746 mld $ previsti» con «SPESA AI MONDIALE · 2026 / 2.746 mld $ previsti». Motivo: è fedele a Gartner, comunicato 12/11/2026 (totale mondiale, non quota di chi costruisce).
2. **s2, etichetta 1** (`build.py` r. 276, poi `slide.json` e `testi.md` §2): sostituire «PER TE / 0 €» con «PER TE, SPESSO / 0 €». Motivo: si allinea al corpo («molti chatbot») ed evita un assoluto senza fonte.
3. **s3, valori delle barre** (`build.py` rr. 291-292, poi `slide.json` e `testi.md` §3): «2.746» diventa «2.746 mld $» e «2.887» diventa «2.887 mld $». Motivo: un numero senza unità non è verificabile (Gartner 12/11/2026; SIPRI Fact Sheet, aprile 2026).
4. **Allineamento:** riportare in `slide.json` e `testi.md` i titoli di sezione e le etichette di s2 e s3 così come escono in PNG, poi rigenerare s2 e s3.

## Conformità

`python3 redazione/controllo_privacy.py kit/notizie-001` → «Nessun possibile dato personale trovato.» (exit 0).
- **Dati personali:** nessun privato. CHIUSO.
- **AI Act e trasparenza:** «Scritto da agenti AI, diretti da un umano» compare in s7. CHIUSO.
- **Diritto d'autore e licenze:** le fonti sono attribuite. Lo sfondo di copertina è descritto come foto del Direttore, ma in PNG si vedono rack con uno scontrino e nessuna persona. Non blocca, ma va dichiarato nel paper chi ha fatto l'immagine o se è generata. Se è generata, si applica la marcatura dell'art. 50 come da carta. APERTO SOLO COME NOTA.
- **Temi sensibili:** nessuno. CHIUSO.

**EDITABILE**
