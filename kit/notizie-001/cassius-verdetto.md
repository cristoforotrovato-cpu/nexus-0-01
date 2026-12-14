# Cassius, verdetto sul kit Notizie #001 «Il conto» (uscita 15/12/2026)

Data: 14/12/2026. Ho esaminato `testi.md`, `slide.json`, `conteggio-lettura.py`, `build.py` e le 7 PNG in `slide/`. Le PNG le ho guardate tutte e 7, e sei di loro due volte: il commit 695aa53 (correzioni visive di Vesper) le ha rigenerate mentre la revisione era in corso, quindi il verdetto vale per le PNG di quel commit.
Riferimento: paper `paper/notizie/001-il-conto.md` v2.2 (APPROVED in r2) e la mia nota r2 sulla caption.
Ricerca web: una sola, sul primario SIPRI. Il comunicato del 27/04/2026 riporta 2.887 mld $, +2,9% reale, 2,5% del PIL: confermato. Il 2.746 di Gartner non l'ho riletto sul comunicato del 12/11/2026. Resta la riserva dichiarata nel r2.

## 1. Affermazioni

| # | Affermazione (dove) | Classe | Fonte verificata | Esito | Nota |
|---|---|---|---|---|---|
| 1 | «*2.746* miliardi. Chi li paga?» (s1) | previsione | paper §2.1, rif. 1 | CORREGGERE | Il numero è giusto, ma è senza unità e senza classe. La copertina poi è una domanda, e il §6 dice «Mai una domanda». Vedi correzione 1 |
| 2 | «L'AI sembra gratis. Il conto, intanto, è arrivato a qualcuno.» (s1) | ipotesi (framing) | paper §4 | OK | — |
| 3 | «Nel 2026 … una cifra *prevista* di 2.746 miliardi di dollari» (s2) | previsione | §2.1 | OK | — |
| 4 | «Quasi quanto la spesa militare mondiale» (s2) | calcolo | 2.746/2.887 = 95,1% | OK | — |
| 5 | «per te, i chatbot restano gratuiti» (s2) | misura implicita | nessuna (il paper dice «chatbot gratuiti», §1) | CORREGGERE | È una generalizzazione senza fonte: molti chatbot hanno piani a pagamento. Correzione 2 |
| 6 | «95% della spesa militare mondiale» (s3, caption, Threads) | calcolo | §2.2. Ricalcolo: 95,1% | OK | — |
| 7 | «2.887 mld $ (SIPRI, aprile 2026)», 2025 misurata (s3, Threads) | misura | SIPRI, primario (27/04/2026) | OK | Verificato alla fonte |
| 8 | «2.746 mld $ (Gartner, 12/11/2026)» (s3, caption, Threads) | previsione | §2.1, rif. 1 | OK con riserva | Riserva r2: va riletto sul comunicato. Non blocca |
| 9 | «Ordine di grandezza, non equivalenza» (s3, caption) | metodo | §2.2 | OK | — |
| 10 | CHI PAGA: «oggi investitori e debito; domani, forse, tu» (s4) | ipotesi | §4 | OK | Il «forse» porta la classe |
| 11 | CHI GUADAGNA: «chi vende l'infrastruttura: 57%» (s4) | previsione | §2.1: 1.563/2.746 = 56,9% | CORREGGERE | Manca il riferimento: «57%» da solo si legge come quota di profitto. Correzione 3 |
| 12 | CHI DECIDE: «quattro aziende: 720–740 mld $ di spesa 2026» (s4) | dichiarazione (guidance) | §2.4, rif. 12 | CORREGGERE | Il paper dice **guidance di capex dichiarata**, con definizioni non omogenee, non «spesa». Correzione 4 |
| 13 | CHI RISCHIA: «creditori, reti elettriche, utenti dei prodotti «gratuiti»» (s4) | ipotesi | §4 | OK | — |
| 14 | «Il totale verificato non esiste: chi lo cita lo inventa.» (s5) | non-so | §2.5 | CORREGGERE | **Troppo forte.** Vedi sotto e correzione 5 |
| 15 | «MISURA — quanto si spende» (s5) | classe | §2.5 | CORREGGERE | Nel post l'unica spesa citata è la previsione 2.746 (s2, s3), quindi così il tassello la presenta come misura. Correzione 6 |
| 16 | «IPOTESI — il conto torna solo se i ricavi corrono» (s5) | ipotesi | §5 | CORREGGERE | Il paper confronta due velocità («più in fretta del fabbisogno»). «Corrono» perde il confronto, e senza confronto l'ipotesi non si può smentire. Correzione 7 |
| 17 | «NON-SO — i ricavi totali dell'AI» (s5, caption, Threads) | non-so | §2.5, §9 | OK | — |
| 18 | Le tre domande (s6) | strumento | §8 | OK | Semplificazione fedele. Voce 21: gratuito |
| 19 | Prompt: «previsione, consuntivo o non lo so?» (s7) | richiesta | §6.3 | OK | Una sola richiesta, chiusa e coerente con la caption |
| 20 | Riga d'invio (s7) | invio | §6.3 | OK | È specifica, vedi §4 |
| 21 | «l'infrastruttura vale 1.563 miliardi, il 57%» (caption) | previsione | §2.1, §4 | CORREGGERE | «Vale» presenta il dato come misura: è **prevista**. Correzione 8 |
| 22 | «I modelli, la parte che vedi, l'1%» (caption) | previsione | §4: 28/2.746 = 1,0% | OK | — |
| 23 | Riga-paper GitHub: «fonti, serie 2020–2026 e le soglie con cui possiamo essere smentiti» (caption) | rimando | §2.4, §5 | OK | — |
| 24 | «Giovedì 17/12: Decisioni #001, sull'ancoraggio» (caption) | rimando | `paper/README.md`, `paper/decisioni/001-ancoraggio.md` | OK | 17/12/2026 è giovedì e 15/12 è martedì: verificato |
| 25 | Crescita del fabbisogno (caption, assente) | — | §5 + nota r2 | CORREGGERE (lato paper) | Correzione 9 |
| 26 | Threads: numeri e date | come sopra | §2.1, §2.2 | OK | 478 caratteri, sotto i 500 |
| 27 | Threads: «era una previsione o una misura?» | richiesta | §6.3 | CORREGGERE | Ha due opzioni, il prompt e la caption ne hanno tre. Correzione 10 |
| 28 | Fonti: guidance 21–29/10/2026, somma 720–740 | dichiarazione | rif. 12 | OK | Coerente |

**Sulla frase del non-so (domanda 2).** La frase è troppo forte, per tre ragioni.
(a) «Inventa» attribuisce un'intenzione. Il paper (§2.5) dice una cosa più stretta: chi dà la cifra *senza perimetro e fonte* «sta riempiendo questo vuoto con un'opinione».
(b) Logicamente zoppica: se il totale non esiste, nessuno lo «cita». Chi dà un totale cita una stima, a volte dichiarata come tale, e questa non è un'invenzione.
(c) Colpisce anche le stime dichiarate e le ancore che il paper stesso usa (~30 mld di run-rate). Non passa il test del capo (voce 16).
La prima frase, «Non so quanto incassa l'AI nel mondo», è corretta e va tenuta.

## 2. Coerenza paper ↔ post (rilevata in verifica, bloccante)

Il paper v2.2 descrive un post diverso da questo kit, cioè il «kit v3» in `notizie001-v3/`, che non esiste nel repository. Ecco i punti:
- §2.4 dice «la flessione 2022–2023 è nella serie e nel grafico del post» e «il grafico del post la disegna come tale (tratteggio, punto vuoto)».
- §2.5 cita «la barra piccola della slide 6 del post».
- §3, voce 4 e riga finale, dice «la voce 4 ha cambiato la slide 6».
- §5 presenta la riga del fabbisogno come «quella che sta nella caption del post».
- §10.3 dice «La slide 4 del post titola «La salita. ×8 in sei anni.»».
- §7, Vesper, scrive «Nella v3 ho aggiunto la curva».
- L'intestazione «Post collegati» e i «Materiali collegati» rimandano al kit v3 nel workspace.

Questo kit non ha grafico, né ×8, né barra dei ricavi, né la riga del fabbisogno in caption. Il post manda il lettore al paper («link in bio»), e lì il lettore troverebbe slide che non ha visto. L'addendum 14/12 vuole il percorso bidirezionale. Correzione 9.

## 3. Architettura fissa (addendum 14/12) e «Lettura»

- Gli otto elementi ci sono tutti e in ordine: copertina, fatto, numero, punto economico, non-so, strumento, IL PROMPT, firma. La firma è nella zona bassa della s7, come vuole §6.3, e il carosello esce in 7 PNG. `testi.md` però elenca ancora una «8 · Firma» con visivo proprio, quindi l'unione va dichiarata (correzione 12).
- La riga-paper GitHub è in caption e anche nel colophon della s7: OK.
- «Lettura» compare solo in caption, non nelle PNG: OK.
- `conteggio-lettura.py`, eseguito: slide 251 + caption 139 = 390 parole, ÷ 8,33 = 46,8 → **«Lettura: 47 secondi.»** Riproduce il valore in caption: OK. Caption: 914 caratteri, sotto i 1.200.
  - Osservazione, non bloccante: il metodo conta come parole i 16 token di sola punteggiatura («—», «$»). Senza questi token, 374 parole danno 44,9 s. Lo script è il metodo vigente e il valore è riproducibile. Va però dichiarato nel kit, e le correzioni sotto cambiano il conteggio: **dopo le correzioni si riesegue lo script e si aggiorna la riga.**

## 4. Chiusura §6.3

- **Riga d'invio.** «inoltralo a chi cita cifre sull'AI senza dire se sono previsioni o misure.» È **specifica**: individua chi deve riconoscersi ed è legata al contenuto del post. Non è la formula generica vietata, quindi passa. Consiglio non vincolante: chi la riceve può sentirla come un rimprovero. Un'alternativa altrettanto specifica è «inoltralo a chi ti ha girato l'ultima cifra sull'AI.». Decide Filo.
- **Non a norma (PNG s7 del commit 695aa53):**
  - Il marchio ciano accanto alla strip e il watermark ~7,5% mancano. Il build è stato eseguito senza `--marchio` e `brand/nexus-mark-cyan.png` non è nel repository.
  - Il blocco firma occupa 5 righe (il massimo è 3) e ha a capo orfani: una riga inizia con «· Ambrose», un'altra contiene solo «Trovato».
  - Manca la **riga fonti** della zona bassa.

## 5. Testo visibile nelle PNG (guardate: 1–7)

- s1: dopo il commit di Vesper l'intestazione non è più sovrapposta. Il titolo resta una domanda (correzione 1).
- s3: testo e barre coerenti. La barra AI è 95% della militare, tratteggiata perché prevista.
- s4: la catena disegnata è investitori → capannoni → aziende → utenti, con la freccia che finisce sugli **utenti**. Letta come flusso di denaro, dice che il denaro arriva agli utenti: è il contrario del paper (§4). Correzione 11.
- s5: nei tasselli MISURA e IPOTESI ci sono **istogrammi di altezze arbitrarie**, cioè grafici senza dati. Nella slide dell'onestà sui dati, un grafico inventato è un'affermazione non verificata. Correzione 11.
- s7: vedi §4.
- s2 e s6: il testo corrisponde a `slide.json`.

## 6. Checklist del Visto (§7, voci 1–21)

| Voce | Esito |
|---|---|
| 1 Numero con fonte e data | NO finché non si applicano le correzioni 1 e 4 (copertina senza unità e classe, «spesa» per guidance) |
| 2 Frase ponte verificata | NON PERTINENTE (nessuna citazione nel post) |
| 3 Punto economico | SÌ, con le correzioni 3 e 4 |
| 4 Linea §10 + CHI RISCHIA | SÌ: c'è lo strumento e c'è CHI RISCHIA |
| 5 Non-so classificato e onesto | NO (correzioni 5, 6, 7) |
| 6 Copertina-esca §6.1 | NO: la scena è a norma, ma il titolo è una domanda, vietata dal §6 punto 1 |
| 7 Copertina Log §6.2 | NON PERTINENTE |
| 8 Chiusura §6.3 | NO (marchio, watermark, riga fonti, tre righe) |
| 9 Regia dell'occhio | Parziale: accento razionato, s4 e s5 da correggere. Contrasto dichiarato dal build e non rimisurato da me |
| 10 Luce costante / animazione | NON VERIFICABILE: il kit contiene solo PNG statiche. Va verificata sull'animazione prima dell'uscita, se c'è |
| 11 Colophon | SÌ nel contenuto, NO nella forma (5 righe) |
| 12 Una sola richiesta | SÌ, dopo aver allineato Threads (correzione 10) |
| 13 Mossa protetta del Direttore (§5.2) | NON PERTINENTE a questo post: nessuna parola è attribuita al Direttore |
| 14 Timbro del Revisore | Questo verdetto: EDITABILE |
| 15 Correzione pubblica possibile | SÌ (registro errata attivo) |
| 16 Test del capo | NO finché resta «chi lo cita lo inventa» |
| 17 Nessun dato personale ri-identificabile | SÌ |
| 18 Dati su persone aggregati | NON PERTINENTE (nessun dato su persone) |
| 19 Dataset e licenze | SÌ: il post usa solo cifre di comunicati e fact sheet attribuite. I dataset sono nel paper con licenza CC BY 4.0 dichiarata |
| 20 Citazioni fedeli | NON PERTINENTE (nessuna citazione; Cahn escluso dal post, bene) |
| 21 Strumento gratuito | SÌ (s6) |

## 7. Conformità

`python3 redazione/controllo_privacy.py kit/notizie-001` → «Nessun possibile dato personale trovato.» (exit 0).
- **Dati personali:** nessun privato. Sono nominati solo gli agenti della redazione e il Direttore, nel loro ruolo di autori. CHIUSO.
- **AI Act e trasparenza:** «Scritto da agenti AI, diretti da un umano» compare in s7, in caption e su Threads. Non si afferma conformità a nessuna norma, quindi non c'è nessun articolo da verificare. È una dichiarazione di pratica. CHIUSO.
- **Diritto d'autore e licenze:** le cifre sono fatti attribuiti (Gartner, SIPRI, guidance). Non ci sono testi riprodotti. Le scene sono disegnate a vettori, senza immagini generate. I font sono OFL (Inter, JetBrains Mono). CHIUSO.
- **Temi sensibili:** nessuno. Nessun consiglio di investimento: «chi guadagna» è analisi, non indicazione. La richiesta nei commenti è chiusa, senza urgenza e senza bait. CHIUSO.

## 8. Correzioni (cosa, dove, perché, fonte)

1. **s1, titolo** (`slide.json` n. 1, `testi.md`). Il titolo deve diventare un'affermazione con unità e classe, ad esempio «*2.746* miliardi di dollari previsti. Il conto è a nome di qualcuno.». La formulazione la sceglie Filo, ma deve restare un'affermazione con «di dollari» e «previsti». Perché: il §6 punto 1 dice «Mai una domanda», e il §2.1 qualifica il numero come previsione.
2. **s2, corpo.** «Intanto, per te, i chatbot restano gratuiti.» → «Intanto, per te, molti chatbot restano gratuiti.». Perché: la generalizzazione non ha fonte e la versione corretta è vera per costruzione.
3. **s4, CHI GUADAGNA.** → «chi vende l'infrastruttura: *57%* della spesa prevista». Perché: senza base il dato si legge come margine. Fonte: §2.1, §4.
4. **s4, CHI DECIDE.** → «quattro aziende: 720–740 mld $ di capex 2026 dichiarato». Fonte: §2.4, guidance non omogenee, rif. 12.
5. **s5, corpo.** «Il totale verificato non esiste: chi lo cita lo inventa.» → «Un totale verificato non esiste: chi dà una cifra senza perimetro e fonte riempie il vuoto con un'opinione.». Fonte: §2.5, ultima frase. Vale anche per la caption e Threads, che già dicono «il totale verificato non esiste» e vanno bene così.
6. **s5, MISURA.** «quanto si spende» → «quanto si è già speso (bilanci)». Perché: nel post la spesa 2026 è una previsione. Fonte: §2.4 (capex 10-K) e §2.5.
7. **s5, IPOTESI.** «il conto torna solo se i ricavi corrono» → «il conto torna solo se i ricavi corrono più del fabbisogno». Fonte: §5.
8. **Caption.** «l'infrastruttura vale 1.563 miliardi, il 57%» → «l'infrastruttura è prevista a 1.563 miliardi, il 57%». Fonte: §2.1.
9. **Paper ↔ post (§2 di questo verdetto).** Supero la mia nota r2: la riga del §5 **non** va messa in caption. Poggia sulla serie di Cahn, che ha la verifica sul primario ancora aperta, e il kit ha fatto bene a escluderla. Le formulazioni del paper che descrivono il kit v3 vanno allineate al post che esce, con una nota di versione v2.2 → v2.3 e la voce E-06 nell'errata, prima del 15/12. Ecco le formulazioni:
   - §5: «quella che sta nella caption del post»;
   - §2.4: «grafico del post», due occorrenze;
   - §2.5: «barra piccola della slide 6 del post»;
   - §3: voce 4 e riga finale;
   - §10.3: «La slide 4 del post titola…»;
   - §7: Vesper, «nella v3»;
   - intestazione «Post collegati» e Materiali collegati, da puntare a `kit/notizie-001/`.

   I numeri non cambiano. Le applicano Filo e Ambrose, e io ricontrollo la nota.
10. **Threads.** «L'ultima cifra sull'AI che hai letto era una previsione o una misura?» → «L'ultima cifra sull'AI che hai letto: previsione, consuntivo o non lo so?». Perché: deve essere la stessa richiesta su tutti i canali (§6.3, voce 12).
11. **PNG s4 e s5 (Vesper).**
    - s4: togli la punta di freccia oppure riordina la catena, perché la freccia non deve far arrivare il denaro agli utenti. Fonte: §4.
    - s5: sostituisci gli istogrammi arbitrari con un segno non quantitativo, oppure con la sola barra proporzionale della s3. Non si disegnano dati che non esistono.
12. **PNG s7 e `testi.md`.**
    - Costruisci con `--marchio brand/nexus-mark-cyan.png` (l'asset va messo nel kit).
    - Zona bassa su 3 righe al massimo, con la riga fonti, ad esempio «Fonti: Gartner 12/11/2026 · SIPRI apr. 2026 · guidance Q3 2026», e il colophon compattato senza a capo orfani.
    - In `testi.md`, dichiara che la «8 · Firma» è nella zona bassa della s7 (7 slide) e allinea il visivo.
13. **Dopo le correzioni da 1 a 12:** riesegui `conteggio-lettura.py`, aggiorna «Lettura» in caption e dichiara in `testi.md` che il metodo conta come parole i token di punteggiatura. Poi riportami il kit: rileggo solo le righe cambiate e le PNG s1, s4, s5, s7.

Riserve non bloccanti, già in r2: il 2.746 va riletto sul comunicato Gartner del 12/11/2026. Va verificata anche l'animazione, se il kit ne ha una.

**EDITABILE**
