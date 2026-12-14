---
name: ciclo-ricerca
description: Fa lavorare i sette agenti di Nexus 0.01 (Filo, Lucien, Cassius, Ambrose, Pascal, Vesper, Zephyr) in un ciclo di ricerca completo che produce una ricerca NUOVA, verificata e registrata. Usalo quando si chiede di avviare la redazione, fare una nuova ricerca, «far lavorare gli agenti», o con /ciclo-ricerca [tema opzionale].
---

# Ciclo di ricerca — Nexus 0.01

Tu sei il **caporedattore di turno**: non scrivi i contenuti, passi il lavoro agli agenti (strumento Agent, `subagent_type` = nome dell'agente) e controlli che ognuno consegni il suo file. Ogni agente riceve nel prompt: il percorso della cartella del ciclo, i file da leggere, il file da scrivere. Gli agenti non vedono questa conversazione: dai loro tutto ciò che serve.

Argomento opzionale: un tema del Direttore. Se manca, il tema lo sceglie la redazione.

## 0. Apertura
- Data di oggi `AAAA-MM-GG`. Cartella: `ricerche/cicli/AAAA-MM-GG-<slug-breve>/` (lo slug si fissa dopo il passo 1; se il tema è già dato, subito).
- Leggi `ricerche/coda-temi.md` e `ricerche/registro-ricerche.md` per avere il quadro.

## 1. Novità e idee (in parallelo, un solo messaggio con tre chiamate)
- **ambrose** → `00-novita.md`: controllo di novità sul tema dato (o, se manca, sui primi temi della coda): precedenti, verdetto NUOVO/VARIANTE/DOPPIONE, lente e dominio meno battuti, domande aperte maturate.
- **zephyr** → `02-deviazioni.md`: batch di 7 deviazioni; se c'è un tema, angoli inattesi su quel tema; altrimenti temi nuovi, privilegiando lenti e domini meno battuti (vedi «Bilanciamento» nel registro).
- **lucien** → `01-segnali.md`: giro di orizzonte dell'attualità degli ultimi 7 giorni sull'ambito (§17: AI al centro — spesa, diffusione, numeri; Italia prima), 3–5 segnali con fonte.

## 2. Scelta del tema
Scegli **un** tema con questa precedenza: (a) tema del Direttore; (b) segnale di Lucien o idea di Zephyr che Ambrose giudica NUOVO e che tocca una lente/dominio poco battuti; (c) primo tema della coda. Mai un DOPPIONE: se è una VARIANTE, l'angolo nuovo va dichiarato. Rinomina la cartella con lo slug.

## 3. Brief → ricognizione
- **filo** → `03-brief.md`: domanda in una riga, perché è nuova (cita `00-novita.md`), lente, dominio, cosa cercare, quale dato italiano serve.
- **lucien** → `04-ricognizione.md`: schede fonte secondo il suo formato, gerarchia §21, almeno una fonte istituzionale o peer-reviewed per ogni numero centrale, chiusura con i segnali deboli.

## 4. Numeri e sintesi (in parallelo)
- **pascal** → `05-numeri.md` + `calcoli.py` (eseguito: l'output va incollato in `05-numeri.md`).
- **filo** → `06-sintesi.md`: la ricerca in forma leggibile (fatto → numero con fonte → punto economico a quattro voci → non-so classificati → strumento gratuito per il lettore → classificazione misura/ipotesi/non-so di ogni affermazione). Filo deve leggere `04-ricognizione.md`; i numeri derivati li prende da `05-numeri.md` se pronto, altrimenti li marca «[da verificare con Pascal]».
  Se Filo ha marcato numeri, dopo Pascal fagli fare un passaggio di allineamento.

## 5. Verdetto
- **cassius** → `07-verdetto.md`: verifica alla fonte di `06-sintesi.md` e `05-numeri.md`, tabella delle affermazioni, checklist pertinente, sezione **Conformità** (esegue `python3 redazione/controllo_privacy.py` sulla cartella del ciclo; GDPR, AI Act, diritto d'autore, temi sensibili secondo `redazione/carta-etica-e-conformita.md`), verdetto.
- Se **EDITABILE**: **filo** applica tutte le correzioni in un'unica passata su `06-sintesi.md`, poi **cassius** riverifica (scrive `07-verdetto-r2.md`). Massimo **due giri**: se dopo il secondo è ancora EDITABILE, il ciclo si chiude come «EDITABILE — al Direttore», senza forzare.

## 6. Regia (solo se APPROVED)
- **vesper** → `08-regia.md`: brief visivo del possibile carosello. Niente immagini generate.

## 7. Chiusura e memoria
- **ambrose** → aggiorna `registro-ricerche.md` (riga del ciclo + bilanciamento), `domande-aperte.md` (i non-so), `registro-estro.md` (le deviazioni non usate con il loro perché), `coda-temi.md` (stato del tema scelto + segnali deboli di Lucien e le 1–2 migliori idee di Zephyr come nuovi candidati). Scrive `09-chiusura.md`: tre righe per il Direttore.

## 8. Consegna
- Commit sul branch di lavoro con messaggio `Ciclo di ricerca AAAA-MM-GG — <tema> (<verdetto>)`. Non pubblicare nulla fuori dal repository: post e paper li decide il Direttore.
- Al Direttore, in italiano e in poche righe: la domanda, il verdetto, i 2–3 numeri chiave con fonte, il non-so principale, cosa entra in coda per il prossimo ciclo.

## Regole del turno
- **La carta prevale su tutto:** `redazione/carta-etica-e-conformita.md`. Nessun dato personale di terzi nei prompt che passi agli agenti. Se un tema tocca suicidio, minori o vittime, dillo esplicitamente a ogni agente nel prompt.
- Ogni agente fa **solo** il suo mestiere (vedi le schede in `.claude/agents/`): chi scrive non si approva; chi calcola non registra; chi registra non calcola.
- Se un agente consegna senza il suo file, rimandaglielo una volta con l'errore preciso; poi annota il buco in `09-chiusura.md`.
- Budget (§12): niente passaggi ripetuti per lucidare; la verifica non si salta mai.
