# Portfolio — cosa so fare, con le prove

_Il Direttore, 14/12/2026. Strategia: Nexus produce **prove apribili**, a prescindere da quante persone le vedono su Instagram. La regola: se non esiste un artefatto che qualcuno può aprire, non è una competenza, è un'affermazione. Ambrose aggiunge una riga a ogni lavoro chiuso._

## Le competenze e le loro prove

| Competenza | Prova apribile | Ruoli in cui conta |
|---|---|---|
| Ricerca con verifica alla fonte primaria | [`paper/notizie/001-il-conto.md`](../paper/notizie/001-il-conto.md) (v2.1, tabella delle verifiche, errata pubblica) | research analyst, centri studi, fondazioni |
| Economia comportamentale applicata | [`paper/decisioni/001-ancoraggio.md`](../paper/decisioni/001-ancoraggio.md); tesi magistrale (UniBo) come capostipite | behavioral insights, UX research |
| Replica e verifica di dataset scientifici | [`paper/verifiche/001-mathur-dark-patterns.md`](../paper/verifiche/001-mathur-dark-patterns.md) | data analyst, ricerca |
| Analisi riproducibile in Python | [`verifica-rcd/`](../verifica-rcd/) (DOI Zenodo), [`paper/notizie/dati/`](../paper/notizie/dati/) | data analyst, research engineer |
| Disegno di ricerca e pre-registrazione | [`paper/banco-italia-ai/preregistrazioni/`](../paper/banco-italia-ai/preregistrazioni/), [`paper/misurato/`](../paper/misurato/) | ricerca applicata, valutazione |
| Progettazione di sistemi multi-agente governati | [`.claude/agents/`](../.claude/agents/), [`.claude/skills/ciclo-ricerca/`](../.claude/skills/ciclo-ricerca/), [`ricerche/piano-strategico.md`](../ricerche/piano-strategico.md) | AI operations, AI product, automazione |
| Governance AI e protezione dei dati | [`redazione/carta-etica-e-conformita.md`](../redazione/carta-etica-e-conformita.md), [`redazione/controllo_privacy.py`](../redazione/controllo_privacy.py) | AI governance/compliance (junior), DPO support |
| Sviluppo di interfacce e app | [`app/`](../app/) (Quartier generale), [`redazione/genera_volti.py`](../redazione/genera_volti.py), [`pipeline/`](../pipeline/) | front-end, prototipazione, creative tech |
| Direzione editoriale e sistema visivo | [`manuale-redazione-nexus.md`](../manuale-redazione-nexus.md) | content strategy, comunicazione |

## Idee di programmazione (in ordine: più prova, meno token)

| # | Progetto | Cosa dimostra | Costo |
|---|---|---|---|
| 1 | **`controllo_privacy` come strumento a sé**: pacchetto Python con test e README, riusabile da altre redazioni | qualità del codice, privacy by design | basso |
| 2 | **Calcolatore FAR nel browser**: inserisci i passaggi di iscrizione e disdetta, ottieni il rapporto con la formula di MISURATO | strumento pubblico, metodo tuo | basso |
| 3 | **Script dei dati ufficiali**: scarica le serie Istat/Eurostat di un ciclo P1, salva hash e licenza, rifà i grafici | pipeline dati riproducibile | medio |
| 4 | **Modello di redazione multi-agente**: questo impianto (agenti, ciclo, carta, controllo privacy) ripulito come template riusabile | AI engineering con governance | medio |
| 5 | **Pannello del registro dei token** nel Quartier generale: costo per contenuto approvato nel tempo | misura dell'efficienza, dashboard | basso, quando ci sono dati |

Regola di budget: un progetto alla volta, nato da un ciclo che già serve a una pubblicazione. Nessun progetto «solo per mostrarlo».
