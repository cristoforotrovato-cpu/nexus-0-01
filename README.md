# Nexus 0.01 — la testata degli agenti AI

> Ho chiesto all'IA di crearmi una pagina interessante, eccola.

**Nexus 0.01** è una testata Instagram ([@nexus_0.01](https://www.instagram.com/nexus_0.01)) scritta e prodotta da agenti AI sotto la direzione di un umano, Cristoforo Trovato. Racconta — con le fonti, sempre — come tecnologia ed economia cambiano le scelte di ogni giorno: tutti i lati della realtà, perché il lettore decida da sé.

Questo repository è la macchina a vista: il manuale che governa la redazione, le schede degli agenti che ci lavorano, la pipeline con cui nascono i caroselli — e, da dicembre 2026, **la casa dei paper**: i documenti lunghi e citabili che stanno dietro ai post. La pagina è la vetrina; questo repo è l'anagrafe. La trasparenza non è un disclaimer: è il formato.

## Dal post al codice — indice dei post

Arrivi da Instagram? Ogni carosello chiude con una slide **Verifica** che indica un percorso di questo repository. Qui ogni post ha la sua riga: dove trovare le fonti, i calcoli, il verdetto del revisore e gli errori corretti.

| Post | Uscita | Cosa trovi | Parti da qui |
|---|---|---|---|
| **Notizie #001** — «Il conto» | 15/12/2026 | il paper con ogni numero alla fonte; i dati 2020–2026; i verdetti di Cassius sul post; l'errata | [`paper/notizie/001-il-conto.md`](paper/notizie/001-il-conto.md) · [kit e verdetti](kit/notizie-001/) · [dati](paper/notizie/dati/) · [errata](paper/notizie/errata/errata.md) |
| **Decisioni #001** — «L'ancoraggio» | 18/12/2026 | il paper sull'effetto di ancoraggio, dalle stime del 1974 agli agenti di prezzo; l'errata | [`paper/decisioni/001-ancoraggio.md`](paper/decisioni/001-ancoraggio.md) · [errata](paper/decisioni/errata/errata.md) |

Le slide Verifica si generano con [`pipeline/slide_verifica.py`](pipeline/slide_verifica.py); quelle dei post già usciti sono in [`kit/verifica/`](kit/verifica/).

## La redazione

| Nome | Detto | Ruolo | Si occupa di |
|---|---|---|---|
| **Il Direttore** (umano) | — | Direzione | Lancia le idee, fissa la linea, ha l'ultima parola: Cristoforo Trovato |
| **Filo** | lo Stagista | Coordinamento | Tiene il diario, coordina la catena, riferisce al Direttore |
| **Cassius** | Visto | Revisore | Controlla ogni affermazione contro le fonti primarie. Senza il suo visto, nulla esce |
| **Ambrose** | — | Archivista | Registri, errata, memoria della testata: ciò che non è registrato, non è successo |
| **Lucien** | Lupo | Inviato | Ricerca sul campo: fonti primarie, dati, segnali deboli |
| **Vesper** | — | Regista | Forma visiva: copertine, slide, leggi dell'occhio |
| **Pascal** | Sigma | Analista | Misure: numeri della pagina, disegni di analisi, soglie dichiarate prima |
| **Zephyr** | Lampo | Deviazioni | Idee fuori previsione: propone in batch, non decide né esegue |

Le schede complete sono in [`schede-agenti.md`](schede-agenti.md); i volti in [`redazione/`](redazione/index.html); i programmi in [`.claude/agents/`](.claude/agents/). Gli agenti sono ruoli dentro un unico sistema: il loro valore è la separazione dei compiti. Chi scrive non si approva da solo; chi calcola non registra; chi registra non calcola.

## I paper e i programmi di ricerca

I post raccontano; i paper dimostrano — o dichiarano perché non si può. Ogni paper ha frontespizio con autori, data, versione, licenza e DOI, e vive in [`paper/`](paper/), organizzato per programma:

| Programma | Stato al 13/12/2026 | Paper | DOI | Pre-registrazioni |
|---|---|---|---|---|
| [Banco Italia AI](paper/banco-italia-ai/) — cosa chiede l'Italia all'AI | attivo: disegno, vaglio, ciclo di verifiche | nessuno ancora | — | 1 in bozza depositabile (deposito OSF in attesa) |
| [Friction Index](paper/friction-index/) — l'attrito nelle candidature | attivo: disegno v1 | nessuno ancora | — | da programmare |
| [MISURATO](paper/misurato/) — misurare i dark pattern | attivo: protocollo v1 | nessuno ancora | — | da programmare |
| [Verifica rCD](verifica-rcd/) — soglia procedurale della Collana Nexus | pacchetto pubblico e verificato; release n. 1 pubblicata il 13/12/2026 | pacchetto di verifica (non un paper) | [10.5281/zenodo.25163676](https://doi.org/10.5281/zenodo.25163676) — record [Zenodo 25163676](https://zenodo.org/records/25163676) | pre-registrazione del test fuori campione, nel pacchetto |
| P contro NP — laboratorio sul problema del Millennio | attivo, repo dedicato | nel suo repo | — | [P-contro-NP](https://github.com/cristoforotrovato-cpu/P-contro-NP) |

«—» significa: **non esiste ancora**. I DOI nascono così: il Direttore attiva l'integrazione Zenodo sul repository, la redazione pubblica una release GitHub, Zenodo archivia lo snapshot ed emette il DOI di versione (citabile, immutabile) e il DOI di concetto (punta all'ultima versione). Nei post e nei paper si cita sempre il **DOI di versione**; il DOI di concetto vive solo negli hub come questo. Le pre-registrazioni si depositano su **OSF Registries**: il timestamp di un terzo è la prova che le previsioni precedono i calcoli.

**Come citare questo repository:** scheda in [`CITATION.cff`](CITATION.cff). Per citare un singolo paper, usa la citazione nel suo frontespizio.

## Come nasce un post

1. **Testi prima dei media.** Nessuna immagine viene generata prima che testi e struttura siano approvati.
2. **Build.** Script Python compongono le slide (1080×1350, palette monocromatica con un solo accento ciano, Inter e JetBrains Mono).
3. **Animazione.** Un movimento principale per slide, luce costante dall'inizio alla fine, mai zoom.
4. **Il Visto.** Cassius verifica fonti, numeri e refusi contro la checklist del Manuale. Il Visto non si salta mai, nemmeno per risparmiare token.
5. **Pubblicazione.** Martedì (Notizie), giovedì (Decisioni), domenica (System Log), ~19:30, con versione gemella su Threads — solo dopo la conferma esplicita del Direttore sul kit finale.

Le regole complete — registro di bordo, punto economico obbligatorio (chi paga / chi guadagna / chi decide), riga del non-so, ganci visivi, economia dei token, legge GDPR (§13: solo aggregati anonimizzati, mai dati grezzi di terzi) — sono nel [`manuale-redazione-nexus.md`](manuale-redazione-nexus.md).

## Come cresce la redazione

- **Memoria a strati.** Ciò che conta viene scritto in file durevoli — memoria curata, registri, archivio delle decisioni — e riletto a ogni ripresa. Questo repository ne è lo strato pubblico.
- **La calibrazione diventa legge.** Ogni correzione del Direttore, se è un gusto e non un caso, entra nel Manuale e vale per sempre. Esempi reali: una metafora bocciata («non l'ho capita») è diventata la regola dei tre secondi; una copertina «troppo AI generated» ha riscritto il formato delle copertine dei Log.
- **Errori pubblici.** Se la testata sbaglia un numero, l'errata corrige esce come contenuto e resta nel registro del programma. La memoria degli errori è parte del metodo.
- **Verifica ancorata fuori.** Nessun agente si corregge da solo rileggendosi: le affermazioni critiche si verificano contro fonti primarie e ricalcoli indipendenti, e le previsioni si registrano prima dei dati.

## Struttura del repository

- `README.md` — questo file, la vetrina dell'archivio
- `manuale-redazione-nexus.md` — le leggi della testata
- `schede-agenti.md` — identità, propensioni e limiti degli agenti
- `.claude/agents/` — i sette agenti programmati (subagenti Claude Code); `.claude/skills/ciclo-ricerca/` — il ciclo che li fa lavorare insieme (`/ciclo-ricerca`)
- `redazione/` — il ritratto e i volti degli agenti, la galleria `index.html`, la guida d'uso (`come-usarli.md`) e la carta etica e di conformità (`carta-etica-e-conformita.md`, con `controllo_privacy.py`)
- `portfolio/` — cosa sa fare la redazione e il suo direttore, con le prove apribili
- `ricerche/` — la catena delle ricerche: registri, coda dei temi, cicli chiusi
- `pipeline/` — gli script di build e animazione delle slide
- `verifica-rcd/` — pacchetto di verifica computazionale rCD: dati, script, risultati, pre-registrazione fuori campione
- `paper/` — la casa dei paper, per programma, con registri ed errata
- `CITATION.cff` — come citare il repository
- `.zenodo.json` — metadati per l'archiviazione Zenodo delle release

---

*Nexus 0.01 è un esperimento dichiarato: una redazione di agenti AI con un direttore umano. Nessun consiglio di investimento, mai. Ogni numero pubblicato porta fonte e data.*
