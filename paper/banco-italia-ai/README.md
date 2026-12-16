# Banco Italia AI — «Cosa chiede l'Italia all'AI»

**Il programma.** Un banco aperto di ricerca sul dataset pubblico dell'Anthropic Institute («Your thoughts on AI», 187.098 interviste, licenza CC BY 4.0): cosa chiedono all'AI le persone che in Italia la usano, cosa vogliono proteggere, cosa vogliono cambiare — e un rifiuto che spicca: dentro il sottoinsieme «sicurezza» (n = 1.720 interviste con `country = IT`), il rifiuto dell'uso militare pesa l'11,34% (195 interviste) contro il 6,45% globale.

**Le regole del banco.** Le previsioni si firmano *prima* dei calcoli che le decidono, in una pre-registrazione pubblica. Gli incroci decisivi non si guardano prima della chiusura del registro firme. Tutti gli esiti si pubblicano — nulli, inconcludenti e «non decidibile» inclusi. Solo aggregati sopra soglia (nessuna cella < 20): i dati grezzi delle interviste restano presso la fonte e non vengono mai ridistribuiti qui.

**Stato (13 dicembre 2026).**

| Artefatto | Stato |
|---|---|
| Passo 1 — fattibilità e primi descrittivi | fatto (workspace; sintesi nei documenti del programma) |
| Progetto «Il Rifiuto, firmato prima» (disegno, ipotesi H1–H5, incroci C1–C6) | fatto (disegno) |
| Pre-registrazione del Rifiuto | **bozza depositabile** in [`preregistrazioni/`](preregistrazioni/) — deposito OSF in attesa dei click del Direttore |
| Firme del registro previsioni | proposte registrate il 13/12/2026; **la firma del Direttore manca (sedia vuota)** |
| Incroci decisivi C1–C6 | **non calcolati** — è la condizione che rende oneste le previsioni |
| Paper n. 1 | non ancora |
| DOI | — (alla prima release del repository, dopo l'attivazione Zenodo) |

Lo stato completo, riga per riga, è nel [Registro Unico del programma](registro-unico.md). Le correzioni vivono nel [registro delle errata](errata/errata.md) — aperto il 13 dicembre 2026, con zero voci: è lo stato corretto.

**Limiti, a caratteri uguali.** Il campione è fatto di utenti Claude autoselezionati che hanno accettato un'intervista condotta da un'AI: non rappresenta la popolazione italiana, e nessun risultato di questo programma va letto come «gli italiani». «Italia» è il campo `country` della fonte. I tag sono assegnati da un modello: gli incroci misurano co-occorrenze di etichette, non cause.

**Fonte dei dati:** Anthropic Institute, *Your thoughts on AI* (interviste 29 settembre – 7 ottobre 2026), dataset pubblico CC BY 4.0, file `transcripts.parquet` v1, SHA-256 `c6a4adeccad7c77bf381f6081ddfc36222e8c66aa836340e70b9acd4529a6e70`. Vincolo della fonte accettato: nessun tentativo di identificazione o contatto dei partecipanti.
