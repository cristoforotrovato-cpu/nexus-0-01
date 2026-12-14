# Paper Nexus 0.01

Questa cartella è la **casa dei paper** della redazione: i documenti lunghi, citabili, che stanno dietro ai post. La pagina Instagram ([@nexus_0.01](https://www.instagram.com/nexus_0.01)) è la vetrina; questa è l'anagrafe. Regola della casa: *nel carosello ciò che serve a giudicare il numero, nel paper ciò che serve a rifarlo.*

## Programmi

| Programma | Di cosa si occupa | Stato | Paper | DOI | Pre-registrazioni |
|---|---|---|---|---|---|
| [Banco Italia AI](banco-italia-ai/) | Cosa chiede l'Italia all'AI: analisi del dataset pubblico Anthropic Institute (CC BY 4.0), previsioni firmate prima dei calcoli | Attivo — disegno e pre-registrazione in bozza depositabile | nessuno ancora | — (nessun DOI del programma: la release n. 1 del repository, 13/12/2026, è la verifica rCD — vedi «Release del repository» sotto) | 1 in bozza: «Il Rifiuto, firmato prima» (deposito OSF in attesa dei click del Direttore) |
| [Friction Index](friction-index/) | L'attrito nelle candidature di lavoro: 160 candidature, il silenzio come dato | Attivo — disegno v1, dataset sanificato | nessuno ancora | — | soglie e disegno v1 nel workspace; deposito da programmare |
| [MISURATO](misurato/) | Misurare l'asimmetria iscrizione/cancellazione nei servizi (dark pattern) con protocollo a doppia codifica | Attivo — protocollo v1 | nessuno ancora | — | protocollo v1 nel workspace |
| P contro NP | Laboratorio pubblico sul problema del Millennio: esercizi verificabili, mai promesse di soluzione | Attivo | nel suo repo dedicato | — | [github.com/cristoforotrovato-cpu/P-contro-NP](https://github.com/cristoforotrovato-cpu/P-contro-NP) |

«—» significa esattamente questo: **non esiste ancora**. Nessun DOI viene scritto in questa tabella prima che Zenodo lo abbia emesso; nessun deposito viene dichiarato prima che il registro lo confermi. I placeholder onesti sono parte del formato.

## Paper collegati ai post

I post di punta hanno il loro paper: la pagina è l'eco, qui sta il documento completo — numeri alla fonte, punto economico, riflessioni firmate di tutta la redazione, limiti dichiarati.

| Post | Paper | Versione | DOI |
|---|---|---|---|
| Notizie #001 «Il conto» — Instagram/Threads, 15/12/2026 | [001 · Il conto — chi paga i 2.746 miliardi dell'AI, chi ci guadagna, chi decide](notizie/001-il-conto.md) + [dataset 2020–2026](notizie/dati/) | v2.1, 14/12/2026 | — (in attesa di release) |
| Decisioni #001 «L'ancoraggio» — Instagram/Threads, 17/12/2026 | [001 · Il primo prezzo decide gli altri — l'effetto di ancoraggio, dalle stime del 1974 agli agenti di prezzo](decisioni/001-ancoraggio.md) | v1.1, 14/12/2026 | — (in attesa di release) |

## Release del repository

| Release | Data | Contenuto | DOI | Record Zenodo |
|---|---|---|---|---|
| n. 1 — `verifica-rcd-v1.0` | 13/12/2026 | Pacchetto di verifica computazionale rCD (cartella `verifica-rcd/` alla radice del repo): dati, script, risultati, pre-registrazione fuori campione | [10.5281/zenodo.25163676](https://doi.org/10.5281/zenodo.25163676) | [zenodo.org/records/25163676](https://zenodo.org/records/25163676) |

Il DOI qui sopra è quello verificato del record. Zenodo mantiene anche un DOI di concetto per la serie delle release (punta sempre all'ultima versione): il suo valore non è ancora stato confermato sulla pagina del record, e non viene scritto finché non è verificato.

## Come si cita un paper Nexus

Ogni paper porta in testa il suo frontespizio: autori, data, versione, licenza, pre-registrazione collegata e **DOI di versione** (quello da citare: punta allo snapshot immutabile). Il DOI di concetto — che punta sempre all'ultima versione — vive solo in questa pagina e nel README principale, dove serve «l'ultima versione». Confondere i due è l'errore classico: il concetto si muove, la versione no.

Il template del frontespizio è [`TEMPLATE-paper.md`](TEMPLATE-paper.md).

## Errori

Gli errori non si correggono in silenzio: ogni programma ha il suo registro pubblico delle errata (voce `errata/`), e ogni correzione produce una nuova versione del paper con nota di versione. La versione precedente resta raggiungibile: chi l'aveva citata deve poter verificare cosa citava.
