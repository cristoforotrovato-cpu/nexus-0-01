# Coda «Da decidere» e temi da seguire

Nell'app (pulsante con la spunta in alto) c'è la coda di ciò che aspetta il Direttore:
cicli proposti, post pronti, decisioni, fonti nuove. Ogni voce ha due pulsanti (Sì/No o le parole
della voce); la scelta si può annullare dalla lista «Decise».

**Nulla parte da solo.** Il Sì registra la scelta nel database privato dell'app
(`decisioni/<id>`, campo `stato`: attesa → si | no → fatta). La sessione successiva
(ronda, briefing o una chat) legge le voci decise, esegue i Sì e segna `fatta`.

## Temi da seguire
Nel Radar, sopra i campi: «＋ Tema» con un nome e fino a 6 parole chiave. Le schede che li
nominano salgono in cima, con la stella, e il filtro «★ I miei temi» le raccoglie.
Salvati in `torre/temi` (database privato).

La ronda li usa con `ronda.py --temi FILE` (ogni elemento che li nomina riceve `"temi"`).
**Privacy:** i temi dicono cosa segue il Direttore, perciò non stanno nel repo pubblico: arrivano
alla ronda solo da una sessione che legge il database (connettore degli artifact), via un file temporaneo.

## Formato di una voce
`{tipo: ciclo|post|decisione|fonte, agente, titolo, testo, link?, si?, no?, quando, stato, deciso}`
