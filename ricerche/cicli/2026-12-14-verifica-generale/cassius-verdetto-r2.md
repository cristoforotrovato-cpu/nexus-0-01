# Verdetto del Revisore, secondo giro (r2): correzioni di Filo sui tre paper

**Cassius (Visto) · 14 dicembre 2026 · ciclo `2026-12-14-verifica-generale`**

Perimetro: solo le sezioni modificate dal commit `95855d0` («Paper: correzioni della verifica generale»). Il commit successivo `54c1bd1` (font del kit) non tocca `paper/`, quindi il diff di riferimento è `95855d0~1..95855d0`. Ho confrontato le correzioni con `cassius-verdetto.md` (r1) e con `filo-correzioni.md`.

Budget: 1 ricerca web su 3 (Schley & Weingarten, *Management Science*). Ho fatto anche un tentativo con curl sui due URL AGCM, che non conta come ricerca: tutti e due i domini sono rifiutati dal proxy della sessione (403), quindi il link resta non verificato.

Ricalcoli indipendenti di questo giro: 600/200 = ×3,0; 840/600 = ×1,4; 1.500/840 = ×1,786, cioè ×1,79; (1.500/200)^(1/3) = ×1,957, cioè ×1,96; dal 15/01/2026 al 12/11/2026 = 301 giorni; 2.746/2.527,845 = +8,63%, cioè +8,6%. Tutti coincidono con il testo corretto. Nessun numero nuovo non derivato: i valori introdotti vengono dal r1, dal §10.4 del paper o dalla versione pubblicata di Schley & Weingarten, riverificata qui sotto.

---

## 1. Notizie n. 001 «Il conto» (v2.1 → v2.2)

| # r1 | Correzione richiesta | Dove | Esito | Nota |
|---|---|---|---|---|
| 1 | Cahn: rilettura del primario con l'originale inglese accanto | §2.3, §3 voce 4, Rif. 7, nota di versione, errata E-01 | **riserva dichiarata** | Non è applicabile senza il primario. Il paper ora lo dichiara in quattro punti («verifica sul testo primario di Cahn in corso») e dice che la stampa riporta la cornice opposta. Sostanza dell'errata invariata, come richiesto |
| 2 | «traduzione nostra» sulla citazione tra caporali | §2.3, due citazioni | APPLICATA | «(traduzione della redazione)» su tutte e due le citazioni; sulla seconda c'è anche il rinvio all'originale |
| 3 | Titolo «AI's $840B question» → fonte vera, condizione dei ~210 mld | §2.3, tabella, riga 2025 | APPLICATA | Ora è una descrizione tra parentesi quadre, con la condizione del run-rate NVIDIA ~210 mld e il titolo dichiarato «da confermare» (riserva dichiarata) |
| 4 | Quattro edizioni / tre revisioni, 301 giorni, +8,6% | Riassunto, Abstract IT/EN, §2.1, §5 S2 | APPLICATA | Valori ricalcolati e esatti. Nel corpo non resta nessun «quattro volte», «undici mesi» o «8,7» |
| 4-bis | (non richiesta) §7: «si è mossa quattro volte in un anno» | §7, «L'opacità…» | APPLICATA, corretta | «rivista al rialzo tre volte in circa dieci mesi»: coerente con §2.1 e §10.4. Estensione legittima: era la stessa affermazione errata, sfuggita al mio r1 |
| 5 | «raddoppia a ogni annata» → forma di N6 | §5, caption e misure | APPLICATA | Passi ×3,0, ×1,4, ×1,79; media geometrica ×1,96; ×7,5 in tre annate. Forma esatta |
| 6 | Titolo del post di Friar | Rif. 13 | APPLICATA | Virgolettato tolto, «titolo da verificare su openai.com» (riserva dichiarata). Cifre invariate |
| 7 | 2.746 da rileggere sul comunicato Gartner del 12/11/2026 | nota di versione v2.2 | **riserva dichiarata** | La nota di versione dice in modo esplicito: «Restano aperti (non risolvibili senza accesso ai primari): la rilettura del 2.746 sul comunicato Gartner del 12/11/2026». Basta per la regola del giro |
| 8 | «euro» → «dollaro» | §7, Zephyr | APPLICATA | — |
| — | Registro errata | `paper/notizie/errata/errata.md` | APPLICATA | E-01…E-05 sono coerenti con le correzioni. Le entità corrispondono al r1 |

**Nuovi problemi:** nessuno bloccante. Due consigli:
- (a) E-02, «Artefatto colpito»: aggiungere «e §7» (la nota di versione lo cita, il registro no).
- (b) Riassunto: «in tutte e quattro le sue edizioni del 2026 (quattro edizioni per lo stesso anno, …)» ripete l'informazione. È una questione di stile, non un errore.

Fuori perimetro (kit del post, non nel repository): il paper dice che la riga del §5 «sta nella caption del post». La caption del kit v3 va allineata a «quasi raddoppia in media ogni annata» prima dell'uscita del 15/12.

**Conformità — Notizie 001**
- Dati personali: lo script è pulito. Sono nominate solo figure pubbliche nel loro ruolo. CHIUSO.
- AI Act e trasparenza: invariata rispetto al r1 (colophon e riga finale). CHIUSO.
- Diritto d'autore e licenze: la traduzione ora è dichiarata (voce 20). CHIUSO.
- Temi sensibili: nessuno. CHIUSO.

**Riserve dichiarate (non bloccanti):** testo primario di Cahn e originale inglese; 2.746 sul comunicato Gartner del 12/11/2026; titolo del post di Cahn di giugno 2025; titolo del post di Friar.

**Verdetto Notizie 001 v2.2: APPROVED** (con le riserve dichiarate qui sopra)

---

## 2. Decisioni n. 01 «Il primo prezzo decide gli altri» (v1.1 → v1.2)

| # r1 | Correzione richiesta | Dove | Esito | Nota |
|---|---|---|---|---|
| 1 | Schley & Weingarten: versione pubblicata, valori pubblicati, tolto «la fonte è un preprint», errata E-01 | Abstract IT/EN, §2, §7 (punti 2 e 3), Riferimenti, `errata.md` | APPLICATA | Riverificati in questo giro sulla scheda del primario INFORMS (pubsonline, DOI 10.1287/mnsc.2023.03238): 2.601 effetti, 1.280 confronti, g = 0,825. IC [0,765; 0,884] e I² 93,73% vengono dal r1. Il preprint è dichiarato come versione precedente, con i suoi valori. E-01 è completa e porta la proporzione corretta (regola 4) |
| 2 | r = 0,267 e IC da rileggere sul testo integrale di Li et al. | nota di versione v1.2 | **riserva dichiarata** | «valore puntuale non ancora raggiunto alla fonte primaria»: dichiarazione esplicita, basta |
| 3 | (consiglio) Fish et al., versione v5 | Riferimenti | NON APPLICATA (non bloccante) | Filo l'ha lasciata per scelta dichiarata. Resta un consiglio |

**Nuovi problemi:** nessuno bloccante. Tre consigli:
- (a) Riferimento *Management Science* senza anno né volume. La scheda INFORMS è nel percorso `/doi/fpi/` (pubblicazione online anticipata), quindi l'omissione è difendibile. Scrivere «(pubblicato online; anno e volume da completare)» invece di lasciare la voce senza data.
- (b) Il titolo dell'articolo in corsivo insieme alla rivista: in APA il titolo dell'articolo va in tondo.
- (c) §7, quinto punto: «meta-studio pre-registrato (2025)». La scheda di ricerca attribuisce il meta-studio (N = 1.968) al preprint; il mio r1 lo dava come confermato anche nella versione pubblicata. Per prudenza conviene attribuirlo esplicitamente al preprint SSRN 2025, che resta nei Riferimenti.

Da aggiornare a cura di Filo: riga 37, «Verdetto di Cassius sulla v1.2: da richiedere» → l'esito di questo r2.

**Conformità — Decisioni 01**
- Dati personali: lo script è pulito. CHIUSO.
- AI Act e trasparenza: invariata (colophon e riga finale). CHIUSO.
- Diritto d'autore e licenze: citazioni brevi, nessun dataset. CHIUSO.
- Temi sensibili: nessuno. CHIUSO.

**Riserve dichiarate (non bloccanti):** Li, Maniadis & Sedikides (2021), r = 0,267 [0,194; 0,338] sul testo integrale.

**Verdetto Decisioni 01 v1.2: APPROVED** (con la riserva dichiarata qui sopra)

---

## 3. Verifiche n. 001 — Mathur et al. (v1.1 → v1.2)

| # r1 | Correzione richiesta | Dove | Esito | Nota |
|---|---|---|---|---|
| 1 | Dichiarazione di trasparenza AI | in testa (riquadro), riga finale | APPLICATA | Stessa forma degli altri paper, con rinvio alla carta §2 |
| 2 | Artefatti «pubblicati a corredo» non presenti | Licenza, §3, §6.4.2, §11 (due voci) | APPLICATA | Ogni occorrenza ora dice «non ancora pubblicati nel repository: saranno aggiunti in una versione successiva». In tutto il file non resta nessun «a corredo» riferito a file Nexus (la riga 219 riguarda dataset di terzi ed è corretta). Nessun percorso inventato |
| 3 | «183 siti nell'abstract; 234 istanze su 183 siti nel corpo» | §2 | APPLICATA | Forma esatta |
| 4 | URL del PDF AGCM PS13027 | §11 | **riserva dichiarata** | Annotato «da verificare» insieme all'URL alternativo. In questo giro www.agcm.it ed en.agcm.it sono rifiutati dal proxy (403): non verificabile da qui |

**Nuovi problemi:** nessuno. La nota di versione v1.2 dichiara i risultati invariati, e lo sono: le sezioni dei risultati non sono state toccate.

**Conformità — Verifiche 001**
- Dati personali: lo script è pulito. Le stringhe con nomi del dataset di Mathur non sono riprodotte. CHIUSO.
- AI Act e trasparenza: dichiarazione aggiunta in testa e in coda (carta §2). CHIUSO.
- Diritto d'autore e licenze: il dataset GPL-3.0 non è ridistribuito. La mancanza degli artefatti CC BY ora è dichiarata (voce 19 soddisfatta dalla dichiarazione). CHIUSO.
- Temi sensibili: nessuno. CHIUSO.

**Riserve dichiarate (non bloccanti):** URL del PDF del provvedimento AGCM PS13027.

**Verdetto Verifiche 001 v1.2: APPROVED** (con la riserva dichiarata qui sopra)

---

## Controllo privacy

`python3 redazione/controllo_privacy.py paper` → «Nessun possibile dato personale trovato.» (exit 0).

## Fonti di questo giro

- [Fifty Years of Anchoring Effects: A Theoretical Reintegration and Meta-Analysis — *Management Science*, INFORMS](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2023.03238) (scheda di ricerca)
- [50 Years of Anchoring — preprint, Sciety/OSF](https://sciety.org/articles/activity/10.31234/osf.io/teq7k)
- Diff `git diff 95855d0~1 95855d0 -- paper/`; ricalcoli in Python riportati sopra.

**APPROVED** — Notizie 001 v2.2, Decisioni 01 v1.2 e Verifiche 001 v1.2 possono uscire. Le riserve dichiarate (Cahn primario, Gartner 2.746, Li r = 0,267, titoli dei post di Cahn 2025 e di Friar, URL AGCM) restano aperte nel testo e vanno chiuse alla prima sessione con accesso ai primari.

*Il Revisore indica, non riscrive: le correzioni le applica Filo.*
