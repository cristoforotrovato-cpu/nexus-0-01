# Torre — lo stato della redazione

Questa cartella è la **fonte unica** dello stato della redazione. Watchtower 3D e il Quartier generale non sono la fonte: ne mostrano una copia, che si può rigenerare in ogni momento da qui.

| File | Cos'è | Chi lo scrive |
|---|---|---|
| `eventi.jsonl` | Registro degli eventi. Una riga per evento. **Si aggiunge in fondo e non si cancella né si modifica nulla.** | La sessione principale, alla fine di ogni passo del ciclo |
| `rigenera.py` | Controlla il registro e ne ricava i file sotto. Solo libreria standard di Python. | — |
| `stato.json` | Fotografia attuale: stato di ogni agente, ultimo verdetto, ultimi 12 eventi. Stessa forma del documento `torre/stato` degli artifact. | Solo `rigenera.py` |
| `progresso.json` | Linea del tempo: per ogni giorno, quanti eventi, quali verdetti, quali agenti hanno lavorato. | Solo `rigenera.py` |

`stato.json` e `progresso.json` non si modificano a mano: se sono sbagliati, è sbagliato il registro, e si corregge con un evento `correzione`.

## Il flusso

1. Un passo del ciclo finisce → la sessione aggiunge una o più righe a `eventi.jsonl`.
2. `python3 torre/rigenera.py --base HEAD` → controlla il registro e riscrive `stato.json` e `progresso.json`. Se un controllo fallisce, si ferma e non scrive niente.
3. Commit di tutti e tre i file insieme.
4. Con `db_write` la sessione copia il contenuto di `stato.json` nel documento `torre/stato` dei due artifact (Watchtower 3D — sala comune, Quartier generale Nexus), passando la versione letta con `db_get` come `ifVersion`. È una copia: se diverge, vince il repo.

## Formato di un evento

Ogni riga è un oggetto JSON con questi campi:

| Campo | Obbligatorio | Valori |
|---|---|---|
| `id` | sì | `E` + sei cifre, in ordine crescente senza buchi: `E000001`, `E000002`, … |
| `t` | sì | data e ora ISO 8601 con fuso, per esempio `2026-12-18T09:15:00+01:00`. Mai prima dell'evento precedente. |
| `chi` | sì | un agente (`filo`, `cassius`, `ambrose`, `lucien`, `vesper`, `pascal`, `zephyr`), `direttore` o `sistema` |
| `tipo` | sì | vedi sotto |
| `origine` | sì | `sessione` (scritto durante un ciclo), `watchtower` (arrivato dall'app), `migrazione` (ricostruito da dati precedenti al registro) |
| `testo` | sì | una riga leggibile, al massimo 200 caratteri |
| `dati` | dipende dal tipo | oggetto, vedi sotto |
| `rif` | dipende dal tipo | percorso di un file **che esiste** nel repo, per esempio `ricerche/cicli/2026-12-15-16-o-32/07-verdetto.md` |

### Tipi

| `tipo` | `chi` ammessi | `dati` obbligatori | `rif` |
|---|---|---|---|
| `stato_agente` | un agente | `stato` (`lavora`, `attende`, `pausa`, `dorme`) e `attivita` (al massimo 120 caratteri) | facoltativo |
| `verdetto` | `cassius` | `cosa` (che cosa è stato giudicato) e `esito` (`APPROVED`, `EDITABILE`, `EDITABILE — al Direttore`) | facoltativo |
| `nota` | un agente o `sistema` (**non il Direttore**) | nessuno | facoltativo |
| `decisione` | `direttore` | nessuno; il testo dice cosa è stato deciso | **obbligatorio** |
| `strumento` | chiunque | `uso`: che cosa ci può fare chi legge, al massimo 160 caratteri | **obbligatorio** |
| `fonte` | `lucien` o `direttore` | `ente` e `url` (`https://`) di una fonte entrata nell'elenco approvato | facoltativo |
| `correzione` | chiunque | `corregge` (l'`id` dell'evento sbagliato) e `motivo` | facoltativo |

Un tipo o un valore nuovo si aggiunge prima qui, poi in `rigenera.py`, nello stesso commit.

## Che cosa diventa pubblico

Il repo è pubblico. La regola non è un elenco di parole vietate, ma la struttura: **entra solo ciò che ha una forma pubblica.**

- **Il lavoro della redazione** su aggregati, non su persone (carta etica §1): stati degli agenti, verdetti, note di lavoro.
- **Ciò che è utile a chi legge:** uno `strumento` (con il suo `uso`) o una `fonte` approvata.
- **Le decisioni editoriali del Direttore**, sempre agganciate a un file del repo. Il Direttore non ha un tipo a testo libero: ciò che riguarda la sua vita non ha un posto dove andare.
- **Da Watchtower** entrano solo `decisione`, `strumento` e `fonte`, e solo con `dati.pubblico: true`, cioè con un gesto esplicito di pubblicazione. Tutto il resto che l'app scrive (salute, uscite, banco, appunti) resta nel database dell'app e non ha un tipo per entrare qui.

## I controlli (cosa fa fallire `rigenera.py`)

- una riga che non è JSON valido, o un campo mancante, in più o con un valore non ammesso;
- un `id` fuori sequenza o ripetuto, un `t` che torna indietro nel tempo;
- una `correzione` che punta a un evento che non esiste o che viene dopo di lei;
- con `--base <ref>`: il registro non inizia esattamente con il registro di quel commit (qualcuno ha modificato o cancellato righe già scritte invece di aggiungerne);
- un `tipo` scritto da chi non può scriverlo (per esempio una `nota` del Direttore), o un `rif` mancante dove è obbligatorio, o che punta a un file che non esiste;
- un evento dall'app senza `dati.pubblico: true`, o di un tipo che dall'app non può arrivare;
- un possibile dato personale nel testo (email, telefono, codice fiscale, IBAN, handle social): sono gli stessi controlli di `redazione/controllo_privacy.py`, importati da lì.

## Cosa questo registro NON fa (ancora)

- **Non riceve ancora ciò che il Direttore scrive in Watchtower.** Le regole per riceverlo ci sono; manca nell'app il gesto «pubblica» che crea l'evento con `dati.pubblico: true`, e manca il passaggio che lo porta nel registro.
- **Non legge le intenzioni.** Un agente può ancora scrivere in una `nota` di lavoro una frase personale su qualcuno senza email o numeri: la struttura riduce il rischio, non lo azzera. Lo copre il verdetto di Cassius sui file del ciclo, non questo script.
- **Non è in tempo reale.** Lo stato avanza a ogni commit, non durante un passo.
- **Non garantisce che gli eventi siano veri**: controlla la forma, non il contenuto. Il contenuto lo garantisce il fatto che ogni evento rimanda (`rif`) a un file del ciclo, che Cassius ha già verificato.
