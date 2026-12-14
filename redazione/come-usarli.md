# Come far lavorare la redazione — guida per il Direttore

_Come si avviano i sette agenti, come collaborano e come entrano nella tua giornata. 14/12/2026._

## 1. Chi è chi (ritratto `ritratto-redazione.webp`, da sinistra)

| Nel ritratto | Agente | Cosa fa per te | Quando lo chiami |
|---|---|---|---|
| L'anziano con l'orologio da taschino | **Ambrose**, l'Archivista | memoria: cosa abbiamo già fatto e deciso | «cosa dicemmo di…», prima di ogni tema nuovo |
| Il ragazzo col binocolo e la sciarpa | **Lucien**, l'Inviato | trova fonti, dati, notizie fresche | «cerca», «cosa c'è di nuovo su…» |
| L'uomo in nero col timbro rosso | **Cassius**, il Revisore | verifica tutto alla fonte; APPROVED o EDITABILE | prima di qualunque cosa esca |
| Il ragazzo con la cartellina | **Filo**, lo Stagista | scrive brief, sintesi, bozze; coordina | «scrivimi», «prepara la bozza» |
| La donna con gli occhiali-obiettivo | **Vesper**, la Regista | trasforma una ricerca approvata in un carosello | dopo l'APPROVED |
| Il ragazzo col quaderno del grafico | **Pascal**, l'Analista | rifà i calcoli in modo riproducibile | quando ci sono numeri |
| Il più giovane col fiammifero | **Zephyr**, le Deviazioni | idee nuove, angoli inattesi | quando serve un tema o una rubrica si ripete |

## 2. Dove si avviano

Gli agenti vivono nel repository (`.claude/agents/` e `.claude/skills/ciclo-ricerca/`). Funzionano in **Claude Code** in qualsiasi forma: app web su claude.ai/code, app desktop o mobile, terminale. Basta aprire una sessione su `nexus-0-01`, sul branch che li contiene (dopo il merge, su `main`).

**Tre modi di usarli:**

1. **Il ciclo completo:** scrivi `/ciclo-ricerca`. La redazione sceglie da sola un tema nuovo (coda + segnali di Lucien + idee di Zephyr, scartando ciò che Ambrose trova già fatto). Oppure `/ciclo-ricerca l'AI negli ospedali italiani` per imporre il tema.
2. **Un agente solo:** scrivilo in italiano, col nome. Esempi:
   - «Chiedi a Lucien cosa è uscito questa settimana su AI e lavoro in Italia.»
   - «Fai verificare a Cassius `paper/notizie/001-il-conto.md`.»
   - «Zephyr, dammi sette idee per la rubrica Decisioni.»
   - «Ambrose, abbiamo mai parlato di AI a scuola?»
3. **In automatico:** un'attività pianificata di Claude Code può lanciare `/ciclo-ricerca` da sola, a orari fissi (vedi §4). Ogni ciclo si chiude con un commit sul branch: lo trovi pronto quando apri il repository.

## 3. Come collaborano (un ciclo)

```
 Ambrose ── controllo di novità ──┐
 Zephyr  ── 7 deviazioni ─────────┼──► scelta del tema (mai un doppione)
 Lucien  ── segnali della settimana┘
        │
 Filo (brief) ──► Lucien (fonti) ──► Pascal (numeri) + Filo (sintesi)
        │
 Cassius: verifica + conformità (GDPR, AI Act, privacy, temi sensibili)
        ├─ EDITABILE → Filo corregge → Cassius (max 2 giri)
        └─ APPROVED  → Vesper (brief visivo)
        │
 Ambrose: registri, domande aperte, idee in attesa, nuovi temi in coda
        │
 TU: leggi 09-chiusura.md (tre righe) e decidi se diventa post o paper
```

Ogni ciclo lascia una cartella in `ricerche/cicli/`. La coda si rialimenta a ogni chiusura: è per questo che le ricerche restano nuove. Il bilanciamento per lenti e domini spinge verso ciò che la testata non ha ancora guardato.

## 4. La tua settimana con la redazione (allineata al Manuale §11)

| Quando | Cosa succede | Il tuo tempo |
|---|---|---|
| **Mercoledì** | giro LAMPO: Lucien porta 3 segnali, Ambrose li mette in coda | 2 minuti di lettura |
| **Venerdì** | ciclo STANDARD per la settimana dopo (alimenta Notizie e Decisioni); il primo venerdì del mese anche il batch di Zephyr | 15 minuti: scegli, correggi, decidi |
| **Lunedì** | riunione di 15 minuti, kit Notizie | 15 minuti |
| **Sabato** | kit Log, zero ricerca | 5 minuti |
| **Mar / Gio / Dom** | uscite: Vesper e Filo preparano il kit dal materiale APPROVED; Cassius dà il verdetto finale | conferma esplicita prima di pubblicare |
| **Una settimana al mese** | ciclo PROFONDO per il paper | 20 minuti |
| **Sempre** | nulla viene pubblicato senza di te | — |

**Budget (§12):** un ciclo completo usa molti token (sette agenti, ricerche web, verifica). Formati, tetti e calendario sono in `ricerche/piano-strategico.md`: `/ciclo-ricerca lampo`, `/ciclo-ricerca` (standard), `/ciclo-ricerca profondo <tema>`, `/ciclo-ricerca zephyr`. Se il budget stringe, si riduce la novità, mai la verifica.

## 5. Le garanzie (dettaglio in `carta-etica-e-conformita.md`)

- **Privacy e GDPR:** solo aggregati; mai dati di privati; controllo automatico (`controllo_privacy.py`) prima di ogni verdetto; nessun dato personale nei prompt.
- **AI Act:** trasparenza dichiarata su ogni contenuto e immagine; nessuna tecnica manipolativa; un umano (tu) decide ogni pubblicazione.
- **Rispetto delle persone:** regole fisse sui temi sensibili (suicidio, salute, minori, vittime, minoranze), con avvisi di contenuto e riferimenti di aiuto verificati.
- **Diritto d'autore:** citazioni brevi e fedeli, licenze verificate prima dell'uso.
- **Limite onesto:** gli agenti applicano regole, non sostituiscono un consulente legale. Per una pubblicazione che tocca un caso dubbio, Cassius la marca EDITABILE e la porta a te.

## 6. Cosa fare tu, una volta sola

1. Assicurati che il Claude GitHub App abbia accesso a `nexus-0-01`, così i cicli possono salvare il loro lavoro.
2. Fai il merge del branch con gli agenti su `main` (o chiedi di aprire una pull request).
3. Decidi se vuoi i cicli automatici e a che ora.

## 7. Il quartier generale (l'app)

«Quartier generale Nexus» è la plancia di gioco della redazione: ritratti, livelli ed esperienza degli agenti, energia del mese (il budget dei token), le tre uscite della settimana con i loro passi, le missioni con il comando `/ciclo-ricerca` pronto da copiare, i trofei e una conversazione rapida con ciascun agente. Sorgente in `app/`. L'app non fa ricerca da sola: la ricerca vera avviene in Claude Code, l'app tiene il punteggio e il ritmo.
