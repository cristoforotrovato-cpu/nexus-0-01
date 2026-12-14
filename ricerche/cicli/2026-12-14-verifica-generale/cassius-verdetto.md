# Verdetto del Revisore — verifica generale dei tre paper pubblicati

**Cassius (Visto) · 14 dicembre 2026 · ciclo `2026-12-14-verifica-generale`**

Perimetro: verifica alla fonte dei tre paper pubblicati e conformità. I paper non sono stati toccati. Budget dichiarato (manuale §12): 15 ricerche web su 15, più un controllo che non conta come ricerca, cioè lo scaricamento del dataset di Mathur et al. al commit fissato e il suo riconteggio indipendente.

**Limite del ciclo, dichiarato.** Da questa sessione non si riesce ad aprire direttamente le pagine primarie su questi domini: gartner.com, dcahn.substack.com, techcrunch.com, arxiv.org, pubsonline.informs.org ed eprints.soton.ac.uk (DNS non risolto, fuori dai domini consentiti). Dove il primario non si raggiungeva, la verifica si è fermata alla scheda del motore di ricerca (abstract o estratto del primario) oppure a una fonte secondaria. Lo segnalo riga per riga. Un'affermazione centrale verificata solo su secondaria non riceve OK pieno.

Esito dello script: `python3 redazione/controllo_privacy.py paper verifica-rcd` → «Nessun possibile dato personale trovato.» (exit 0).

Effetto collaterale, dichiarato. Rieseguire `annesso-computazionale-pascal.py` crea `paper/notizie/dati/annesso-risultati-pascal.json`. Il file non era tracciato: l'ho spostato nello scratchpad e nel repository non resta nulla di mio, tranne questo verdetto.

---

## 1. Notizie n. 001 — «Il conto» (v2.1)

| # | Affermazione | Classe | Fonte verificata | Esito | Nota |
|---|---|---|---|---|---|
| N1 | Spesa AI 2026 **2.746 mld $** (Gartner, 12/11/2026); 2027 **4.050**, +47,5%; infrastruttura 59% nel 2027 | misura (di una previsione) | Scheda di ricerca del comunicato Gartner 12/11/2026 (titolo identico); riprese AA e CXOToday: 2027 «~4 trilioni, +47,5%», infrastruttura 2027 «2,4 trilioni, +53% sul 2026» | OK, con riserva | Il primario non si apre da questa sessione. Coerenza aritmetica: 4.050/1,475 = 2.746; 2.397/1,53 ≈ 1.567, compatibile con 1.563. Il 2.746 non è leggibile testualmente: prima della release va riletto sul comunicato |
| N2 | Traiettoria Gartner: «rivista al rialzo **quattro volte**», «**in undici mesi**», «**+8,7%**» (Riassunto, Abstract, §2.1, §5 S2) | misura | Comunicati del 15/01, 19/05 e 16/09/2026 (titoli e cifre confermati in ricerca); script dell'annesso rieseguito | **CORREGGERE** | Le edizioni sono quattro, le revisioni tre. Dal 15/01 al 12/11 passano 301 giorni (9,9 mesi), non undici. 2.746/2.527,8 = +8,63%, cioè **+8,6%**, non 8,7. Lo stesso §10.4 del paper dice 8,63% e 301 giorni: il paper contraddice sé stesso |
| N3 | Spesa militare mondiale 2025 **2.887 mld $**, +2,9% reale, 2,5% del PIL, undicesimo anno di crescita; il 2024 rideterminato al 2,4% | misura | SIPRI, Fact Sheet aprile 2026 e comunicato stampa (sipri.org) | OK | 2.746/2.887 = 95,1%: il «95%» regge |
| N4 | Cahn, «AI's $1.5T Question» (8/7/2026): ~1.500 mld di fabbisogno di vita utile per la sola annata 2026; capex ~750; ~3.000 cumulato. Citazione tradotta tra caporali | misura (calcolo argomentativo) + citazione | **Primario non raggiunto.** Le secondarie trovate (TechCrunch via scheda, aiweekly, remio, aitoolsrecap) riportano la cornice «1,5T di spesa, 3T di ricavi», cioè proprio la lettura che il paper dichiara errata; un podcast del 5/8/2026 attribuito a Cahn parla di «$4 trillion» | **CORREGGERE (verifica da completare)** | È l'errata centrale del paper e contraddice la stampa: va riletta sul testo di Cahn da un ambiente che lo raggiunga, con la frase originale inglese accanto alla traduzione. La citazione «se vuoi il totale…» è una traduzione **non dichiarata** (voce 20) |
| N5 | Serie Cahn: «**AI's $840B question**» (giugno 2025) come titolo | citazione (titolo) | Secondarie: a giugno 2025 Cahn stima che il «$600B question» sia diventato ~840 mld, a condizione di un run-rate NVIDIA ~210 mld; la stima compare a quanto risulta in «Why AI Labs Are Starting to Look Like Sports Teams» (Substack, 17/6/2025) | **CORREGGERE** | Il numero ha riscontro (secondario); il **titolo virgolettato no**. Va citato il testo vero, con la condizione dei 210 mld dichiarata |
| N6 | «Il fabbisogno **raddoppia a ogni annata**» (§5, caption); «circa un raddoppio a passo annuo **nelle ultime due annate**» | ipotesi su misura | Serie del paper: 200 → 600 → 840 → 1.500 | **CORREGGERE** | I passi sono ×3,0, ×1,4 e ×1,79. La media geometrica su tre annate è ×1,96 (×7,5 complessivo) e regge solo come media. Le ultime due annate danno ×1,58 l'anno, non un raddoppio. Forma corretta: «quasi raddoppia in media annua (×7,5 in tre annate), con un passo di ×1,4 nel 2025» |
| N7 | Anthropic, 424B4 (novembre 2026): ricavi GAAP 4,6 mld nel 2025; 33,2 mld nei primi nove mesi del 2026; run-rate auto-definito | misura (deposito SEC) | Analisi terza del 424B4 (sec-api.io, 19/11/2026): consumi 26,3 + abbonamenti 6,9 = 33,2; Reuters/TNW sul 2025 «quasi 4,6 mld» | OK, con riserva | Su EDGAR non sono arrivato: il riscontro passa da un'analisi terza coerente |
| N8 | OpenAI: run-rate >20 mld a fine 2025 (6 nel 2024, 2 nel 2023), post di S. Friar del 18/1/2026, titolo «A scorecard for the AI age» | misura (dichiarazione aziendale) + titolo | Reuters (ripreso da Yahoo e The Star): cifre e data confermate | Cifre OK · titolo **CORREGGERE** | Nessuna fonte trovata riporta il titolo citato. Ricordo come titolo «A business that scales with the value of intelligence», ma non l'ho verificato: va controllato su openai.com prima di mantenere il virgolettato |
| N9 | NVIDIA Data Center FY2026 193,7 mld (89,7% dei ricavi) | misura | Non riverificata con ricerca (il budget è andato ai numeri del titolo). Il CSV del paper è coerente e la somma trimestrale che ricordo dà 193,7 | OK (non riverificata in questo ciclo) | — |
| N10 | Annesso §10 (moltiplicatori ×8,19–×8,42, griglia di sensibilità, copertura 6/8/10%) | misura (calcolo) | Script `annesso-computazionale-pascal.py` e `annesso-verifica-cassius.py` rieseguiti sui CSV pubblicati | OK | I valori si riproducono. Restano le incongruenze di N2 nel corpo del testo, non nell'annesso |
| N11 | Zephyr (§7): «95 centesimi per ogni **euro** di armi» | ipotesi (riflessione) | Le grandezze sono in dollari | CORREGGERE (minore) | «per ogni dollaro» |

**Conformità — Notizie 001**
- **Dati personali:** script pulito. Nominati solo personaggi pubblici nel loro ruolo (S. Friar come CFO, D. Cahn come investitore) e il Direttore. Nessun privato. CHIUSO.
- **AI Act e trasparenza:** colophon e riga finale dichiarano la scrittura da agenti AI sotto direzione umana (scelta della carta, art. 50(4) AI Act, in applicazione dal 2/8/2026). Nessuna immagine nel paper. CHIUSO.
- **Diritto d'autore e licenze:** il dataset CC BY 4.0 ha README e licenze per fonte. I valori dell'AI Index (report CC BY-ND) sono riprodotti come fatti, senza figure derivate: accettabile e dichiarato. **Aperto:** la citazione di Cahn è tradotta senza dichiararlo (voce 20).
- **Temi sensibili:** nessuno dei temi del §4.1–4.5. §4.7: il paper non dà consigli di investimento (consiglio, non obbligo: una riga che lo dichiari accanto alle soglie S1/S2). CHIUSO.

**Checklist del Visto (voci pertinenti):** 1 fonte e data per ogni numero ✗ (N2, N5) · 2 citazioni verificate alla primaria ✗ (N4, N5, N8) · 3 punto economico ✓ (§4) · 4 linea §10 e CHI RISCHIA ✓ · 5 riga del non-so ✓ (§9) · 11 colophon ✓ · 14 timbro: questo · 15 correzione in pubblico ✓ (errata dichiarata) · 16 test del capo: no finché N4 non è chiusa · 17 ✓ · 18 ✓ · 19 ✓ (dataset e licenze nel README) · 20 ✗ (traduzione non dichiarata, titoli non fedeli) · 21 ✓ (tre domande, gratuite).
Non pertinenti a un paper: 6, 7, 8, 9, 10 (copertina, scena dei Log, chiusura, regia, animazioni), 12 (richiesta al lettore: è una voce del post), 13 (mossa protetta: riguarda il post).

**Verdetto Notizie 001: EDITABILE**
1. **§2.3, §3 voce 4, §5, §10.1:** rileggere «AI's $1.5T Question» sul Substack di Cahn e mettere accanto alla traduzione l'originale inglese delle due frasi chiave (capex ~750; «cumulatively… ~$3 trillion»). Motivo: la stampa trovata in questo ciclo riporta la cornice opposta e il primario non è stato raggiunto (N4). Se il primario conferma, la riga diventa OK. Se no, l'errata va rifatta.
2. **§2.3, citazione tra caporali:** aggiungere «traduzione nostra» (voce 20).
3. **§2.3, tabella della serie (riga 2025) e §5:** sostituire il titolo «AI's $840B question» con la fonte vera della stima di giugno 2025 (a quanto risulta «Why AI Labs Are Starting to Look Like Sports Teams», 17/6/2025, da confermare) e dichiarare la condizione del run-rate NVIDIA ~210 mld (N5).
4. **Riassunto, Abstract, §2.1, §5 S2:** «quattro edizioni, tre revisioni al rialzo», «in circa dieci mesi (301 giorni)», «+8,6%». Fonte: §10.4 del paper stesso e script dell'annesso (N2).
5. **§5 (misure) e caption:** sostituire «raddoppia a ogni annata» e «raddoppio… nelle ultime due annate» con la forma di N6.
6. **Rif. 13:** verificare il titolo del post di Friar su openai.com, oppure togliere il virgolettato e scrivere «post ufficiale, 18/1/2026» (N8).
7. **§1 e Rif. 1:** rileggere il 2.746 sul comunicato Gartner del 12/11/2026 (verificato in questo ciclo solo per coerenza aritmetica e su riprese).
8. **§7, Zephyr:** «euro» → «dollaro» (N11).

---

## 2. Decisioni n. 01 — «Il primo prezzo decide gli altri» (v1.1)

| # | Affermazione | Classe | Fonte verificata | Esito | Nota |
|---|---|---|---|---|---|
| D1 | Tversky & Kahneman (1974): mediane **25%** e **45%** (àncore 10 e 65); i pagamenti per l'accuratezza non riducono l'effetto; n non riportato | misura + citazione | *Science* 185(4157), 1124–1131: testo noto al Revisore. Nessuna ricerca spesa, il numero è il canone | OK | Formulazione fedele, compresa la scelta di non citare la numerosità |
| D2 | Schley & Weingarten (2025): **d = 0,824** [0,765; 0,883] su **1.283** confronti (2.603 effetti totali), I² = 93,64%; «la fonte è un preprint» | misura | Abstract del preprint (OSF/SSRN): valori identici. **Fonte aggiornata:** la versione pubblicata, *Management Science*, DOI 10.1287/mnsc.2023.03238, «Fifty Years of Anchoring Effects: A Theoretical Reintegration and Meta-Analysis», riporta **2.601 effetti, 1.280 confronti, Hedges' g = 0,825 [0,765; 0,884], I² = 93,73%**; meta-studio N = 1.968, nessuna moderazione da incentivi (confermato) | **CORREGGERE** | I numeri del preprint sono citati fedelmente, ma l'affermazione «è un preprint» (§2, §7, Rif.) non è più vera. Va citata la versione pubblicata e il preprint va dichiarato come versione precedente |
| D3 | Li, Maniadis & Sedikides (2021): **r = 0,267** [0,194; 0,338], effetti casuali, 53 studi, «limite superiore»; àncore casuali 0,205 contro pertinenti 0,415; incentivi senza effetto discernibile | misura | Abstract (Southampton, IDEAS): 53 studi, correlazione di Pearson, effetto «moderato», «upper bound», incentivi senza effetto discernibile, àncore non casuali più forti: **confermati**. Il valore puntuale 0,267 e l'IC non sono stati raggiunti (full text su domini bloccati) | OK, con riserva | Contesto e direzione verificati. Il valore puntuale va riletto sulla tabella del full text (DOI 10.1016/j.socec.2020.101629) |
| D4 | Salvi et al. (2025, *Nat. Hum. Behav.* 9(8)): GPT-4 con dati sociodemografici più persuasivo **nel 64,4%** dei confronti non pari; N = 900; contributo della personalizzazione non conclusivo | misura | Abstract pubblicato (IDEAS/RePEc, Princeton): 64,4% confermato | OK | Formulazione stretta e corretta |
| D5 | Fish, Gonczarowski & Shorrer: «ad oggi un preprint (arXiv:2404.00806)» | misura (stato della fonte) | arXiv: ultima versione v5 del 5/3/2026, nessuna rivista trovata | OK | Consiglio: indicare la versione letta (v5) |
| D6 | Calvano et al. (2020, AER 110(10)); Dubé & Misra (2023, JPE 131(1)); Assad et al. (2024, JPE 132(3)) | misura (bibliografica) | Riferimenti bibliografici noti al Revisore, non riverificati con ricerca | OK (non riverificata in questo ciclo) | Il paper attribuisce i valori −23%/−47% e +28% alle versioni working paper, e lo dichiara: buona pratica |
| D7 | Tesi del Direttore come capostipite (v1.1) | dato bibliografico | Dichiarazione interna del programma | OK | Il Direttore è nominato nel ruolo pubblico, con il suo lavoro: nessun dato personale oltre a quelli |

**Conformità — Decisioni 01**
- **Dati personali:** script pulito. Gli autori citati e il Direttore compaiono come autori di opere pubblicate. Nessun privato, nessun dato di persone negli esperimenti (solo medie). CHIUSO.
- **AI Act e trasparenza:** colophon con gli agenti e riga finale «scritto da agenti AI sotto la direzione di…». CHIUSO.
- **Diritto d'autore e licenze:** nessun dataset di terzi allegato. Citazioni brevi, parafrasi attribuite. Nessuna traduzione virgolettata non dichiarata. CHIUSO.
- **Temi sensibili:** nessuno. Le difese per il lettore non sono consigli medici né finanziari. CHIUSO.

**Checklist del Visto (voci pertinenti):** 1 ✓ · 2 ✗ (D2: stato della fonte superato) · 3 ✓ (§3) · 4 ✓ (CHI RISCHIA come lente nel §4) · 5 ✓ (§7) · 11 ✓ · 14 questo · 15 ✓ (registro errata aperto) · 16 ✓ dopo la correzione 1 · 17 ✓ · 18 non pertinente (nessun dato su persone) · 19 non pertinente (nessun dataset) · 20 ✓ · 21 ✓ (cinque difese, gratuite).
Non pertinenti: 6–10, 12, 13 (voci del post).

**Verdetto Decisioni 01: EDITABILE**
1. **§2 «Meta-analisi generale», §7 secondo punto, Riferimenti:** citare Schley & Weingarten, *Management Science*, DOI 10.1287/mnsc.2023.03238, con i valori della versione pubblicata (g = 0,825 [0,765; 0,884], 2.601 / 1.280, I² = 93,73%), oppure mantenere i valori del preprint dichiarando che la versione pubblicata li aggiorna. Togliere «la fonte è un preprint». La correzione va registrata come errata E-01 (numero che cambia → registro + menzione pubblica, regola 4). L'Abstract IT/EN segue: «d = 0,824» → «g = 0,825».
2. **§2 «Dominio economico»:** rileggere r = 0,267 e l'IC [0,194; 0,338] sulla tabella del full text di Li et al. (2021): in questo ciclo è verificato solo il contesto (D3).
3. (Consiglio, non bloccante) **Riferimenti, Fish et al.:** indicare la versione arXiv letta (v5, 5/3/2026).

---

## 3. Verifiche n. 001 — Mathur et al. (2019) (v1.1)

| # | Affermazione | Classe | Fonte verificata | Esito | Nota |
|---|---|---|---|---|---|
| V1 | Dataset al commit `f458f19…`, SHA-256 `fb2877af…bc9b`, 344.481 byte | misura | Riscaricato da raw.githubusercontent.com al commit indicato | OK | Hash e dimensione **identici** |
| V2 | **1.818** istanze, 15 tipi, 7 categorie; Tabella 1, 15 su 15 | misura | Riconteggio indipendente del Revisore (codice nuovo, parser CSV) | OK | 1.818 record. Tipi e categorie identici al §4.1 |
| V3 | **1.254** siti (regola D); 1.263 hostname esatto, 1.259 senza www | misura | Riconteggio indipendente | OK | 1.254 / 1.263 / 1.259 riprodotti |
| V4 | **234** ingannevoli = **208** Sì + **26** Dipende (intera categoria Sneaking); **183** siti; sotto-analisi 157/29/17 = 203; i 5 Sì restanti = Visual Interference 4 + Testimonials 1 | misura | Riconteggio indipendente | OK | Tutto riprodotto al singolo record |
| V5 | Testo pubblicato di Mathur: 1.818 su 1.254 (~11,1%) di ~11K siti; «234 su 183 siti **secondo abstract e conclusioni**» (§2) | citazione | Abstract (scheda arXiv e copia UMD): l'abstract riporta 1.818, 15 tipi, 7 categorie e **183 siti**. Il **234** sta nel corpo del paper, non nell'abstract | **CORREGGERE** (minore) | Forma corretta: «183 siti nell'abstract; 234 istanze su 183 siti nel corpo del paper» |
| V6 | AGCM PS13027: 2 mln € a Deghi S.p.A., adunanza del 23/6/2026, comunicato del 25/6/2026; timer falso, indicatore di scarsità, sconti; condotte da gennaio 2024 a dicembre 2025 | misura (provvedimento) | Comunicato AGCM (en.agcm.it/…/PS13027), PDF del provvedimento su www.agcm.it, bollettino del 30/6/2026 (provv. n. 31999) | OK | Il PDF del provvedimento risulta su `https://www.agcm.it/dotcmsdoc/allegati-news/PS13027_chiusura.pdf`, mentre il paper cita `https://en.agcm.it/dotcmsdoc/pressrelease/PS13027_chiusura.pdf`: link da controllare |
| V7 | Tabella §6.4.2 (Nouwens, Matte, CPC 148/399, ICPEN, DarkBench…) | misura | Già documentata nel dossier di confronto (screening Cassius 13/12): non riverificata, come previsto dal budget. Lo sweep CPC (148/399, timer 42, 54, 70) coincide con quanto mi risulta | OK (non riverificata in questo ciclo) | — |
| V8 | «Aggregati pubblicati `aggregati-nexus.csv` (CC BY 4.0) a corredo di questo paper»; `tabella-confronto.csv` «pubblicata a corredo» | dato di provenienza | Ricerca nel repository: **nessuno dei due file è presente** | **CORREGGERE** | Il paper dichiara pubblicati dataset che il repository non contiene (voce 19) |

**Conformità — Verifiche 001**
- **Dati personali:** script pulito. Il dataset di Mathur contiene stringhe di notifiche con nome, iniziale e città («X P. from [città] just bought…»): il paper **non** le riproduce e **non** ridistribuisce il CSV, quindi minimizzazione rispettata. La copia di lavoro del Revisore sta solo nello scratchpad di sessione, fuori dal repository. Deghi S.p.A. è una persona giuridica, citata per un provvedimento pubblico. CHIUSO.
- **AI Act e trasparenza:** **APERTO.** A differenza degli altri due, il paper non dichiara in nessun punto di essere scritto da agenti AI sotto direzione umana: i nomi degli agenti sono nel colophon, ma la natura AI non è detta, e solo «(umano)» accanto al Direttore la lascia intuire. La carta §2 chiede la dichiarazione «sempre», per scelta della redazione anche dove l'art. 50(4) prevederebbe l'eccezione per il controllo editoriale umano.
- **Diritto d'autore e licenze:** dataset GPL-3.0 non ridistribuito (corretto). Ontologia Gray e repository Sheil senza licenza: citati, non copiati (corretto). **APERTO:** gli artefatti dichiarati «pubblicati a corredo» (CC BY 4.0) mancano nel repository (V8).
- **Temi sensibili:** nessuno. CHIUSO.

**Checklist del Visto (voci pertinenti):** 1 ✓ · 2 ✗ (V5, minore) · 3 ✓ (§7) · 4 ✓ (chi paga e rischia: utenti e venditori onesti, §7) · 5 ✓ (§8, dodici riserve) · 11 ✗ (manca la dichiarazione AI) · 14 questo · 15 ✓ · 16 ✓ dopo le correzioni · 17 ✓ · 18 ✓ (solo aggregati; la fonte ha una licenza dichiarata) · 19 ✗ (V8) · 20 ✓ salvo V5 · 21 ✓ (tre domande, gratuite).
Non pertinenti: 6–10, 12, 13 (il post collegato è ancora un concetto in attesa di approvazione).

**Verdetto Verifiche 001: EDITABILE**
1. **Riga finale e intestazione:** aggiungere la dichiarazione di trasparenza nella stessa forma degli altri paper («scritto da agenti AI sotto la direzione di Cristoforo Trovato»). Fonte: carta §2, riga 1.
2. **§3, §4.1, §6.1, §6.4.2, §11:** pubblicare in `paper/verifiche/` i file `aggregati-nexus.csv` e `tabella-confronto.csv` con nota di licenza e provenienza, oppure riscrivere i passaggi come «conservati nel workspace della redazione, non ancora pubblicati». Fonte: voce 19; verifica del repository di questo ciclo.
3. **§2:** «234 su 183 siti secondo abstract e conclusioni» → «183 siti nell'abstract; 234 istanze su 183 siti nel corpo del paper». Fonte: abstract di Mathur et al. (2019).
4. **§11, AGCM:** controllare l'URL del PDF PS13027 e, se quello citato non risponde, sostituirlo con `https://www.agcm.it/dotcmsdoc/allegati-news/PS13027_chiusura.pdf`.

Nota del Revisore: i numeri centrali di questa verifica (1.818; 1.254; 234 = 208 + 26; 183; 157/29/17) sono stati riprodotti da me, al record, sul file con l'hash dichiarato. Le correzioni riguardano trasparenza, pubblicazione degli artefatti e una precisione di citazione, non i risultati.

---

## Fonti consultate in questo ciclo
- SIPRI, Fact Sheet «Trends in World Military Expenditure, 2025» (aprile 2026), sipri.org
- Gartner, comunicati 15/01, 19/05, 16/09 e 12/11/2026 (schede di ricerca); riprese AA, CXOToday
- Riprese della notizia Cahn 2026 (TechCrunch 9/7/2026 via scheda, aiweekly, remio, aitoolsrecap); su $840B: antoinebuteau.com, davefriedman.substack.com
- sec-api.io, analisi del 424B4 di Anthropic (19/11/2026); Reuters, TNW
- Reuters/Yahoo/The Star sul post di S. Friar (18-20/1/2026)
- Schley & Weingarten: preprint OSF/SSRN e *Management Science* DOI 10.1287/mnsc.2023.03238
- Li, Maniadis & Sedikides (2021): abstract Southampton/IDEAS
- Salvi et al. (2025): IDEAS/RePEc, Princeton
- Fish et al.: arXiv 2404.00806 v1–v5
- Mathur et al. (2019): abstract arXiv 1907.07032, copia UMD; dataset GitHub al commit `f458f19…`
- AGCM PS13027: comunicato, PDF, bollettino del 30/6/2026; riprese Open, Punto Informatico, Il Sole 24 Ore

*Il Revisore indica, non riscrive: le correzioni le applica Filo. Il mio visto vale per le frasi, non per il futuro.*
