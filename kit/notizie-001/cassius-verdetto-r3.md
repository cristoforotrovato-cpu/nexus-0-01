# Cassius, verdetto r3 sul kit Notizie #001 «Il conto» (uscita 15/12/2026)

Data: 14/12/2026. Perimetro: solo quanto chiesto in r2, cioè `git diff` non committato su `slide.json`, `testi.md`, `build.py` e PNG s1, s5, s7. Nessuna ricerca web: numeri e fonti sono invariati.

## Verifiche

| # | Punto r2 | Esito | Nota |
|---|---|---|---|
| R1 | Sottotitolo s1 «L'AI sembra gratis. Il conto, intanto, è già arrivato.» | OK | Identico in `slide.json` n. 1 e `testi.md`. «Qualcuno» compare una volta sola, nel titolo |
| R2 | Corpo s5 «Non so quanto incassa l'AI nel mondo. Nessun totale verificato: …» | OK | Identico nei due file |
| R2 | MISURA s5 «MISURA — spesa già fatta (bilanci)» | OK | Identico nei due file. La classe resta consuntivo |
| 3 | `conteggio-lettura.py` rieseguito | OK | s5 = 45 parole. Slide 253 + caption 141 = 394 → «Lettura: 47 secondi.». La caption riporta 47 e conta 922 caratteri |
| 3 | PNG s1 | OK | Il sottotitolo coincide con il testo. Titolo e scena sono invariati |
| 3 | PNG s5 | OK | Corpo e tasselli coincidono con il testo. Nessun dato inventato |
| — | PNG s7 | OK | In `build.py` cambia solo la larghezza del wrap del prompt (`BODY_W - 200`). «so?» non resta più da solo: ora la riga è «consuntivo o non lo so?». Testo, firma su 3 righe e riga fonti sono invariati |

Non ho trovato errori nuovi. La caption contiene «qualcuno lo sta già pagando», ma la caption non era nel perimetro e non è cambiata: resta come approvata in r2.

## Conformità

`python3 redazione/controllo_privacy.py kit/notizie-001` → «Nessun possibile dato personale trovato.» (exit 0).
- **Dati personali:** non ci sono privati. Compaiono solo i nomi della redazione e del Direttore, come autori. CHIUSO.
- **AI Act e trasparenza:** «Scritto da agenti AI, diretti da un umano» compare in s7 e in caption. CHIUSO.
- **Diritto d'autore e licenze:** il diff non introduce testi o immagini di terzi. CHIUSO.
- **Temi sensibili:** nessuno. CHIUSO.

## Riserve (restano quelle di r2, non bloccanti)

- Marchio e watermark: vanno aggiunti con `--marchio` quando l'asset sarà nel repository. Il testo non cambia.
- Gartner 2.746: va riletto sul comunicato del 12/11/2026.
- Animazione: se c'è, va verificata.

**APPROVED**
