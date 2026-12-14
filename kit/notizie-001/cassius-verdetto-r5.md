# Cassius, verdetto r5 sul kit Notizie #001 «Il conto» (formato «Muse»)

Data: 14/12/2026. Perimetro: solo le correzioni del verdetto r4 (`slide.json`, `testi.md` §«Titoli ed etichette…», PNG `slide/slide-2.png` e `slide/slide-3.png`). Nessuna ricerca web: le fonti erano già state verificate in r4.

## Verifiche

| # | Correzione r4 | Esito | Nota |
|---|---|---|---|
| 1 | s2, «PER CHI COSTRUISCE» diventa «SPESA AI MONDIALE · 2026 / 2.746 mld $ previsti» | OK | Il testo è uguale in `slide.json` (campo `etichette`), in `testi.md` r. 96 e nella PNG s2. Ora è fedele a Gartner (totale mondiale) |
| 2 | s2, «PER TE» diventa «PER TE, SPESSO / 0 €» | OK | Le tre sedi coincidono e il testo è coerente con «molti chatbot» del corpo |
| 3 | s3, unità «mld $» su entrambe le barre | OK | Le tre sedi coincidono. In PNG la barra della spesa AI è tratteggiata (PREVISTA) e quella militare piena (MISURATA). 2.746/2.887 = 95,1%, coerente con il 95% |
| 4 | Allineamento dei titoli di sezione | OK | `titolo` è valorizzato per s2, s4, s5 e s6. `testi.md` r. 98 elenca gli stessi |
| 5 | Nota sulla copertina (diritto d'autore e AI) | OK | `testi.md` r. 100 dichiara che l'immagine è generata dal Direttore con Muse e prevede l'etichetta AI di Instagram |

## Conformità

`python3 redazione/controllo_privacy.py kit/notizie-001` dà «Nessun possibile dato personale trovato.» (exit 0).
- **Dati personali:** nessun privato. CHIUSO.
- **AI Act e trasparenza:** s7 riporta «Scritto da agenti AI, diretti da un umano». La copertina generata è dichiarata nel paper e l'etichetta AI di Instagram è prevista. CHIUSO, a condizione che l'etichetta venga attivata davvero alla pubblicazione.
- **Diritto d'autore e licenze:** le fonti sono attribuite e l'origine della copertina è dichiarata. CHIUSO.
- **Temi sensibili:** nessuno. CHIUSO.

**APPROVED**
