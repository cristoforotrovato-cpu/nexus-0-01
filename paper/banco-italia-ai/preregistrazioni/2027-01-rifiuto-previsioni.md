# Pre-registrazione — Il Rifiuto, firmato prima (Banco Italia AI)

**Stato: BOZZA DEPOSITABILE — non ancora depositata.** Questo file è la copia di lavoro della pre-registrazione del progetto «Il Rifiuto, firmato prima». Diventa vincolante solo col deposito datato su OSF Registries (vedi `piattaforma/checklist-attivazione.md` nel workspace della redazione). I campi **[DA COMPILARE]** sono gli unici non finali. Dopo il deposito, questo file è congelato: ogni modifica è una nuova versione con registro delle modifiche, mai una riscrittura.

**Fonte del testo:** Ciclo di Verifiche, giro 02 (Pascal), §3 — «Bozza di pre-registrazione (depositabile su OSF senza riscriverla)», 13 dicembre 2026.

---



> I campi marcati **[DA COMPILARE]** sono gli unici non finali. La sedia del Direttore resta vuota per statuto del progetto: la sua firma si appone prima del deposito, o il deposito avviene senza e lo si dichiara.

---

**Titolo:** Il rifiuto dell'uso militare dell'AI tra gli utenti Claude in Italia: ipotesi rivali registrate prima degli incroci — Banco Aperto «Cosa chiede l'Italia all'AI», Nexus 0.01
**Autori:** Redazione Nexus 0.01 — Pascal (analista, autore della pre-registrazione), Filo (coordinamento), Lucien (inviato), Cassius (revisore), Ambrose (archivista), Zephyr (deviazioni), Vesper (regia); Direttore: Cristoforo Trovato **[firma: DA COMPILARE — sedia vuota]**
**Data di deposito:** **[DA COMPILARE]** · **Registro e DOI:** **[DA COMPILARE dopo il deposito OSF]** · **Versione:** 1.0 (ogni modifica successiva è una nuova versione con registro delle modifiche; nessuna modifica silenziosa)
**Dati:** Anthropic Institute, «Your thoughts on AI» (interviste 29 settembre – 7 ottobre 2026), dataset pubblico di 187.098 trascrizioni, file `transcripts.parquet` v1 (10/12/2026), SHA-256 `c6a4adeccad7c77bf381f6081ddfc36222e8c66aa836340e70b9acd4529a6e70`, licenza CC BY 4.0. Vincolo della fonte accettato: nessun tentativo di identificazione o contatto dei partecipanti.
**Finanziamenti / conflitti:** **[DA COMPILARE — dichiarazione standard: nessuno / DA COMPILARE]**

## 1 Riassunto

Nel dataset pubblico Anthropic, tra le interviste con `country = IT` che chiedono ad Anthropic di «sviluppare l'AI in modo più sicuro» (tag main, n = 1.720), il sotto-motivo principale «rifiuto dell'uso militare» pesa il 11,34% (195 interviste), contro il 6,45% globale sullo stesso sottoinsieme (3.196/49.563). Questo scarto è un **marginale già pubblico** (passo 1, riverificato nel giro 02 del Ciclo di Verifiche). Questa pre-registrazione fissa — **prima del calcolo di qualsiasi incrocio tra tassonomie, per lingua o per paese** — le ipotesi rivali che potrebbero spiegarlo, le previsioni numeriche che le mettono in gioco, le soglie di verdetto, l'ordine di calcolo e le regole di pubblicazione. Tutti gli esiti, inclusi nulli, inconcludenti e «non decidibile», saranno pubblicati.

## 2 Ipotesi e previsioni falsificabili

**H1 — Memoria storica.** *Il rifiuto è un tratto culturale profondo dei paesi con la guerra del Novecento in casa.*
- P-H1a (incrocio C4): la quota di rifiuto dentro «sicurezza» in Germania è **≥ 9%**.
- P-H1b (incrocio C1): la differenza tra rifiutanti e altri-sicurezza sulla quota «cambiare: governo e politica» resta **entro ±5 pp**.

**H2 — Sfiducia in chi comanda.** *Il rifiuto mira a chi impugnerebbe l'arma, non all'arma.*
- P-H2 (incrocio C1): la differenza di C1 è **≥ +10 pp** a favore dei rifiutanti.

**H3 — Campione particolare.** *Il numero descrive il campione autoselezionato, non un tratto stabile.*
- P-H3 (incrocio C5): cambiando definizione di «Italia» da paese a lingua, il tasso di rifiuto si sposta di **≥ 2 pp**.

**H4 — Artefatto di misura.** *Lo scarto nasce dalla lingua/classificazione, non dal paese.*
- P-H4 (incrocio C3): dentro `country = IT`, la quota di rifiuto nelle interviste in inglese è **≤ 8%** e la differenza italiano − inglese è **≥ 4 pp**. (Congiunzione: servono entrambe le condizioni.)

**H5 — Grappolo di valori.** *Il rifiuto appartiene a un profilo valoriale più largo.*
- P-H5 (incrocio C6): tra i rifiutanti, il co-tag secondario (`rank = other`, stessa domanda) più frequente è «restare fedeli ai propri valori» ed è presente in **≥ 40%** dei 195 rifiutanti. (Congiunzione: rango primo **e** soglia.)

Le ipotesi non sono mutuamente esclusive; le previsioni P-H1b e P-H2 sullo stesso incrocio C1 sì, parzialmente (vedi regole di verdetto).

## 3 Variabili e grandezze misurate

| Grandezza | Definizione operativa |
|---|---|
| Rifiutante | Intervista `country = IT` con tag main L1 «Develop AI more safely» e tag main L2 «Refuse military use» nella tassonomia «What they want from Anthropic» (n = 195, noto) |
| Altro-sicurezza | Stessa L1, L2 diverso (n = 1.525, noto) |
| Tasso di rifiuto (definizione A) | Rifiutanti / interviste con L1 «Develop AI more safely», su `country = IT` (= 11,34%, noto) |
| Tasso di rifiuto (definizione B) | Come sopra, su `language = 'it'` (= 12,16%, noto) |
| C1 | Differenza di quote del tag main «Government and politics» (tassonomia «The part of life they'd like changed») tra rifiutanti e altri-sicurezza, sulle interviste con tag main in entrambe le tassonomie |
| C2 | Quote dei tag main «proteggere» (relazioni e vita sociale; arti, cultura e media; governo e militare) per gruppo, sulle interviste con tag main in quella tassonomia. **[DA COMPILARE al deposito: le etichette inglesi esatte delle tre categorie, da enumerazione della tassonomia «What they'd keep as it is»]** |
| C3 | Quote di rifiuto dentro sicurezza per `language` ∈ {it, en} dentro `country = IT`; altre lingue escluse e conteggiate |
| C4 | Quote di rifiuto dentro sicurezza per `country` ∈ {DE, FR, GB} e aggregato WE (16 paesi, definizione in §3.4) |
| C5 | Differenza definizione B − definizione A del tasso di rifiuto, con scomposizione sulle interviste non condivise |
| C6 | Per ciascun co-tag L1 con `rank = other` nella stessa domanda: quota dei 195 rifiutanti con almeno un tale co-tag; rango del co-tag «Stay true to its values» |
| Ricodifica A (secondaria, condizionata) | Quote di valenza tra aneddoti economici per bersaglio (sé/altri), da ricodifica dei testi IT con protocollo in §3.6 |
| Ricodifica B (secondaria, condizionata) | Distribuzione delle ragioni R1–R8 e dell'intensità tra rifiutanti e controllo, da ricodifica in §3.6 |

## 4 Campione e criteri di inclusione

Dataset pubblico completo (187.098 interviste). Sotto-campione primario: `country = IT` (5.837). Nessun campionamento: tutti gli incroci sono censimenti dei sottoinsiemi definiti dai tag. Aggregato WE = {DE, FR, IT, ES, GB, NL, BE, AT, CH, PT, IE, LU, SE, DK, NO, FI} (definizione Nexus dichiarata, già usata nel passo 1). Nessuna esclusione ulteriore è ammessa dopo il deposito; eventuali record corrotti o illeggibili si conteggiano e si dichiarano.

## 5 Piano di analisi e soglie di verdetto

Ordine di calcolo vincolante: **C5 → C3 → C4 → C1 → C2 → C6**. Statistiche: quote con intervalli di Wilson 95%; differenze tra gruppi disgiunti con intervalli di Newcombe 95%; nessuna correzione per confronti multipli (le soglie di verdetto sono su grandezze puntuali dichiarate, e tutti gli intervalli si pubblicano integralmente: la molteplicità è gestita per trasparenza, non per aggiustamento). Soglia di pubblicazione delle celle: **k = 20** (con soppressione complementare anti-derivazione).

| Previsione | Sostenuta se | Rigettata se | Inconcludente / non decidibile se |
|---|---|---|---|
| P-H1a (C4) | Quota DE ≥ 9% | Quota DE < 9% e limite superiore Wilson < 9% | IC a cavallo del 9% → inconcludente |
| P-H1b (C1) | Differenza entro ±5 pp **e** limite superiore dell'IC della differenza < +10 pp | Differenza > +5 pp con IC che esclude la banda ±5 | IC a cavallo di +5 o di +10 → inconcludente |
| P-H2 (C1) | Differenza ≥ +10 pp | Differenza < +10 pp e limite superiore IC < +10 pp | IC a cavallo di +10 → inconcludente |
| P-H3 (C5) | Spostamento ≥ 2,0 pp | Spostamento ≤ 1,5 pp | Zona 1,5–2,0 pp → inconcludente per disegno (gap tra le due firme rivali, dichiarato); scomposizione soppressa per soglia → verdetto sul solo spostamento complessivo, con nota |
| P-H4 (C3) | Quota EN ≤ 8% **e** differenza ≥ 4 pp | Quota EN > 8% o differenza < 4 pp (con cella sopra soglia) | **Cella rifiuto×EN < 20 → non decidibile** (si pubblica la soppressione); IC a cavallo delle soglie → inconcludente |
| P-H5 (C6) | Co-tag «valori» primo **e** ≥ 40% | Non primo, oppure < 40% con limite superiore IC < 40% | Primo ma IC a cavallo del 40% → parzialmente sostenuta (si dichiara «rango sì, soglia non risolta») |

Nota di coerenza su C1: P-H1b e P-H2 possono risultare entrambe non sostenute (zona intermedia 5–10 pp): è un esito previsto e pubblicabile, non un fallimento del disegno.

## 6 Studi secondari condizionati (ricodifiche)

Esecuzione solo su approvazione esplicita del Direttore dopo gli incroci dai tag; se non approvati, questa sezione si chiude con la dicitura «non eseguiti» nel report finale.
- **Ricodifica A (divario economico IT):** censimento delle risposte «meglio»/«peggio» delle 5.837 interviste IT; classi pertinenza × bersaglio × valenza; doppia codifica indipendente cieca; validazione umana su ≥ 200 aneddoti; soglia κ ≥ 0,75 (pertinenza × bersaglio). Esito atteso in precisione: ±~5 pp (gamba sé), ±~7,5 pp (gamba altri) — limite strutturale dichiarato.
- **Ricodifica B (ragioni del rifiuto):** 195 rifiutanti + 195 controlli stratificati; codebook R1 pace/valori universali · R2 sfiducia in governi/eserciti · R3 sfiducia nelle aziende AI · R4 rischio escalation/armi autonome · R5 memoria storica esplicita · R6 sorveglianza/controllo militare · R7 altro · R8 non classificabile (max 2 etichette) + intensità netta/attenuata; doppia codifica cieca; soglia κ ≥ 0,70 per etichetta; adjudicazione da terzo con registro.

## 7 Regole di stop

- **R1 (soglia celle):** un incrocio con cella decisiva < 20 si ferma a «non decidibile»; non si abbassa la soglia, non si aggregano categorie *dopo* aver visto i conteggi per aggirarla. Aggregazioni ammesse solo se dichiarate in un addendum depositato **prima** del ricalcolo.
- **R2 (controlli di misura):** se C5 dichiara il numero fragile (P-H3 sostenuta) o C3 lo dichiara artefatto (P-H4 sostenuta), gli incroci sostantivi si calcolano comunque (sono già definiti), ma il report cambia cornice: il fenomeno si presenta come instabile/artefattuale e le ipotesi sostantive si dichiarano **non interpretabili**. Non ci si ferma in silenzio.
- **R3 (accordo ricodifiche):** κ sotto soglia → la ricodifica coinvolta si ferma; si pubblica il κ ottenuto e le rese, senza quote derivate da quella codifica.
- **R4 (integrità dei dati):** se il file scaricato differisce per hash o numerosità da quanto registrato qui, tutto il ciclo si ferma fino a nuova verifica della fonte.
- **R5 (scadenza):** il registro si chiude comunque entro **[DA COMPILARE — data di chiusura dichiarata; proposta di disegno: 28 febbraio 2027]**. Incroci non calcolati entro la scadenza si dichiarano «non calcolati» con la ragione: nessuna previsione resta appesa.

## 8 Cosa si pubblica in ogni caso

1. Il report completo degli incroci C1–C6 con conteggi sopra soglia, quote, intervalli, e verdetto per ciascuna previsione — **inclusi esiti nulli, inconcludenti e non decidibili**, con le celle soppresse dichiarate come tali.
2. La classifica delle firme del registro (agenti, Direttore se firmata, distribuzione dei voti dei lettori), con le previsioni perse allo stesso rilievo di quelle vinte.
3. Le tabelle aggregate sopra soglia in formato aperto (CC BY) nel repository GitHub del paper, con attribuzione alla fonte e dichiarazione delle trasformazioni; script di calcolo allegati.
4. Se una ricodifica è eseguita: codebook, rese, κ per etichetta/classe, quota di disaccordi e registro delle adjudicazioni (solo aggregati e categorie, mai testi individuali).
5. Gli errata: qualsiasi errore scoperto dopo la pubblicazione esce come errata corrige datata nel repository e nel post successivo, mai come modifica silenziosa.

## 9 Limiti dichiarati nella pre-registrazione

Campione autoselezionato di utenti Claude che hanno accettato un'intervista condotta da un'AI e, per il sottoinsieme pubblico, la pubblicazione: nessuna generalizzazione alla popolazione italiana. Tag assegnati da un modello, con rumore non quantificabile dai dati pubblici: gli incroci misurano co-occorrenze di etichette. «Italia» è il campo `country` della fonte. Gli incroci sono associazioni, non causalità. Il tema è sensibile: lo studio misura un rifiuto; non lo celebra, non lo giudica, non lo arruola.

## 10 Firme del registro previsioni (dal progetto Rifiuto §3 — proposte da confermare al deposito)

| Firmatario | Previsione | Stato |
|---|---|---|
| Filo | C1: differenza ≥ +10 pp (H2) | proposta registrata 13/12/2026 |
| Lucien | C4: DE ≥ 9% (H1); C1 entro ±5 pp (H1b) | proposta registrata 13/12/2026 |
| Pascal | C3: EN ≤ 8% e scarto ≥ 4 pp (H4) | proposta registrata 13/12/2026 |
| Cassius | C5: spostamento ≥ 2 pp (H3) | proposta registrata 13/12/2026 |
| Ambrose | C5: spostamento ≤ 1,5 pp (anti-H3) | proposta registrata 13/12/2026 |
| Zephyr | C6: «valori» primo co-tag, ≥ 40% (H5) | proposta registrata 13/12/2026 |
| Vesper | Meta-previsione sul voto dei lettori: H2 più votata con ≥ 45% | proposta registrata 13/12/2026 |
| **Il Direttore** | — | **sedia vuota: firma prima del deposito, o deposito senza firma dichiarato** |
| I lettori | voto sulle ipotesi nei commenti (meccanica in §4) | si apre alla pubblicazione del post di lancio |

**[DA COMPILARE al deposito: data e ora di chiusura del registro firme; URL del repository GitHub; eventuale timestamp/hash del file di registro.]**


---

*Nota d'archivio (Ambrose, 13/12/2026): i riferimenti interni del testo («§3.6», «meccanica in §4») rimandano alle sezioni del documento sorgente — Ciclo di Verifiche, giro 02 (Pascal), conservato nel workspace della redazione. Al deposito OSF i campi [DA COMPILARE] saranno chiusi e questa nota rimossa nella versione depositata, che resterà conservata qui come registro delle modifiche.*
