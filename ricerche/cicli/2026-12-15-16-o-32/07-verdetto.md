# 07 — Verdetto del Revisore: «Il 16% o il 32%?» (STANDARD, 15/12/2026)

**Cassius (Visto) · 15 dicembre 2026 · ciclo `2026-12-15-16-o-32`**

Oggetto: `06-sintesi.md` (Filo), confrontata con `04-ricognizione.md` (con l'integrazione Istat), `05-numeri.md`, `calcoli.py` e il CSV in `dati/`. Ho verificato in modo indipendente sulle fonti primarie, senza rileggere solo i testi.

## Cosa ho rifatto alla fonte
- **CSV**: sha256 `367e8af1cec8d59fee98884ea253ca270cf94955b8d1d30aa231a6e22ad349df`, uguale a 04 e a 05. I 32 valori corrispondono alla tabella di 04. OBS_FLAG è vuoto ovunque, quindi Eurostat non segnala nessun flag «b» di rottura di serie.
- **API Eurostat** (isoc_eb_ai, oggi): `updated` 2026-06-15T11:00. IT GE10 6,17 / 5,05 / 8,2 / 16,4; UE27 7,65 / 8,06 / 13,48 / 19,95. Coincide con il CSV. Il 2026 non c'è ancora.
- **`python3 -I calcoli.py`**: l'output coincide riga per riga con quello riportato in 05 (diff vuoto).
- **Istat, Statreport ICT 2025** (PDF scaricato da me): sha256 `0717043a…110bf`, uguale a 04. Ho riletto 16,4 / 8,2 / 5,0, PMI 15,7, grandi 53,1, maggio-luglio 2025, 26.246 su 218.446, il glossario e la Figura 1. Il Prospetto 2 riporta l'intervallo di confidenza di 16,4: [15,5; 17,3].
- **Banca d'Italia, QEF 1009** (PDF scaricato da me): sha256 `8b216879…dc41`, uguale a 04. La data «03 giugno 2026» risulta dalla pagina della pubblicazione. Ho riletto il §2 e i §3-4 (effetti).
- **Eurostat news del 11/12/2025**: riletta. Il testo dice che la categoria «generating pictures, videos, sound/audio» è nuova nel questionario 2025 e non ha dati 2024.
- **Istat, «Imprese e ICT – Anno 2026»**: comunicato e Statreport_ICT2026.pdf, **pubblicati oggi, 15/12/2026**. PDF scaricato da me, sha256 `e7d6a759941f240f93d95f513232e5842970275833dab1a29df58d338ccffd65`. È il fatto nuovo di questo giro: vedi correzione 1.

## Tabella delle affermazioni

| # | Affermazione (06) | Classe | Fonte verificata | Esito | Nota |
|---|---|---|---|---|---|
| 1 | 16,4% imprese ≥10 addetti, 2025 (8,2 nel 2024; 5,0 nel 2023) | misura | Istat Statreport 2025, p. 2; Eurostat API 16,4 | OK | È ancora corretto come dato 2025, ma non è più il dato Istat più recente (corr. 1) |
| 2 | Istat 15/12/2025; Eurostat agg. 15/06/2026 | misura | data di pubblicazione Istat; `updated` dell'API | OK | — |
| 3 | Maggio-luglio 2025; «campione 26.246 imprese su 218.446» | misura | Istat 2025, nota metodologica | CORREGGERE | 26.246 è il campione teorico, 218.446 l'universo di selezione. I rispondenti utili sono 17.041 (64,9%) (corr. 7) |
| 4 | 32% ≥20 addetti «inizio 2026» (27% nel 2025); citazione QEF | misura | QEF 1009 §2, testo identico («portandosi…»). L'Introduzione dice «attestandosi» | OK | Consiglio: indicare «§2» come luogo della citazione |
| 5 | QEF 03/06/2026 | misura | pagina della pubblicazione: «03 giugno 2026» | OK | — |
| 6 | UE27 2025: 19,95 dataset, «20.0%» news, traduzione dichiarata | misura | API 19,95; news 11/12/2025 | CORREGGERE | La traduzione tronca a metà frase senza segnalarlo: manca «to conduct their business» (corr. 3). Istat 2026 riporta per lo stesso dato 19,9 (corr. 1) |
| 7 | Citazione QEF «secondo dati comparabili… media UE»; 3,55 arrotondato a 4 | misura | QEF §2 | OK | Il testo prosegue con «, e di quasi dieci punti rispetto alla Germania». Il taglio finale non sposta il senso. Consiglio: «[…]» |
| 8 | CHI PAGA: «licenze, formazione, tempo»; costo non nelle fonti | non-so | QEF §1, §3 | CORREGGERE | «Licenze, formazione, tempo» è un'ipotesi della redazione, non dichiarata come tale. Il QEF nomina i «costi di integrazione e riorganizzazione» (qualitativi, senza importo) (corr. 4) |
| 9 | CHI GUADAGNA: «un guadagno misurato non c'è nelle fonti lette» | ipotesi | QEF §3 | CORREGGERE | Il QEF contiene una misura con esito nullo: la stima DiD su un panel di circa 900 imprese (Invind 2022-26) non identifica effetti sistematici su fatturato per addetto, occupazione e investimenti, e il 70% degli adottanti dichiara nessun effetto sulla produttività finora. «Nessuna misura» e «misura che non trova effetti» sono due affermazioni diverse (corr. 4) |
| 10 | Grandi imprese e servizi; PMI 15,7, grandi 53,1 | misura | QEF §2; Istat 2025 | OK | — |
| 11 | Integrazione intensiva «rimane contenuta (5 per cento)» | misura | QEF §2, testo identico | OK | — |
| 12 | Tesi «perimetri diversi: soglia, periodo, indagine» | misura | Istat 2025, QEF | OK, da aggiornare | L'argomento del periodo cambia: oggi esiste un dato Istat riferito al 2026 (29,5%, maggio-luglio 2026). Restano diversi soglia, indagine e definizione; nel 2026 cambia anche la classificazione settoriale (Ateco 2025 / NACE Rev. 2.1) (corr. 1) |
| 13 | Bracketing del 32% sulle classi Eurostat 2025 | ipotesi | CSV | CORREGGERE | Confronta un dato «inizio 2026» con classi 2025. Con l'edizione 2026 l'Istat pubblica 10-49: 26,8; 50-99: 41,1; 100-249: 50,3; 250+: 68,0. Il bracketing va rifatto sul 2026 come ipotesi oppure tolto. Resta non ricomponibile (corr. 1) |
| 14 | Citazione Istat «Nel questionario Eurostat 2024… immagini, video, suoni, audio» | misura | Istat 2025, glossario | CORREGGERE | Nella fonte, dopo «parlato», c'è «(generazione del linguaggio naturale, sintesi vocale)». È omesso senza «[…]»: viola il §19 (corr. 2) |
| 15 | «Confermato da Istat (PDF primario, glossario e Figura 1): 7 tecnologie nel 2024, 8 nel 2025» | misura | Istat 2025; Istat 2026 nota vii («da 1 a 8»); news Eurostat | CORREGGERE (attribuzione) | Il PDF 2025 conferma l'aggiunta di una tecnologia ma non scrive «7» né «8». «8» è esplicito nell'Istat 2026 e nella news Eurostat; «7» viene dall'edizione 2024 (snippet in 04). Attribuire correttamente (corr. 6) |
| 16 | Nessuna nota formale di rottura di serie | misura | Istat 2025; CSV con OBS_FLAG vuoto | OK | Aggiungere il riscontro Eurostat: nessun flag «b» nel dataset |
| 17 | Effetto sull'UE27 2024-2025: «ipotesi, nota UE non letta» | ipotesi | news Eurostat 11/12/2025 | CORREGGERE (classe) | La news Eurostat dichiara che la categoria è nuova nel 2025, senza dati 2024: il cambio di definizione per l'UE27 è una **misura**. Resta non-so solo la sua entità (corr. 5) |
| 18 | x2,000; 3,55; 5,28; 14,23 / 27,62 / 53,09 | misura | CSV + ricalcolo mio | OK | Riga 12 della tabella: il divario 2024 è omogeneo dentro l'anno; a non essere omogenea è la variazione del divario 2024→2025 (corr. 8) |
| 19 | Non-so 4: «Edizione Istat 2026: non trovata alla data» | non-so | Istat, comunicato e PDF del 15/12/2026 | TOGLIERE / sostituire | Esiste, ed è pubblicata oggi: 29,5% ≥10 addetti nel 2026 (IC [28,2; 30,8]); UE27 dal 19,9% al 32,5% (corr. 1) |
| 20 | Non-so 5: esclusione dei servizi finanziari «dedotta» | non-so | codice Eurostat `C10-S951_X_K` (= esclusa K) | CORREGGERE | Chiudibile: l'esclusione è nel codice dell'aggregato Eurostat. Attenzione: nell'Ateco 2025 (Istat 2026) la lettera K indica telecomunicazioni e informatica. Nello strumento scrivere «servizi finanziari esclusi», non «K» (corr. 9) |
| 21 | Non-so 1, 2, 3 | non-so | QEF; Istat | OK | Onesti e classificati |
| 22 | Strumento in cinque domande | — | — | OK | Gratuito, nessuna leva ansiogena. Domanda 3: aggiungere «classificazione settoriale» (cambiata nel 2026) |

## Checklist del Visto (manuale §7 e voci 17-21)
Pertinenti a una sintesi di ricerca:
- 1 (numero con fonte e data): **NO**, perché il quadro delle fonti è incompleto (Istat 2026 assente) e c'è l'attribuzione errata alla riga 15.
- 2 (citazioni verificate alla fonte): **NO** (corr. 2 e 3).
- 3 (punto economico): presente, ma CHI GUADAGNA e CHI PAGA travisano la fonte (corr. 4).
- 4 (CHI RISCHIA e strumento): **SÌ**.
- 5 (riga del non-so classificata e onesta): **NO** (non-so 4 superato; non-so 5 chiudibile).
- 15 (correggibilità): **SÌ**.
- 16 (test del capo): **NO** finché la sintesi presenta il 16,4% come dato corrente il giorno in cui Istat pubblica il 29,5%.
- 17-18 (dati personali): **SÌ**. Solo aggregati di imprese; nominati solo gli autori del QEF nel loro ruolo, in 04.
- 19 (dataset con licenza e incroci dichiarati): **NO**. La sintesi non dichiara licenze né incroci (§20). Licenze verificate da me: Eurostat, riuso autorizzato con citazione della fonte, con obbligo di dichiarare traduzioni e modifiche; Istat, CC BY 4.0 (note legali Istat; non CC BY 3.0 IT come in 04); Banca d'Italia, pubblicazione online con ISSN e senza licenza aperta esplicita nel PDF, quindi citazione breve con attribuzione. Incroci: ciclo del 14/12, da dichiarare (corr. 10).
- 20 (citazioni fedeli e traduzioni dichiarate): **NO** (corr. 2 e 3).
- 21 (strumento gratuito): **SÌ**.

Non pertinenti, perché non è un post e non ha forma grafica: 6, 7, 8, 9, 10, 11, 12, 13. La voce 14 è questo verdetto.

## Conformità
`python3 redazione/controllo_privacy.py ricerche/cicli/2026-12-15-16-o-32/` → «Nessun possibile dato personale trovato».
- **Dati personali:** nessuno. Solo aggregati di imprese. CHIUSO.
- **AI Act e trasparenza:** documento interno, nessuna uscita pubblica. La riga di trasparenza sull'uso dell'IA va nel colophon del post derivato. CHIUSO per questo materiale.
- **Diritto d'autore e licenze:** APERTO. Licenze non dichiarate nella sintesi; traduzione Eurostat incompleta. Eurostat chiede di dichiarare chiaramente traduzioni e modifiche (corr. 3 e 10).
- **Temi sensibili:** nessuno. CHIUSO.

## Correzioni (le applica Filo; la 11 è di Pascal)
1. **Istat 2026, pubblicato oggi.** Dove: «Il fatto», «Il numero», «Cosa regge», Non-so 4, tabella. Cosa: integrare «Imprese e ICT – Anno 2026» (Istat, 15/12/2026, Statreport_ICT2026.pdf): 29,5% delle imprese ≥10 addetti nel 2026 (rilevazione maggio-luglio 2026; IC [28,2; 30,8]); UE27 dal 19,9% al 32,5%; PMI 28,7, 250+ 68,0; Ateco 2025 / NACE Rev. 2.1. Togliere il non-so 4. Riformulare la tesi: il periodo non separa più del tutto Istat 2026 e Invind inizio 2026; restano diversi soglia (10 contro 20), indagine e definizione, e nel 2026 cambia la classificazione settoriale. Rifare il bracketing sulle classi Istat 2026 (ipotesi) oppure toglierlo. Il 2026 non è in Eurostat: dichiararlo e non calcolare differenze 2026-2025 nel CSV. Perché: un numero superato presentato come corrente fallisce il test del capo. Il titolo «16% o 32%» va rivalutato: è una scelta che spetta al Direttore, non a me.
2. **Citazione Istat (glossario 2025).** Dove: «Il confronto 2024 → 2025». Cosa: ripristinare «(generazione del linguaggio naturale, sintesi vocale)» dopo «parlato», oppure segnare «[…]». Perché: §19, nessuna omissione silenziosa. Fonte: Statreport_ICT2025.pdf, glossario.
3. **Traduzione Eurostat.** Dove: «Paragone dichiarato». Cosa: tradurre anche «to conduct their business» («per svolgere la propria attività») oppure chiudere con «[…]». Perché: §19, e la licenza Eurostat chiede di dichiarare le modifiche. Fonte: news 11/12/2025.
4. **Punto economico.** Dove: CHI PAGA e CHI GUADAGNA; tabella, righe 13-14. Cosa: in CHI PAGA, «licenze, formazione, tempo» va marcato come ipotesi della redazione; aggiungere che il QEF indica, in modo qualitativo, «costi di integrazione e riorganizzazione» che «possono emergere prima dei benefici»; l'importo resta non-so. In CHI GUADAGNA, sostituire «un guadagno misurato non c'è» con: le stime QEF (DiD, circa 900 imprese, Invind 2022-26) non identificano effetti sistematici su fatturato per addetto, occupazione e investimenti; il 70% degli adottanti dichiara nessun effetto sulla produttività finora; gli autori avvertono che l'orizzonte è breve. Classe: misura (esito nullo, con cautele). Fonte: QEF 1009, §1 e §3.
5. **UE27.** Dove: «Il confronto 2024 → 2025», tabella riga 10. Cosa: il cambio di definizione per l'UE27 passa a misura (news Eurostat: categoria nuova nel 2025, senza dati 2024); resta non-so la sua entità.
6. **Attribuzione 7/8 tecnologie.** Dove: «Il confronto 2024 → 2025», tabella riga 7. Cosa: «aggiunta di una tecnologia: Istat 2025 (glossario, Figura 1); 8 tecnologie: Istat 2026 (nota vii) e news Eurostat; 7 nel 2024: edizione Istat 2024».
7. **Campione Istat.** Dove: «Il numero». Cosa: «campione teorico 26.246 imprese (rispondenti utili 17.041, 64,9%), universo di selezione 218.446». Fonte: Istat 2025, nota metodologica.
8. **Divario 2024.** Dove: tabella riga 12. Cosa: «5,28 nel 2024 (omogeneo nell'anno; la variazione 2024→2025 del divario non è omogenea)».
9. **Servizi finanziari.** Dove: Non-so 5, strumento, domanda 2. Cosa: chiudere il non-so con il codice Eurostat `C10-S951_X_K`; nello strumento scrivere «servizi finanziari esclusi», senza la lettera K, che nell'Ateco 2025 indica un'altra sezione.
10. **Licenze e incroci (voci 19-20).** Dove: in fondo alla sintesi. Cosa: elenco delle fonti con licenza (Eurostat: riuso con citazione e dichiarazione delle modifiche; Istat: CC BY 4.0; Banca d'Italia: citazione con attribuzione), data di accesso, hash dei file, e incroci dichiarati (ciclo 14/12).
11. **Pascal, 05 e calcoli.py.** Dove: riga 3 di 05; blocco 6c dello script; «Cosa i numeri NON dicono», primo punto. Cosa: allineare a «NON OMOGENEO (confermato: Istat 2025 e news Eurostat)», rieseguire e riportare l'output. Facoltativo: annotare in S1 che l'Istat pubblica gli intervalli di confidenza (2025 [15,5; 17,3]; 2026 [28,2; 30,8]), anche se il CSV non li riporta. Perché: oggi 05/script e 06 si contraddicono.

Consigli non bloccanti: aggiungere «§2» alla citazione QEF; segnare «[…]» alla fine della citazione «quattro punti»; mettere in un registro, come non-so, il 19,9 dell'Istat 2026 contro il 19,95 / 20,0 di Eurostat (arrotondamento, ipotesi).

**EDITABILE**

## Round 2 (15/12/2026, ultimo ammesso)

Ho ricontrollato solo le correzioni e la coerenza tra 05 e 06.
- **Correzioni 1-10 (06, Filo): applicate.** I valori Istat 2026 in 06 coincidono con quelli che ho verificato sul PDF (sha256 `e7d6a759…ffd65`): 29,5 [28,2; 30,8]; PMI 28,7; 250+ 68,0; UE27 19,9 → 32,5; classi 26,8 / 41,1 / 50,3 / 68,0. Il non-so 4 vecchio è tolto e la tesi è riformulata (soglia, indagine, definizione, classificazione). Il bracketing è rifatto sul 2026 come ipotesi. La citazione del glossario è integra. La traduzione Eurostat è completa e dichiarata. CHI PAGA e CHI GUADAGNA sono fedeli al QEF §1 e §3. Il cambio di definizione per l'UE27 è classificato come misura e la sua entità come non-so. L'attribuzione 7/8 è corretta, così come il campione teorico e i rispondenti, la riga del divario 2024 e i servizi finanziari esclusi (codice `C10-S951_X_K`, senza la lettera K nello strumento). Le licenze, gli hash e gli incroci sono dichiarati. «§2» e «[…]» sono recepiti.
- **Correzione 11 (05 e calcoli.py, Pascal): applicata.** `python3 -I calcoli.py` termina con rc=0, sha256 del CSV OK, e il diff con l'output riportato in 05 è vuoto. La riga 3, il blocco 6c e il primo punto di «Cosa i numeri NON dicono» dicono «NON OMOGENEO (confermato)», come 06. S1 riporta gli intervalli di confidenza Istat.
- **Coerenza 05/06:** non ci sono contraddizioni. 05 lavora sul CSV Eurostat, che non ha il 2026, e lo dichiara (6c, punto 2). 06 usa i valori Istat 2026 come citazioni, senza calcoli. Il bracketing di 05 (classi Eurostat 2025, riferito al 16,4) e quello di 06 (classi Istat 2026) hanno perimetri diversi e ciascuno dichiara il proprio.
- **Ricalcolo Istat 2026 chiesto nel blocco «Aperto»: non necessario.** 06 non contiene nessuna grandezza derivata dal 2026, solo valori pubblicati e citati. Basta segnalarlo come aperto e non bloccante. Se in futuro si vuole la differenza Italia-UE27 2026, va calcolata solo su fonte Istat, in un ciclo successivo.
- **Conformità:** `controllo_privacy.py` restituisce «Nessun possibile dato personale trovato». Dati personali: CHIUSO. AI Act e trasparenza: CHIUSO per questo materiale; la riga di trasparenza va nel colophon del post. Diritto d'autore e licenze: CHIUSO (corr. 3 e 10 applicate). Temi sensibili: CHIUSO.

Note non bloccanti, da applicare a cura di Filo:
- (a) Nell'intestazione di 06 sostituire «Calcoli: da rifare a cura di Pascal prima della pubblicazione» con «Calcoli: Pascal (05, verificati da Cassius al round 2)».
- (b) Nel blocco «Aperto» sostituire «Pascal ricalcola 05 con i dati Istat 2026» con «eventuale differenza IT-UE27 2026 su fonte Istat: ciclo successivo, non bloccante». Togliere anche «ed etichetta la riga 3», già fatto.
- (c) Nel bracketing, aggiungere che 32 sta anche sotto la classe 50-99 (41,1).
- La scelta del titolo resta al Direttore.

**APPROVED**
