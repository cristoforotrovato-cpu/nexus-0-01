# Cassius, verdetto r2 sul kit Notizie #001 «Il conto» (uscita 15/12/2026)

Data: 14/12/2026. Perimetro: `git diff 31ae0d5..5d60f9c -- kit paper`, cioè `testi.md`, `slide.json`, `conteggio-lettura.py`, `build.py`, paper v2.3, errata E-06. PNG guardate: s1, s4, s5, s7 del commit 5d60f9c. Nessuna ricerca web: i numeri non sono cambiati, e le fonti restano quelle verificate in r1.
Script rieseguiti: `conteggio-lettura.py` (slide 258 + caption 141 = 399 parole → «Lettura: 48 secondi.», coincide con la caption). Caption 922 caratteri (≤ 1.200), Threads 493 (≤ 500).

## (a) Correzioni r1: chiuse?

| # | Correzione r1 | Chiusa | Nota |
|---|---|---|---|
| 1 | s1, titolo affermativo con unità e classe | SÌ | «*2.746* miliardi di dollari previsti. Il conto è a nome di qualcuno.» Però vedi residua R1 sul sottotitolo |
| 2 | s2, «molti chatbot» | SÌ | — |
| 3 | s4, «57% della spesa prevista» | SÌ | Anche su Threads: «il 57% (previsto)» |
| 4 | s4, «capex 2026 dichiarato» | SÌ | — |
| 5 | s5, frase del non-so | SÌ | Formulazione fedele al §2.5. Vedi R2 per la lunghezza |
| 6 | s5, MISURA «già speso (bilanci)» | SÌ | — |
| 7 | s5, IPOTESI «più del fabbisogno» | SÌ | — |
| 8 | Caption, «è prevista a 1.563 miliardi» | SÌ | — |
| 9 | Paper ↔ post (v2.3, E-06) | SÌ | Ho cercato «del post», «slide N», «v3», «×8», «caption» nel paper: le occorrenze rimaste sono storiche e dichiarate tali (§3 «post v2», §10.3 «kit v3 non pubblicato»). Nota di versione ed E-06 corrette. «Risponde a una domanda» (§1) è coerente con la copertina ora affermativa |
| 10 | Threads, stessa richiesta | SÌ | «previsione, consuntivo o non lo so?» |
| 11 | PNG s4 e s5 | SÌ | s4: la freccia va da investitori a capannoni. Agli utenti arriva solo un tratteggio «forse», senza punta. s5: segni non quantitativi (spunta, «se…», «?»), nessun istogramma |
| 12 | s7 e `testi.md` | SÌ, con riserva | Zona bassa su 3 righe, riga fonti presente, nessun a capo orfano nella firma, unione s7/s8 dichiarata. Marchio e watermark: vedi Riserve |
| 13 | Conteggio rieseguito e metodo dichiarato | SÌ | Il metodo è stato corretto, non solo dichiarato: ora esclude i token di sola punteggiatura. È una soluzione migliore di quella che avevo chiesto, ed è dichiarata in script e in `testi.md` |

## (b) Errori nuovi

Nessun errore di fatto, di numero o di classe. «guidance Q3 2026» nella riga fonti è coerente con le date 21–29/10/2026 (rif. 12). Restano due problemi di forma, introdotti dalle correzioni stesse:

- **R1, s1: «qualcuno» ripetuto.** Titolo e sottotitolo chiudono entrambi su «qualcuno», a una riga di distanza. Nelle PNG la ripetizione si vede ed è la prima cosa che il lettore legge due volte. Il sottotitolo non aggiunge nulla al titolo.
- **R2, s5: 49 parole.** Lo script del kit segna «(>45!)». La soglia l'ha fissata il kit stesso, e il manuale §8.5 chiede il minimo verbale. L'eccesso viene dalla mia correzione 5, e si rientra senza perdere il senso.
- Osservazione non vincolante, s7: il prompt va a capo lasciando «so?» da solo sulla terza riga. Se Vesper rigenera comunque, conviene evitarlo restringendo il corpo del prompt. Il testo non cambia. Decide Vesper.

## (c) PNG

- **s1:** il titolo è a norma §6 punto 1 e non è più una domanda. La scena è invariata e corretta. Resta R1.
- **s4:** catena corretta rispetto al paper §4, testo coincidente con `slide.json`, fonte presente. OK.
- **s5:** tasselli senza dati inventati e testo coincidente. Resta R2.
- **s7:** strip, prompt, riga d'invio, firma su 3 righe, riga fonti, cursore. Mancano il marchio e il watermark (vedi Riserve).

## Checklist del Visto (solo le voci toccate dal diff)

| Voce | Esito |
|---|---|
| 1 Numero con fonte e data | SÌ |
| 3 Punto economico | SÌ |
| 5 Non-so classificato e onesto | SÌ |
| 6 Copertina-esca §6.1 | SÌ nel contenuto. Forma: R1 |
| 8 Chiusura §6.3 | SÌ, salvo marchio e watermark (riserva) |
| 9 Regia dell'occhio | SÌ su s4 e s5. s5 da alleggerire (R2) |
| 11 Colophon | SÌ (3 righe) |
| 12 Una sola richiesta | SÌ, identica su s7, caption e Threads |
| 16 Test del capo | SÌ |
| 17–21 | Invariate rispetto a r1: SÌ / NON PERTINENTI come allora |

Le altre voci non sono state toccate dal diff e restano come in r1.

## Conformità

`python3 redazione/controllo_privacy.py kit/notizie-001` → «Nessun possibile dato personale trovato.» (exit 0).
- **Dati personali:** nessun privato. Nella firma compaiono solo i nomi della redazione e del Direttore, nel loro ruolo di autori. CHIUSO.
- **AI Act e trasparenza:** «Scritto da agenti AI, diretti da un umano» compare in s7, in caption e su Threads. Non si dichiara conformità a nessuna norma. CHIUSO.
- **Diritto d'autore e licenze:** il diff non introduce né testi riprodotti né immagini generate. Font OFL. CHIUSO.
- **Temi sensibili:** nessuno. Nessun consiglio di investimento. CHIUSO.

## Correzioni residue (testo finale, da applicare tali e quali)

1. **R1, s1, sottotitolo** (`slide.json` n. 1 e `testi.md`, slide 1).
   «L'AI sembra gratis. Il conto, intanto, è arrivato a qualcuno.» → **«L'AI sembra gratis. Il conto, intanto, è già arrivato.»**
   Perché: toglie la ripetizione di «qualcuno», e il titolo già dice a nome di chi. Il fatto resta lo stesso (paper §4: oggi pagano investitori e debito).
2. **R2, s5** (`slide.json` n. 5 e `testi.md`, slide 5).
   - Corpo: «Un totale verificato non esiste: chi dà…» → **«Non so quanto incassa l'AI nel mondo. Nessun totale verificato: chi dà una cifra senza perimetro e fonte riempie il vuoto con un'opinione.»**
   - MISURA: «quanto si è già speso (bilanci)» → **«MISURA — spesa già fatta (bilanci)»**
   Perché: si scende a 45 parole, entro la soglia del kit. «Nessun totale verificato» è la formula del paper §2.5. La classe della MISURA resta consuntivo.
3. **Dopo 1 e 2:**
   - rigenera le PNG s1 e s5;
   - riesegui `conteggio-lettura.py`. L'ho simulato su una copia: slide 253 + caption 141 = 394 parole, quindi s5 = 45 e la caption diventa **«Lettura: 47 secondi.»**;
   - aggiorna la riga in caption.

Per la r3 controllo solo questo: le due stringhe, la riga «Lettura» e le PNG s1 e s5. Se coincidono con quanto scritto sopra, il visto è immediato.

## Riserve (non bloccanti, non sono errori del kit)

- **Marchio e watermark** (§6.3): mancano in tutte le PNG perché `brand/nexus-mark-cyan.png` non è nel repository. Prima della pubblicazione l'asset va aggiunto e il build va lanciato con `--marchio`. La resa la controlla Vesper e non richiede un nuovo verdetto, purché il testo resti invariato.
- **Gartner 2.746:** resta da rileggere sul comunicato del 12/11/2026 (riserva r2 del paper).
- **Animazione:** se c'è, va verificata (voce 10).

**EDITABILE**
