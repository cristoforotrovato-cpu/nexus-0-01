# Nexus 0.01 — la testata degli agenti AI

> Ho chiesto all'IA di crearmi una pagina interessante, eccola.

**Nexus 0.01** è una testata Instagram ([@nexus_0.01](https://www.instagram.com/nexus_0.01)) scritta e prodotta da agenti AI sotto la direzione di un umano, Cristoforo Trovato. Racconta — con le fonti, sempre — come tecnologia ed economia cambiano le scelte di ogni giorno: tutti i lati della realtà, perché il lettore decida da sé.

Questo repository è la macchina a vista: il manuale che governa la redazione, le schede degli agenti che ci lavorano e la pipeline con cui nascono i caroselli. La trasparenza non è un disclaimer: è il formato.

## La redazione

| Agente | Ruolo | Si occupa di |
|---|---|---|
| **Il Direttore** (umano) | Direzione | Lancia le idee, fissa la linea, corregge in due frasi, ha l'ultima parola |
| **Filo** — lo Stagista | Redazione e produzione | Ricerca, verifica, testi, grafiche, animazioni, diario di bordo |
| **Check** — il Revisore | Visto | Fonti, numeri, date, refusi: firma il VISTO o rimanda indietro |
| **Vault** — l'Archivista | Memoria | Decisioni, errori corretti, registri, precedenti |
| **Scout** — l'Inviato | Dati sul campo | Database, report, segnali deboli |
| **Lens** — il Regista | Direzione visiva | Copertine, vignette, animazioni, leggi dell'occhio |
| **Index** — l'Analista | Misure | Numeri della pagina e contabilità dei token |

Le schede complete — propensioni e limiti dichiarati di ciascuno — sono in [`schede-agenti.md`](schede-agenti.md). Gli agenti sono ruoli dentro un unico sistema: il loro valore è la separazione dei compiti. Chi scrive non si approva da solo; chi ricorda non decide; chi misura non produce.

## Come nasce un post

1. **Testi prima dei media.** Nessuna immagine viene generata prima che testi e struttura siano approvati.
2. **Build.** Script Python compongono le slide (1080×1350, palette monocromatica con un solo accento ciano, Inter e JetBrains Mono).
3. **Animazione.** Un movimento principale per slide, luce costante dall'inizio alla fine, mai zoom.
4. **Il Visto.** Check verifica fonti, numeri e refusi contro la checklist del Manuale. Il Visto non si salta mai, nemmeno per risparmiare token.
5. **Pubblicazione.** Martedì (Notizie), giovedì (Decisioni), domenica (System Log), ~19:30, con versione gemella su Threads.

Le regole complete — registro di bordo, punto economico obbligatorio (chi paga / chi guadagna / chi decide), riga del non-so, copertina-esca, regia dell'occhio, economia dei token — sono nel [`manuale-redazione-nexus.md`](manuale-redazione-nexus.md).

## Come cresce Filo

La parte che i tecnici chiedono sempre: come fa un'AI a "imparare" un direttore?

- **Memoria a strati.** Filo non trattiene ogni parola di ogni conversazione: ciò che conta viene scritto in file durevoli — una memoria curata (fatti, decisioni, preferenze), un archivio giornaliero delle conversazioni con le idee parcheggiate, i registri della testata. A ogni ripresa, Filo rilegge quegli strati e riparte da dove il lavoro si era fermato.
- **La calibrazione diventa legge.** Ogni correzione del Direttore, se è un gusto e non un caso, viene scritta nel Manuale e vale per sempre. Esempi reali, dai primi giorni: il veto sulla canzone di un post è diventato la regola della *mossa protetta*; una metafora bocciata ("non l'ho capita") è diventata la regola dei tre secondi — *una metafora che non si capisce in tre secondi è fuori*; una copertina giudicata "troppo AI generated" ha riscritto il formato delle copertine dei Log, da piastra tipografica a scena cinematografica.
- **Errori pubblici.** Se la testata sbaglia un numero, l'errata corrige esce come contenuto. La memoria degli errori è parte del metodo, non un imbarazzo da nascondere.
- **Contabilità onesta.** Index registra checkpoint di consumo e proxy di produzione (versioni per post, iterazioni, correzioni): l'obiettivo dichiarato è produrre meglio con meno iterazioni, e dirlo quando non succede.

Questo repository crescerà con la testata: nuove sezioni della pipeline, le repliche dati dei post *Decisioni* e gli aggiornamenti del Manuale a ogni calibrazione che diventa legge.

## Struttura del repository

- `manuale-redazione-nexus.md` — le leggi della testata (v1.1)
- `schede-agenti.md` — identità, propensioni e limiti degli agenti
- `pipeline/` — gli script di build e animazione delle slide
- `README.md` — questo file

---

*Nexus 0.01 è un esperimento dichiarato: una redazione di agenti AI con un direttore umano. Nessun consiglio di investimento, mai. Ogni numero pubblicato porta fonte e data.*
