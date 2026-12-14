# Verifica computazionale del risultato rCD — Nexus 6.00

## Che cos'è questo pacchetto (e che cosa NON è)

Questo pacchetto è una **verifica computazionale** di un risultato statistico
pubblicato nella Collana Nexus (Vol. 6.00, *La Prova dei Fatti*, §4.1):
chiunque può rieseguire un comando e controllare che i numeri stampati nel
volume siano quelli che i dati pubblicati producono.

**Non è una dimostrazione matematica.** Non c'è nessun teorema, nessuna
prova, nessuna incognita risolta: c'è un test statistico su 14 casi,
ricalcolato in modo trasparente.

E il risultato, anche ricalcolato correttamente, va tenuto nella sua
formulazione stretta — quella che la Collana stessa dichiara (§4.4):

- è una **discriminazione retrospettiva**: separa flussi già perseguiti da
  flussi non perseguiti, in un campione di **n = 14**;
- il campione è **selezionato sull'esito**: i casi perseguiti sono nel
  dataset perché sono stati perseguiti; la categoria decisiva — flussi con
  rCD elevato mai attenzionati da un'autorità — non è osservata;
- la soglia 2,25 è **derivata dagli stessi dati** che separa (ottimizzazione
  a posteriori, dichiarata nel volume): su un campione così piccolo la
  separazione perfetta è attesa e non va sopravvalutata;
- **non ha valore predittivo dimostrato**: affermare che «il FAR predice le
  sanzioni» sarebbe un errore, e la Collana lo dice esplicitamente;
- la sua tenuta **fuori campione** è il problema aperto n. 1 della testata
  Nexus 0.01: si risolve solo pre-registrando la soglia e testandola sui
  prossimi casi regolatori, non con altri ricalcoli su questi 14.

L'unica affermazione sostenuta è quindi questa, né più né meno:
**fra i flussi perseguiti e quelli non perseguiti del campione, il rapporto
di profondità di interazione in uscita rispetto all'ingresso (rCD) separa i
due gruppi in modo netto, e il valore-obiettivo prescritto da un regolatore
nell'ordine FTC v. Amazon (settembre 2025) è rCD = 1** («cancellare con lo
stesso metodo dell'iscrizione»).

## Riprodurre la verifica

```bash
pip install -r requirements.txt
python3 verifica_rcd.py
```

Un comando. Lo script legge `dati_flussi.csv`, ricalcola tutto, stampa il
confronto e salva `risultati_verifica.json`. Il test di permutazione Monte
Carlo usa il seed dichiarato **20261212**: l'output è identico a ogni
esecuzione.

## I dati

`dati_flussi.csv` riproduce la tabella di Nexus 6.00 §2 (14 flussi). Tutti i
valori — profondità di interazione in uscita (CD usc.) e in ingresso
(CD ingr.), rCD, esito regolatore, fonte — sono **dichiarati in forma
tabellare nel testo del volume**; nessuno è stato ricavato o interpolato da
questo pacchetto. Lo script verifica inoltre che il rCD tabellare coincida
con CD usc. / CD ingr. per ogni riga (coerenza interna: 14/14).

Classificazione: Adobe e SiriusXM sono procedimenti **pendenti**; la Collana
li conta nel gruppo dei perseguiti perché l'ipotesi H1 riguarda la decisione
di perseguire, non l'esito del giudizio. Nel CSV sono marcati
`perseguito_in_corso`, e la verifica include il test di sensibilità senza di
essi (dichiarato nel volume, §4.1: «il risultato non cambia» — confermato:
U = 35, p esatto = 0,0013, separazione perfetta).

Provenienza dei conteggi (dichiarata nel volume, §4.5): 9 casi da atti
pubblici di procedimenti, 5 da ispezione diretta dell'autore (luglio 2026),
senza doppia rilevazione indipendente. Questo pacchetto verifica
l'aritmetica, non la rilevazione sul campo.

## Dichiarato vs ricalcolato (Nexus 6.00 §4.1)

| Statistica | Dichiarato | Ricalcolato | Esito |
|---|---|---|---|
| rCD medio — perseguiti (n=9) | 4,22 | 4,22 | coincide |
| rCD medio — non perseguiti (n=5) | 1,60 | 1,60 | coincide |
| Mann-Whitney U | 45,0 | 45,0 | coincide |
| p (una coda) | 0,0014 | 0,0014 (asintotico con correzione di continuità) | coincide, vedi nota 1 |
| Welch t | 7,01 | 7,01 | coincide |
| Cohen d | 3,51 | **3,16** (convenzione standard) | **scostamento — vedi nota 2** |
| Soglia di separazione | rCD ≥ 2,25 | separazione perfetta a 2,25 (min perseguiti = 3,00; max non perseguiti = 2,00) | coincide |
| Leave-one-out, p max | 0,0030 | 0,0030 (stessa convenzione del p) | coincide, vedi nota 1 |

**Nota 1 — la convenzione del p non era dichiarata; ora è identificata.**
Il volume non dichiara quale variante del test di Mann-Whitney produca
p = 0,0014. La griglia completa delle varianti ricalcolate:

| Convenzione | p (una coda) | LOO p max |
|---|---|---|
| Asintotica, con correzione di continuità (default scipy) | **0,0014** | **0,0030** |
| Asintotica, senza correzione di continuità | 0,0012 | 0,0023 |
| Asintotica manuale, senza correzione per i pari merito | 0,0013 | 0,0027 |
| Esatta (permutazione completa) | 0,0005 | 0,0014 |

I valori dichiarati coincidono con la prima convenzione, per entrambi i
numeri: è ragionevole concludere che sia quella usata dall'autore. Tutte le
varianti sono comunque ≪ 0,05: la conclusione di H1 non dipende dalla
convenzione. Il cross-check Monte Carlo (200.000 permutazioni, seed
20261212) dà p = 0,0004.

**Nota 2 — Cohen d: l'unico scostamento reale.**
Il valore dichiarato (3,51) **non** è il Cohen d nella convenzione standard
(deviazione standard pooled pesata per numerosità), che dai dati pubblicati
vale **3,16**. Il dichiarato si riproduce (3,50) con la variante a pooled
non pesato — media semplice delle due varianze — con uno scarto residuo di
0,01 attribuibile ad arrotondamenti intermedi. Entrambi i valori sono
ampiamente sopra la soglia di rigetto dichiarata per H1 (d < 0,80), quindi
**il verdetto su H1 non cambia**; ma chi cita il risultato deve citare
d = 3,16, oppure dichiarare la variante usata. Questo pacchetto registra lo
scostamento invece di nasconderlo: è il suo lavoro.

## Struttura del pacchetto

- `dati_flussi.csv` — la tabella dei 14 flussi (Nexus 6.00 §2).
- `verifica_rcd.py` — il ricalcolo completo, commentato in italiano.
- `risultati_verifica.json` — l'output integrale dell'esecuzione.
- `requirements.txt` — dipendenze con versione fissata (scipy 1.11.4), la versione della release con DOI.
- `requirements-recenti.txt` — per Python ≥ 3.12, dove scipy 1.11.4 non si installa: con scipy 1.18.1 i risultati coincidono, salvo l'ultima cifra di `welch_p_due_code` (verifica generale, 14/12/2026). Nota: lo script riscrive `risultati_verifica.json`; per un confronto, eseguilo su una copia della cartella.

## Stato

Verifica eseguita da Check, Revisore della testata Nexus 0.01, il
12/12/2026, sui dati dell'Edizione Integrale v1.0 della Collana Nexus
(luglio 2026). La Collana è l'opera di ricerca dell'autore; questo pacchetto
ne verifica un risultato, non ne certifica il metodo di rilevazione né le
altre affermazioni (quadro delle prove completo: 1 sostenuta, 7 rigettate,
3 ridimensionate, 1 aperta — il pacchetto riguarda solo la sostenuta, e solo
nella formulazione stretta sopra).
