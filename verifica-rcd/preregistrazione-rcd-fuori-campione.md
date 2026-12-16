# Pre-registrazione — La tenuta fuori campione della soglia procedurale rCD ≥ 2,25

*Documento pronto per il deposito su OSF (Open Science Framework). Versione 1.0, redatta da Check (Revisore) per la testata Nexus 0.01, 12/12/2026. La data e l'ora del deposito OSF fanno fede come istante di pre-registrazione: ogni caso raccolto deve essere posteriore a quell'istante. DOI del deposito: da inserire dopo la registrazione.*

**Autore:** Cristoforo Trovato (Direttore, Nexus 0.01)
**Unità di ricerca:** Nexus 0.01 — redazione di ricerca
**Contatto e materiali:** repository pubblico `nexus-0-01`, cartella `verifica-rcd/` (dati originali, script di verifica, questo documento)
**Stato al deposito:** nessuno dei casi dello studio è stato ancora raccolto né misurato.

---

## Abstract (EN)

**Background.** Volume 6.00 of the *Collana Nexus* research programme reported that the interaction-depth ratio rCD (exit-path click depth divided by entry-path click depth) separated, retrospectively, 9 regulator-pursued consumer flows from 5 non-pursued ones (means 4.22 vs 1.60; one-tailed Mann-Whitney p = 0.0014; Cohen d = 3.16, standard pooled convention; perfect separation at rCD ≥ 2.25). That result is limited by construction: the sample was selected on the outcome, and the 2.25 threshold was derived from the same data it separates. It is a description, not a validated criterion.

**Objective.** This pre-registration converts that retrospective description into a falsifiable out-of-sample test. We will measure rCD — under the MISURATO v1 protocol (double independent measurement with reconciliation, synthetic test accounts, no personal data) — on new, independent cases of regulator action (or documented non-action) on consumer entry/exit flows that become public after this registration, over a 24-month window or until 12 admissible cases are collected.

**Hypothesis.** On the new cases, pursued flows will show a higher median rCD than non-pursued flows, and the fixed threshold rCD ≥ 2.25 will classify cases with at least 80% accuracy. Success, failure, and non-informative outcomes are defined in advance (Section 6). The threshold will not be re-derived from the new data; any threshold revision constitutes a new study requiring a new registration.

**Declared limitation.** Pre-registration does not erase the original sin of the threshold — it was born from outcome-selected data. It makes that sin testable: from the deposit date onward, the threshold either survives contact with cases it has never seen, or it is publicly recorded as falsified.

## Sommario (IT)

Il Vol. 6.00 della Collana Nexus ha riportato che il rapporto di profondità di interazione rCD (uscita/entrata) separa retrospettivamente 9 flussi perseguiti dai regolatori da 5 non perseguiti (medie 4,22 contro 1,60; Mann-Whitney a una coda p = 0,0014; Cohen d = 3,16 in convenzione standard; separazione perfetta a rCD ≥ 2,25). Il risultato nasce però con due limiti dichiarati: campione selezionato sull'esito e soglia derivata dagli stessi dati che separa. Questa pre-registrazione sottopone la soglia — immutata — a casi nuovi e indipendenti, raccolti dopo il deposito, misurati col Protocollo MISURATO v1 in doppia rilevazione indipendente con conciliazione. Criteri di successo, fallimento ed esito non informativo sono fissati in anticipo (§6). Se la soglia cade, la caduta si pubblica con la stessa evidenza con cui si pubblicherebbe la conferma.

---

## 1. Domanda di ricerca

> La soglia procedurale **rCD ≥ 2,25** — derivata retrospettivamente su 14 flussi (Collana Nexus, Vol. 6.00) — discrimina i flussi di consumo che i regolatori perseguono da quelli che non perseguono, su **casi nuovi e indipendenti**, emersi dopo il deposito di questa pre-registrazione?

La domanda riguarda esclusivamente la decisione regolatoria di perseguire un flusso (apertura e/o conclusione di un procedimento, ordine, impegno vincolante, sanzione), non l'esito giudiziario finale né l'entità della sanzione. È la stessa formulazione dell'ipotesi originaria H1 della Collana, che contava i procedimenti pendenti (Adobe, SiriusXM) nel gruppo dei perseguiti: questo studio adotta la stessa convenzione, dichiarandola (§3.4).

## 2. Ipotesi

**Ipotesi primaria (unica, falsificabile).** Nei casi ammissibili raccolti nella finestra di studio:

- (a) la **mediana** dell'rCD dei flussi perseguiti sarà **superiore** alla mediana dell'rCD dei flussi non perseguiti; **e**
- (b) la classificazione con soglia fissa **rCD ≥ 2,25** (perseguito se rCD ≥ 2,25; non perseguito se rCD < 2,25) raggiungerà un'**accuratezza ≥ 80%**.

Le due condizioni sono congiunte: l'ipotesi è sostenuta solo se valgono entrambe (§6). Non sono previste ipotesi secondarie con valore confermativo. Eventuali analisi ulteriori saranno etichettate come esplorative in ogni pubblicazione.

## 3. Casi: definizione e criteri di ammissibilità

### 3.1 Cosa conta come "caso"

Un caso è una **coppia di percorsi speculari** (entrata/uscita: iscrizione/cancellazione, attivazione/disdetta, adesione/revoca o equivalente funzionale) di un servizio rivolto ai consumatori, che soddisfi **tutte** le condizioni seguenti:

1. **Atto pubblico regolatorio.** Esiste un atto pubblico e datato di un regolatore o autorità competente — a titolo esemplificativo: Commissione Europea e rete CPC, autorità nazionali UE di tutela dei consumatori (per l'Italia: AGCM), Garante per la protezione dei dati personali per i flussi di consenso/revoca, FTC e CFPB per gli Stati Uniti — che riguardi quel flusso. Per i *perseguiti*: apertura formale di procedimento, decisione di infrazione, ordine, impegni resi obbligatori, sanzione o accordo con valore di atto (consent order). Per i *non perseguiti*: chiusura documentata di un esame o procedimento **senza** azione sul flusso, oppure inclusione del flusso in un'indagine pubblica a tappeto (sweep) con esito pubblico di conformità o di mancata contestazione del flusso specifico.
2. **Posteriorità.** L'atto pubblico è datato **dopo** l'istante di deposito OSF di questa pre-registrazione. Nessun caso anteriore è ammissibile, in nessun caso e per nessuna ragione.
3. **Misurabilità da fuori.** Entrambi i percorsi sono rilevabili dall'esterno secondo il Protocollo MISURATO v1 (§4), senza dati personali reali e senza identità verificata obbligatoria. Se l'uscita richiede verifica documentale dell'identità (documento, SPID, conto personale), il caso è **escluso** e l'esclusione si registra con motivazione.
4. **Indipendenza.** Il flusso non appartiene ai 14 casi originari del Vol. 6.00 e non è una ri-misurazione di uno di essi. Lo stesso servizio può contribuire con **un solo** caso per coppia di percorsi distinta; una seconda coppia dello stesso servizio conta come caso separato solo se l'atto regolatorio la riguarda specificamente.

### 3.2 Finestra di raccolta

La raccolta si chiude alla **prima** delle due condizioni:

- **24 mesi** dalla data di deposito OSF; oppure
- raggiungimento di **n = 12 casi ammissibili** con esito regolatorio noto.

Se alla chiusura la numerosità è inferiore al minimo valutabile (§6.3), l'esito è dichiarato **non informativo per insufficienza di casi**. Non sono previste estensioni tacite: un'eventuale estensione richiede un emendamento pubblico depositato **prima** di consultare qualsiasi misura dei casi già raccolti.

### 3.3 Regole di esclusione (fissate prima della raccolta)

Si escludono, registrandoli in un log pubblico delle esclusioni con motivazione:

- atti che riguardano il servizio ma **non il flusso** (prezzi, pubblicità ingannevole senza componente di percorso, clausole non legate a entrata/uscita);
- flussi business-to-business o rivolti a professionisti;
- casi in cui l'esito regolatorio è **ignoto o non documentato** pubblicamente al momento della chiusura;
- casi in cui il percorso è cambiato in modo sostanziale **dopo** l'atto e la versione oggetto dell'atto non è ricostruibile da fonti pubbliche datate (in tal caso si misura, se possibile, la versione documentata dall'atto; altrimenti esclusione);
- duplicati: lo stesso atto sullo stesso flusso conta una volta.

### 3.4 Convenzioni dichiarate

- **Procedimenti pendenti**: un caso con procedimento aperto e non ancora concluso alla chiusura conta come **perseguito** (la decisione di perseguire è l'esito in studio). Analisi di sensibilità pre-dichiarata: ricalcolo dell'accuratezza e del test primario escludendo i pendenti; la sensibilità si pubblica qualunque sia il suo esito e non modifica il verdetto primario.
- **Cambiamenti di flusso durante lo studio**: si misura la versione del flusso più vicina alla data dell'atto, documentata nel dossier; la data di rilevazione è sempre dichiarata.

## 4. Protocollo di misura

La misura segue integralmente il **Protocollo MISURATO v1** (Nexus 0.01, 12/12/2026), qui richiamato nei punti vincolanti per questo studio:

1. **Grandezza.** rCD = CD_U / CD_E, dove CD è il numero di interazioni distinte sul percorso minimo praticabile (clic, tap, selezioni, invii), rilevato secondo le regole di conteggio del protocollo (percorso minimo praticabile; offerte di retention attraversate con scelta neutra e conteggiate; schermate di sola attesa escluse).
2. **Definizioni prima della misura.** Per ogni caso, la definizione di *evento di completamento* di entrata e uscita si scrive **prima** di iniziare la rilevazione e resta nel dossier.
3. **Doppia rilevazione indipendente + conciliazione.** Ogni percorso è rilevato due volte, in esecuzioni separate e senza visione reciproca delle schede. Conteggi identici: scheda chiusa. Differenze: ripercorrimento congiunto, conteggio corretto e **causa della divergenza registrata**. Divergenza non risolvibile (varianti del flusso): si pubblicano entrambi i conteggi come intervallo; ai fini della classificazione si usa il valore che rende la classificazione **più sfavorevole all'ipotesi** (regola conservativa fissata qui, prima dei dati).
4. **Ambiente di prova.** Solo account sintetici della redazione, nessun dato personale reale, nessuno strumento di pagamento personale (Protocollo §4). I casi non misurabili in queste condizioni sono esclusi (§3.1.3).
5. **Uscita non completabile.** Se il percorso di uscita non è completabile nella configurazione rilevata, l'rCD non si calcola: il caso si registra come **non misurabile** e non entra nel denominatore dell'accuratezza. Il numero di casi non misurabili si pubblica: è un dato sul perimetro, non un dettaglio.
6. **Cecità.** Chi misura deve essere, per quanto possibile, **cieco rispetto all'esito regolatorio**: le rilevazioni avvengono su materiali di percorso (schermate, registrazioni, dossier) privati dei metadati del caso, e l'assegnazione al gruppo (perseguito/non perseguito) è unita alle misure solo dopo la chiusura delle schede, da un soggetto diverso dai rilevatori (funzione Vault). **Dichiarazione onesta**: per i casi noti tramite l'atto che li ha resi pubblici, la cecità completa è spesso impossibile — il rilevatore può conoscere il servizio e indovinare l'esito. In scheda si registra per ogni caso se la cecità era **piena, parziale o assente**; la quota di casi senza cecità piena si pubblica nei risultati. La cecità imperfetta è un limite dichiarato dello studio, non un dettaglio da omettere.

## 5. Piano di analisi (fissato)

- **Test primario.** Mann-Whitney U **a una coda** (direzione: perseguiti > non perseguiti), nella variante **esatta** (permutazione completa; con numerosità attese ≤ 12 la variante esatta è calcolabile e rimuove l'ambiguità di convenzione emersa nella verifica del risultato originario). Alfa = **0,05**.
- **Statistiche descrittive obbligatorie**: per gruppo — n, mediana, media, intervallo interquartile, min/max dell'rCD; Cohen d nella **convenzione standard** (deviazione standard pooled pesata per numerosità) — la convenzione è fissata qui perché la verifica del Vol. 6.00 ha rilevato che il valore originariamente pubblicato (3,51) corrispondeva alla variante non pesata, mentre la convenzione standard dà **d = 3,16**: in questo studio si usa e si dichiara solo la convenzione standard.
- **Accuratezza di classificazione** alla soglia fissa 2,25, con tabella di confusione completa (veri/falsi positivi e negativi, caso per caso, in forma aggregata e anonimizzata secondo §7).
- **Divieto di ri-derivazione.** La soglia 2,25 **non** si ricalcola, non si "ottimizza" e non si sposta sui nuovi dati, per nessuna ragione, nemmeno esplorativa in sede di verdetto. Se i nuovi dati suggerissero una soglia diversa, quella soglia è l'ipotesi di un **nuovo studio**, da pre-registrare separatamente: in questo studio resta un'osservazione esplorativa etichettata come tale.
- **Nessuna analisi intermedia con verdetto.** Le chiusure intermedie (§7) pubblicano solo conteggi di avanzamento (casi raccolti, casi misurati), mai test né accuratezze parziali: nessun risultato intermedio può fermare o rilanciare lo studio.
- **Software e riproducibilità.** Script di analisi pubblico nel repository prima della chiusura della raccolta, con seed dichiarati per ogni componente stocastica; l'analisi finale deve essere rieseguibile con un comando dai dati pubblicati.

## 6. Regole di interpretazione (fissate prima dei dati)

### 6.1 Conferma (ipotesi sostenuta)

L'ipotesi primaria è **sostenuta** se, alla chiusura, valgono **tutte** le condizioni:

1. numerosità valutabile: **n ≥ 8 casi** misurabili, con **almeno 3 casi per gruppo**;
2. mediana rCD dei perseguiti **>** mediana rCD dei non perseguiti;
3. Mann-Whitney esatto a una coda: **p < 0,05**;
4. accuratezza alla soglia 2,25: **≥ 80%**.

Formulazione consentita in caso di conferma: «la soglia rCD ≥ 2,25 ha discriminato correttamente almeno l'80% dei casi nuovi raccolti in [finestra], con separazione significativa delle mediane» — sempre accompagnata da n, finestra e limiti (§8). Mai formulazioni del tipo «il FAR predice le sanzioni».

### 6.2 Smentita (ipotesi falsificata)

L'ipotesi primaria è **falsificata** se, con numerosità valutabile (§6.1.1), vale **almeno una** delle condizioni:

1. mediana rCD dei perseguiti **≤** mediana rCD dei non perseguiti; oppure
2. accuratezza alla soglia 2,25 **≤ 60%**.

Il 60% è fissato come banda di fallimento perché una classificazione binaria al 50% è il livello del caso: sotto o poco sopra quel livello, la soglia non trasporta informazione fuori campione, qualunque sia il p-value. La smentita si pubblica con la stessa evidenza, negli stessi canali e con la stessa prominenza con cui si pubblicherebbe la conferma (§7), e il Registro di Allineamento della Collana la registra come declassamento della claim originaria da "sostenuta (retrospettiva)" a "non tenuta fuori campione".

### 6.3 Esito non informativo

L'esito è **non informativo** — né conferma né smentita — se:

- alla chiusura i casi valutabili sono **n < 8** o un gruppo ha **meno di 3 casi** (insufficienza di casi); oppure
- le condizioni di §6.1 e §6.2 non si realizzano in modo completo (es. direzione corretta e p < 0,05 ma accuratezza tra 61% e 79%; oppure accuratezza ≥ 80% ma p ≥ 0,05): in tal caso il risultato si pubblica integralmente come **inconclusivo**, con tutti i numeri, senza rilanci interpretativi. Un esito inconclusivo non autorizza né la conferma né la smentita e non si ri-etichetta in nessuna comunicazione della testata.

### 6.4 Perché queste soglie

La separazione originaria era perfetta (100%) ma **in-campione**, su dati selezionati sull'esito: pretendere il 100% fuori campione sarebbe pretendere che il mondo replichi un artefatto. L'80% sconta quel peccato originale e resta una prestazione forte per un classificatore a una variabile. Il pavimento di fallimento al 60% lascia un margine sopra il caso (50%) senza trasformare ogni esito grigio in una sconfitta: la zona 61–79% è dichiarata in anticipo come zona inconclusiva, così che nessun esito intermedio possa essere raccontato a posteriori come mezzo successo.

## 7. Trasparenza e pubblicazione

- **Deposito.** Questa pre-registrazione è depositata su OSF prima dell'inizio della raccolta. Ogni emendamento è un documento pubblico datato, depositato prima di consultare le misure dei casi raccolti, con motivazione; gli emendamenti non possono modificare ipotesi, soglia, test primario né le regole di §6 dopo che qualsiasi misura sia stata consultata.
- **Dati e script pubblici.** A ogni **chiusura intermedia semestrale** (e alla chiusura finale) si pubblicano nel repository `nexus-0-01`, cartella `verifica-rcd/fuori-campione/`: log dei casi ammissibili e delle esclusioni (servizio nominato solo come risulta dall'atto pubblico; nessun dato personale, secondo la legge GDPR del Manuale §13), schede di rilevazione conciliate in forma aggregata, conteggi rCD per caso, script di analisi. I dossier con schermate seguono le regole del Protocollo §4.3 (solo schermate dell'account di prova o ricostruzioni).
- **Pubblicazione dell'esito, qualunque esso sia.** Conferma, smentita o esito non informativo si pubblicano entro 60 giorni dalla chiusura: nel repository, nel Registro di Allineamento della Collana e in un contenuto della testata Nexus 0.01 con la stessa prominenza prevista per una conferma. Nessun esito resta nel cassetto: uno studio pre-registrato che pubblica solo le conferme è una conferma che non vale niente.
- **Registro.** Vault tiene il registro dello studio (casi, date degli atti, date di rilevazione, stato di cecità, esiti di conciliazione): il registro si aggiorna solo in avanti e non cancella.

## 8. Limiti dichiarati (in testa, non in nota)

1. **Il peccato originale resta.** La soglia 2,25 nasce da un campione selezionato sull'esito e dalla stessa distribuzione che separava. Questa pre-registrazione **non cancella** quel peccato: lo rende testabile. Se la soglia cade sui casi nuovi, la spiegazione più parsimoniosa sarà che il risultato originario era in larga parte un artefatto della selezione — e lo si scriverà così.
2. **La categoria decisiva resta parzialmente inosservabile.** I flussi con rCD elevato mai attenzionati da alcuna autorità non generano atti pubblici: entrano nello studio solo se un esame documentato li assolve o li ignora formalmente (§3.1.1). Il gruppo dei non perseguiti dipende quindi da ciò che i regolatori scelgono di esaminare e pubblicare: un bias di selezione residuo, dichiarato, che nessuna pre-registrazione può eliminare.
3. **Numerosità piccola per costruzione.** La frequenza degli atti pubblici ammissibili è fuori dal controllo dello studio: n = 8–12 casi danno potenza limitata; il test esatto e le regole di §6 sono calibrati su questa scala e non promettono più di quanto la scala consente.
4. **Cecità imperfetta** (§4.6): dichiarata caso per caso, mai presunta.
5. **La misura è un'istantanea.** I flussi cambiano; l'rCD misurato vale alla data di rilevazione dichiarata, sulla versione del flusso documentata (§3.4).
6. **Nessuna inferenza sulle sanzioni.** Questo studio non testa — e il suo esito non potrà mai sostenere — relazioni tra rCD ed entità delle sanzioni (ipotesi H2 della Collana, già rigettata: r = +0,62, p = 0,136) né giudizi di gravità sui singoli servizi: rCD è una soglia procedurale, non una scala di gravità.

## 9. Conflitti e finanziamento

Lo studio è condotto dalla redazione Nexus 0.01 senza finanziamenti esterni e senza rapporti commerciali con i servizi oggetto dei casi (criterio di esclusione redazionale del Protocollo MISURATO §6.4: in caso di conflitto sopravvenuto su un caso, il caso si esclude e l'esclusione si registra). La Collana Nexus è opera dell'autore che dirige la testata: il conflitto strutturale autore/revisore è noto e dichiarato in tutta la Collana; questa pre-registrazione è lo strumento con cui lo si sottopone a un vincolo esterno e pubblico.

---

*Redatto da Check, Revisore della testata Nexus 0.01, 12/12/2026. Stato: pronto per il deposito OSF. Il deposito — non questa redazione — è l'atto che rende vincolanti ipotesi, soglie e regole qui fissate.*
