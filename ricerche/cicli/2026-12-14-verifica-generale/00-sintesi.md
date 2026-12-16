# Sintesi per il Direttore — verifica generale, 14/12/2026

Filo, Stagista. Lavoro solo sui cinque rapporti (Cassius, Pascal, Ambrose, Lucien, Zephyr). Nessun paper riletto, nessuna ricerca web. Ogni numero porta tra parentesi il rapporto di origine. Nessuna correzione è stata applicata: aspetto il tuo via.

## 1. In tre righe

- **Regge:** i calcoli. Gli annessi di «Il conto» si riproducono (Pascal, righe 11-17 e 24-30), il dataset Mathur ha hash identico e i suoi numeri centrali si riconteggiano al record (Cassius V1-V4), SIPRI e AGCM tornano (Cassius N3, V6). Misura.
- **Non regge:** tutti e tre i paper hanno il verdetto EDITABILE (Cassius). Sul «Conto» ci sono errori di testo (+8,7% / undici mesi, «raddoppia a ogni annata», titoli citati non fedeli) e la riga centrale su Cahn non è verificata alla fonte. Su Decisioni la fonte Schley & Weingarten non è più un preprint. Su Mathur mancano la dichiarazione AI e due CSV dichiarati «pubblicati».
- **Archivio e pipeline:** indici e versioni sfasati, nessun registro errata per la correzione pubblica del «Conto», incroci (§20) dichiarati in 0 paper su 4 (Ambrose). La pipeline grafica non è riproducibile: font e immagini assenti (Pascal #23). Questi punti non cambiano alcun risultato pubblicato.

## 2. Correzioni in ordine di priorità

Priorità: A errore pubblicato · B riproducibilità · C coerenza archivio · D aggiornamento fonti. Fonti tra parentesi: C = Cassius, P = Pascal, A = Ambrose, L = Lucien.

| # | Pri. | Cosa | File | Chi | Direttore? | Costo |
|---|---|---|---|---|---|---|
| 1 | A | Cahn «$1.5T Question»: primario non raggiunto, la stampa riporta la cornice opposta (1,5T spesa / 3T ricavi). Rileggere sul testo, mettere l'originale inglese accanto alla traduzione. Se non conferma, rifare l'errata (C N4) | notizie/001-il-conto.md §2.3, §3, §5, §10.1 | Cassius (con accesso al dominio), poi Filo | sì | medio |
| 2 | A | «Quattro volte / undici mesi / +8,7%» diventa «quattro edizioni, tre revisioni; circa dieci mesi (301 giorni); +8,6%». Il §10.4 del paper dice già 8,63% (C N2, P #18, #15) | notizie/001-il-conto.md Riassunto, Abstract, §2.1, §5 S2 | Filo | sì | basso |
| 3 | A | «Il fabbisogno raddoppia a ogni annata»: i passi sono ×3,0, ×1,4, ×1,79; ×1,96 è solo la media. Forma di C N6 | notizie/001-il-conto.md §5 e caption | Filo | sì | basso |
| 4 | A | Titolo «AI's $840B question» non trovato: citare la fonte vera (probabile Substack 17/6/2025, da confermare) con la condizione NVIDIA ~210 mld. Aggiungere «traduzione nostra» alla citazione di Cahn (C N5, N4) | notizie/001-il-conto.md §2.3, §5 | Cassius conferma, Filo | sì | basso |
| 5 | A | Titolo del post di Friar (rif. 13) non verificato: controllare su openai.com o togliere il virgolettato (C N8) | notizie/001-il-conto.md Rif. 13 | Cassius, Filo | sì | basso |
| 6 | A | «Per ogni euro di armi» diventa «per ogni dollaro» (C N11) | notizie/001-il-conto.md §7 | Filo | sì | basso |
| 7 | A | Schley & Weingarten pubblicato in *Management Science* (g = 0,825; 2.601 / 1.280; I² = 93,73%): togliere «è un preprint», registrare errata E-01, aggiornare Abstract IT/EN (C D2) | decisioni/001-ancoraggio.md §2, §7, Rif., Abstract | Filo, Ambrose (registro) | sì | basso |
| 8 | A | Dichiarazione «scritto da agenti AI sotto la direzione di…» assente (carta §2) (C, conformità Verifiche) | verifiche/001-mathur-dark-patterns.md riga finale e intestazione | Filo | sì | basso |
| 9 | A | «234 su 183 siti secondo abstract»: l'abstract dice 183 siti, il 234 sta nel corpo (C V5) | verifiche/001-mathur-dark-patterns.md §2 | Filo | sì | basso |
| 10 | B | `aggregati-nexus.csv` e `tabella-confronto.csv` dichiarati «pubblicati a corredo» (CC BY 4.0) ma assenti dal repository. Pubblicarli o riscrivere come «conservati nel workspace» (C V8, A 28) | verifiche/001-mathur-dark-patterns.md §3, §4.1, §6.1, §6.4.2, §11; paper/verifiche/ | Filo (testo), Pascal (file) | sì (deposito e scelta) | medio |
| 11 | C | La correzione pubblica Cahn della v2.1 non è in nessun registro errata. Aprire `paper/notizie/errata/` con voce E-NN; aprire anche i registri per Verifiche, MISURATO, Friction Index (A 41, 42) | paper/notizie/errata/ (nuovo) | Ambrose | sì (errata pubblica) | basso |
| 12 | C | Pre-registrazione rCD presentata come esistente (README, .zenodo.json) ma «pronta per il deposito OSF», nessun identificativo. Depositare, oppure correggere le due frasi (A 7) | README.md:33; .zenodo.json; verifica-rcd/preregistrazione-… | Direttore (deposito), Ambrose (testo) | sì (deposito) | medio |
| 13 | C | Incroci §20: nessun campo nel template; 0 paper su 4 li dichiarano o scrivono «nessun incrocio». Il Registro Unico esiste solo per il Banco (A 33-39) | TEMPLATE-paper.md; frontespizi dei tre paper | Ambrose (template), Filo (frontespizi) | sì (tocca paper e una scelta di registro) | medio |
| 14 | C | «Vol. 6.00» nel pacchetto rCD contro «Vol. 2.00» del Manuale: solo tu sai se esiste (A 8, 31) | verifica-rcd/README.md:1, :6 | Direttore, poi Ambrose | sì | basso |
| 15 | C | Riferimenti a file solo nel workspace (14 distinti; Manuale con «file principale» fuori repo) (A 18-32). Decidere cosa pubblicare e cosa dichiarare «non pubblico» | vari | Direttore, Ambrose | sì (scelta) | medio |
| 16 | C | Numerazione non uniforme (n. 001 / n. 01 / «Verifica n. 1») e paper/verifiche assente dall'indice e da CITATION.cff (A 43, 44) | titoli dei paper; paper/README.md; CITATION.cff | Ambrose | sì per i titoli dei paper, no per gli indici | basso |
| 17 | C | Versioni e date: README indice a v2.0 / v1.0 invece di v2.1 / v1.1; stato al 13/12; registro ricerche con data 13/12 e versioni del 14/12; «DOI alla prima release» già avvenuta; frase sul DOI di concetto (A 1-6) | paper/README.md; README.md:28; registro-ricerche.md:9-10; README di banco-italia-ai, misurato, friction-index | Ambrose | no | basso |
| 18 | C | Nomi di funzione (Check, Vault, Scout, Lens, Spark), «il Visto», «Vesper il Regista» nelle schede; campo `funzione` in genera_volti.py (A 11-16) | schede-agenti.md; redazione/genera_volti.py | Ambrose / Filo | no | basso |
| 19 | C | Link rotto `errata/errata.md` nel template; URL del PDF AGCM da controllare (A 17, C V6) | paper/TEMPLATE-paper.md:49; verifiche §11 | Ambrose, Cassius | no | basso |
| 20 | B | `pip install -r verifica-rcd/requirements.txt` fallisce su Python 3.13 (scipy 1.11.4). I numeri con scipy 1.18.1 sono identici (P intro, #9) | verifica-rcd/requirements.txt | Pascal | no | basso |
| 21 | B | CSV con `;` nei campi di testo non quotati (12 righe su 31 e 5 su 11); «720-740 (range)» in colonna numerica; decimali con virgola (P #21, #22) | paper/notizie/dati/*.csv | Pascal | no | basso |
| 22 | B | `annesso-verifica-cassius.py` crasha su `/tmp/cassius-annesso/output.txt`; gli script di Pascal scrivono un JSON non tracciato in cwd; verifica-rcd sovrascrive un file tracciato (P #10, #19, #20) | paper/notizie/dati/ ; verifica-rcd/ | Pascal | no | basso |
| 23 | B | Pipeline: font, sfondi, `brand/nexus-mark-cyan.png` e intermedi assenti, nessun requirements, ordine di esecuzione non documentato (P #23). I file stanno nel tuo workspace | pipeline/*.py | Pascal (README e requirements); i file li hai tu | no | medio |
| 24 | D | Fish et al.: indicare la versione letta (v5, 5/3/2026) (C D5, L) | decisioni/001-ancoraggio.md Rif. | Filo | sì | basso |
| 25 | D | Keppo et al. (arXiv 2603.20281): sovraprezzo 22% → 10% → 7%, da snippet. Il paper presenta solo il lato Fish. Verificare e aggiungere (L) | decisioni/001-ancoraggio.md §4-5 | Cassius, poi Filo | sì (aggiunta a paper pubblicato) | medio |
| 26 | D | Capex per azienda incoerente tra snippet (Amazon 170 contro 220 mld). Riprendere dai 10-Q; l'ordine di grandezza ~725 mld è confermato (L) | notizie/001-il-conto.md §2.4, §10 | Cassius | no (finché non cambia un numero) | medio |

Non sono nella tabella: la divergenza Cohen d 3,51 contro 3,16, già dichiarata nel README (P #5); Gartner 12/11/2026 e Cahn non hanno aggiornamenti successivi (L).

## 3. Cosa resta da verificare perché il sito primario non era raggiungibile

Domini da consentire, con la verifica che sbloccano. Elenco di Cassius, salvo dove indicato.
- **dcahn.substack.com** (la più urgente): testo di «AI's $1.5T Question» e fonte della stima di giugno 2025. Sblocca le righe 1 e 4. TechCrunch (techcrunch.com) serve solo come controllo incrociato.
- **gartner.com**: leggere il «2.746» sul comunicato del 12/11/2026 (finora solo coerenza aritmetica e riprese). Riga 2 e N1.
- **openai.com**: titolo del post di Friar (riga 5). Non era nell'elenco di Cassius: lo aggiungo io.
- **pubsonline.informs.org** ed **eprints.soton.ac.uk**: valore r = 0,267 e IC [0,194; 0,338] di Li et al. (2021) sulla tabella del full text; versione pubblicata di Schley & Weingarten (riga 7).
- **arxiv.org**: Fish v5, Keppo, il rilevatore di 19 tipi di dark pattern (Lucien: titolo e autori non rilevati).
- **bancaditalia.it**: QEF n. 1009 (32% dei ≥20 addetti) e n. 1005, oggi solo via Teleborsa e QuiFinanza (L).
- **commission.europa.eu**: SWD(2026) 1101, di cui Lucien ha visto solo l'indice (L).
- **sec.gov (EDGAR)**: 424B4 di Anthropic. Oggi riscontro solo su sec-api.io, quindi OK con riserva (C N7). Facoltativo.
- Non verificate per budget (non per dominio): NVIDIA FY2026 193,7 mld, bibliografia Calvano, Dubé & Misra, Assad, tabella §6.4.2 (C N9, D6, V7).

## 4. Le scoperte possibili

Ordine per rapporto valore/costo, secondo il mio giudizio; i costi e i rischi sono quelli dei rapporti.

1. **Il SWD(2026) 1101 della Commissione, 11/11/2026 (Lucien, segnale 1).** Se scompone i dark pattern per Stato membro, chiude il vuoto italiano di §6.4.5 (non-so oggi). Lucien l'ha visto solo nell'indice. Prossimo passo: con il dominio consentito, Cassius cerca nel documento le cifre per l'Italia. Formato: **lampo**. Se c'è il dato italiano, si passa a **standard** per una nota di aggiornamento delle Verifiche.
2. **Zephyr n. 7, l'àncora (prezzo barrato) nella tassonomia di Mathur e Gray.** Una pagina di mappatura. Zephyr stima mezz'ora di lettura; il rischio è che la lacuna non esista (ipotesi argomentata, non misura). Prossimo passo: Cassius controlla se l'ontologia di Gray ha un tipo equivalente e cerca la norma europea sui prezzi di riferimento. Formato: **lampo**. Se la lacuna c'è, diventa una variabile del Report n. 1.
3. **Zephyr n. 4, il Report n. 1 di MISURATO come test fuori campione della soglia rCD 2,25.** Risolverebbe il problema aperto n. 1 della testata con un lavoro già in programma. Rischio alto (Zephyr): FAR e rCD potrebbero non essere la stessa grandezza. Senza una tavola di equivalenza è un non-so. Prossimo passo: Pascal e Cassius scrivono la tavola di equivalenza FAR/rCD, prima di qualsiasi rilevazione. Formato: **profondo**, dopo la tua firma e la pre-registrazione.

Seguono, per costo basso: Zephyr n. 2 (le revisioni Gartner come ancoraggio; con tre revisioni il massimo onesto è un non-so statistico; solo ipotesi argomentata, verifica reale nella soglia S2 di novembre 2027) e il chiarimento ai lettori su Istat 16,4% (≥10 addetti, 2025) e Invind 32% (≥20 addetti, inizio 2026): perimetri diversi, da non mediare (Lucien, segnale 3). Per il secondo basta un formato **lampo** quando esce l'edizione Istat 2026, attesa a dicembre.

Le idee n. 1 e n. 6 di Zephyr sono le più fragili (fallacia ecologica; legame ricavi-attrito = non-so). Le n. 1, 3, 4, 6 non partono prima della firma del Direttore e della pre-registrazione.

## 5. Proposta di sequenza

**Oggi (gratis o quasi)**
- Tu decidi sui domini della sezione 3 e sulle righe con «sì» (1-10, 12-16, 24-25).
- Ambrose applica le righe C senza il tuo intervento (17, 18, 19) e apre il registro errata del «Conto» una volta che confermi la riga 11.
- Pascal sistema requirements, CSV quotati e percorsi degli script (20-22). Nessun risultato cambia.
- Lucien non ha altro da fare finché non c'è l'accesso al SWD 1101.

**Questa settimana**
- Cassius rilegge sui primari Cahn, Gartner, Friar, Li et al. e Schley & Weingarten (righe 1, 2, 4, 5, 7).
- Filo applica tutte le correzioni A in un'unica passata (regola «un brief, una build»), solo dopo la rilettura di Cassius. Poi nuovo verdetto di Cassius.
- Tu decidi sulle righe 10 (CSV Mathur) e 12 (deposito OSF). Dopo la passata di Filo, una release che aggiorni CITATION.cff (A 10).
- Due lampi: SWD 1101 e n. 7 di Zephyr.

**Prossimo PROFONDO**
- Report n. 1 di MISURATO con la tavola di equivalenza FAR/rCD, l'eventuale variabile «prezzo di riferimento» e la soglia 2,25 dichiarata in pre-registrazione (Zephyr n. 4 e n. 7).
- Registro Unico degli incroci esteso a Notizie, Decisioni, Verifiche e MISURATO (riga 13).

## Cosa non so
- Se la riga 1 (Cahn) resterà così: dipende dal testo primario, non letto da nessuno in questo ciclo.
- Se i p-value di verifica-rcd coincidono con scipy 1.11.4: Pascal ha provato solo con 1.18.1 (P intro).
- Il costo delle righe 15 e 23 è una mia stima, non nei rapporti.
