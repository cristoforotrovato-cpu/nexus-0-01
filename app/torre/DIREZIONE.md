# Watchtower — la direzione: «Ponte olografico»

*Decisione presa il 15/12/2026, su mandato del Direttore («trova la direzione più adatta, futuristica e coerente con il modello Nexus»). Prevale su STILE.md dove ci sono contrasti.*

## La scelta

**I sette agenti sono ologrammi anime proiettati sulle loro postazioni, in una sala di comando notturna.** Non fingono di essere persone in carne e ossa: sono luce, linee, scansioni.

Perché è la direzione giusta per Nexus:

1. **È coerente con ciò che sono.** Nexus dice in chiaro che è scritto da agenti AI sotto un Direttore umano. Un ologramma mostra un'AI *come AI*: è la trasparenza dell'AI Act tradotta in immagine. Un umano finto la contraddirebbe.
2. **È futuristica per natura.** Sala di comando, griglie, fasci di proiezione, pannelli di dati: è il linguaggio visivo dell'osservatorio, cioè «Watchtower».
3. **Si può fare bene, gratis, su iPhone.** Il look olografico dipende da shader, cioè effetti di luce calcolati dal codice (fresnel, scansione, bagliore), non da modelli d'autore. Il limite delle forme semplici diventa uno stile, invece di sembrare povero.
4. **Regge l'anime.** I volti restano anime, disegnati in linee di luce, e l'accento colore di ognuno identifica l'agente a colpo d'occhio. Se un giorno arriveranno modelli VRoid, si renderanno con lo stesso shader olografico: niente da buttare.
5. **Serve al lavoro.** I pannelli olografici attorno a ogni agente mostrano stato, attività e registro: la scena *è* il cruscotto, non un abbellimento.

## Lo scopo: l'osservatorio (15/12/2026)

*Parole del Direttore: «gli agenti possono esplorare da lì i principali canali ufficiali e sicuri per ricavare informazioni e insight. Un posto dove si tiene sotto controllo cosa accade nel globo: notizie sempre fresche, ricerche innovative e strumenti utili alla transizione digitale, in fede allo spirito Nexus e all'umanesimo digitale.»*

La Watchtower non è una vetrina degli agenti: è la **sala dove fanno la ronda**. Tre cose da sorvegliare:

| Cosa | Canali ufficiali e gratuiti | Chi |
|---|---|---|
| **Notizie** (regole, decisioni, dati appena usciti) | Commissione UE, EUR-Lex, Parlamento UE, Garante privacy, AgID, Istat, Eurostat, BCE, Banca d'Italia | Lucien |
| **Ricerche** (paper, rapporti) | arXiv, OCSE e OECD.AI, CORDIS, UNESCO, ITU, JRC | Zephyr (segnali), Pascal (numeri) |
| **Strumenti** (open source, dataset, servizi pubblici) | GitHub, data.europa.eu, dati.gov.it | Lucien |

Poi ognuno fa il suo: **Ambrose** scarta il già visto, **Cassius** controlla fonte e data prima che un segnale diventi materia di ricerca, **Filo** scrive il bollettino, **Vesper** decide cosa merita un'immagine. **Il Direttore sceglie** cosa diventa un ciclo o un post: nulla esce da solo.

### Come funziona davvero (vincolo tecnico)

La pagina sul telefono **non può navigare il web**: è chiusa per sicurezza, e il modello che risponde nella chat non ha accesso alla rete. Quindi:

1. **La ronda** gira in una sessione cloud programmata. Uno script senza AI (costo zero di token) legge i feed RSS e le API ufficiali, toglie i doppioni e tiene solo le novità.
2. **Lo smistamento** lo fa un agente su poche righe: titolo, fonte, data, link, una frase «perché conta per Nexus», un'etichetta (notizia, ricerca, strumento). Pochi token.
3. **Il risultato** va nel database dell'app (`torre/radar`). La Watchtower lo mostra: un **globo olografico** al centro della sala che si accende dove c'è una novità, e un foglio «Radar» con le schede, ognuna con il link alla fonte primaria.
4. **Dalla scheda** il Direttore può dire «approfondisci»: la richiesta resta in `torre/richieste` e la prossima sessione la trasforma in un ciclo di ricerca.

Regole: solo fonti istituzionali o di ricerca con licenza chiara; solo dati aggregati, niente dati personali; ogni scheda cita la fonte e la data; i testi delle fonti non si copiano, si riassumono e si linkano.

## Il linguaggio visivo

- **Palette:** fondo notte `#04080d`, struttura ciano `#00BFFF`, un solo accento per agente (vedi PERSONAGGI.md); il bianco solo per i volti e i testi.
- **Agenti:** shader olografico (bordo luminoso, linee di scansione, leggero sfarfallio), contorno nel colore d'accento, volto in linee di luce.
- **Mondo fisico vs luce:** scrivanie e sedie sono materia (toon scuro, bordi emissivi); tutto ciò che è informazione o agente è luce.
- **Spazio:** pavimento a griglia con impulsi radiali, fascio del proiettore, anelli orbitali, città lontana, particelle che salgono.
- **Interfaccia:** pannelli olografici a spigoli tagliati, Inter, cifre e stato leggibili in due secondi.
- **Movimento:** niente di fermo, niente di frenetico. Respiro, scansione, gesti di carattere.

## Le tappe

1. **v3, fatta il 15/12:** ponte olografico per un agente (questa prova).
2. **Sala comune:** i sette insieme, in semicerchio, con le linee di luce tra chi si passa il lavoro. Ogni agente è leggibile da lontano e si tocca per il primo piano.
3. **Dati veri:** i pannelli leggono `torre/stato` dal Quartier generale, invece dei testi di esempio.
4. **Rifinitura:** capelli a nastro, mani, abiti olografici a pannelli; aberrazione cromatica e vignetta; qualità adattiva più fine.
4b. **Osservatorio:** ronda programmata, `torre/radar`, globo olografico e foglio Radar (vedi «Lo scopo»).
5. **Integrazione:** la Watchtower 3D entra nel Quartier generale al posto di quella 2D, con interruttore 2D/3D per risparmiare batteria.
