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
| `rif` | no | percorso del file del repo a cui l'evento si riferisce, per esempio `ricerche/cicli/2026-12-15-16-o-32/07-verdetto.md` |

### Tipi

| `tipo` | `chi` ammessi | `dati` obbligatori |
|---|---|---|
| `stato_agente` | un agente | `stato` (`lavora`, `attende`, `pausa`, `dorme`) e `attivita` (al massimo 120 caratteri) |
| `verdetto` | `cassius` | `cosa` (che cosa è stato giudicato) e `esito` (`APPROVED`, `EDITABILE`, `EDITABILE — al Direttore`) |
| `nota` | chiunque | nessuno |
| `decisione` | `direttore` | nessuno; il testo dice cosa è stato deciso |
| `correzione` | chiunque | `corregge` (l'`id` dell'evento sbagliato) e `motivo` |

Un tipo o un valore nuovo si aggiunge prima qui, poi in `rigenera.py`, nello stesso commit.

## I controlli (cosa fa fallire `rigenera.py`)

- una riga che non è JSON valido, o un campo mancante, in più o con un valore non ammesso;
- un `id` fuori sequenza o ripetuto, un `t` che torna indietro nel tempo;
- una `correzione` che punta a un evento che non esiste o che viene dopo di lei;
- con `--base <ref>`: il registro non inizia esattamente con il registro di quel commit (qualcuno ha modificato o cancellato righe già scritte invece di aggiungerne);
- un evento che parla di salute: qualunque campo o testo con le parole `salute`, `sonno`, `peso`, `allenamento`, `battito`. Questo repository è pubblico; i dati personali e di salute del Direttore non entrano qui per nessuna ragione.

## Cosa questo registro NON fa (ancora)

- **Non riceve ciò che il Direttore scrive in Watchtower.** L'app oggi scrive decisioni, ordini, uscite, banco e registro nel proprio database. Portare quegli scritti qui è il passo successivo, e va deciso prima cosa può diventare pubblico.
- **Non è in tempo reale.** Lo stato avanza a ogni commit, non durante un passo.
- **Non garantisce che gli eventi siano veri**: controlla la forma, non il contenuto. Il contenuto lo garantisce il fatto che ogni evento rimanda (`rif`) a un file del ciclo, che Cassius ha già verificato.
