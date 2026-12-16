# Fili della settimana

Ogni venerdì (19:17, ora di Roma) un'attività programmata:
1. legge le fonti ufficiali degli ultimi 7 giorni (`strumenti/ronda/ronda.py --giorni 7`);
2. calcola gli incroci con lo stesso motore della vista «Fili» dell'app (`strumenti/fili/fili.py`, concetti in `strumenti/fili/concetti.json`);
3. fa lavorare **Zephyr**: tre proposte applicabili (almeno un paper e un'app o strumento), senza ripetere il Registro dell'Estro;
4. scrive `settimana.json` qui e `redazione/fili/AAAA-MM-GG.md`; con il connettore degli artifact copia tutto in `torre/fili-settimana` dell'app.

Nell'app le proposte stanno in cima a Plancia → Fili. «Fai partire» crea un ordine: nulla parte da solo.

## Formato di `settimana.json`

```json
{"generato":"ISO","letti":640,"titolo":"…",
 "fili":[{"nome":"IA × Regole","segnali":9,"n_fonti":5,"giorni":4,"campi":["…"],"paper_vicino":null,"esempi":[{"fonte":"…","titolo":"…","link":"https://…"}]}],
 "proposte":[{"tipo":"paper|post|carosello|app|strumento|ricerca","titolo":"≤70","filo":"IA × Regole","perche":"≤200","passo":"≤140","agente":"filo","limite":"≤120",
   "opportunita":"≤200","confronti":[{"nome":"…","link":"https://…","cosa_prendere":"… (licenza)","cosa_no":"…"}],
   "brevetto":{"potenziale":"alto|medio|basso|no","perche":"≤160","anteriorita":["https://…"]},"etica":"≤160","segnale":{"fonte":"EPO|EIC","titolo":"…","link":"https://…"}}]}
```

`segnale` (facoltativo): la proposta nasce da una notizia dell'Ufficio europeo dei brevetti (EPO) o del Consiglio europeo per l'innovazione (EIC) letta nella settimana. Se la ronda ne trova, almeno una proposta deve partire da lì.

Le analisi (opportunità, confronti, brevetto, etica) sono valutazioni preliminari, non consulenza legale; restano nel repo privato e nell'app. Niente divulgazione pubblica di un'idea potenzialmente brevettabile prima di un parere.
