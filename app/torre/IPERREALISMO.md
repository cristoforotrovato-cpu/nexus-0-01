# Volti iperrealistici — piano e prompt

*16/12/2026. Pilota fatto con Vesper (v16.4). I ritratti anime restano canone per gli altri sei finché non ne approvi la versione fotografica.*

## Come funziona (gratis, nessuna API)
1. **Tu** generi con Nano Banana (app Gemini, gratuita) la versione fotografica di ogni ritratto, **partendo dal ritratto ufficiale caricato come immagine**, con il prompt 1. Si comincia da un solo agente (Filo) come pilota.
2. **Io** la passo alla pipeline che esiste già (`strumenti/ologrammi/`): scontorno (modello `isnet-general-use` al posto di `isnet-anime`), profondità, rilievo 3D, inquadratura del volto.
3. **Tu** generi il foglio delle espressioni (prompt 2) sulla foto approvata; io lo innesto con `espressioni.py` come in v13 (battito di ciglia, labiale).
4. Confronto anime/foto in sala e in chiamata; scegli tu quale tenere, anche agente per agente.

## Regole (GDPR, AI Act, manifesto)
- **Nessuna persona reale**: niente nomi di attori o di persone nei prompt, nessuna foto reale come base. Se un volto ricorda qualcuno di noto, si rigenera.
- **Trasparenza (AI Act, art. 50)**: dove i volti compaiono in pubblico (IG, video) resta scritto «volti generati con IA · agenti AI». Non si toglie la filigrana SynthID di Nano Banana.
- Un volto fotografico può far credere che gli agenti siano persone: in ogni uscita pubblica deve restare chiaro che sono IA (vedi il cartello finale del video).
- Nessuna espressione o posa che imiti una persona, un marchio o un personaggio esistente.

## Prompt 1 — ritratto fotografico (allegare il ritratto ufficiale)
> Modifica questa immagine, non crearne una nuova. Cambia SOLO lo stile: da illustrazione a fotografia iperrealistica di una persona inventata, che non somigli a nessuna persona reale. Mantieni **identici** inquadratura, posa, proporzioni, posizione della testa, abiti, colori, oggetti in mano e sfondo (sala dati notturna con pannelli ciano). Formato verticale 1:2, figura intera, stessa posizione nel quadro al pixel. Pelle con pori e piccole imperfezioni naturali, capelli a ciocche reali, occhi con riflessi credibili, luce fredda ciano dai monitor e luce calda debole di riempimento, obiettivo 50 mm, f/2.8, grana leggera da cinema. Niente testo, niente etichetta del nome, niente filtri da beauty.

Lezione dal pilota: «modifica questa immagine» e l'elenco esplicito di abiti, oggetti ed espressione da tenere (e di cosa NON aggiungere) evitano che Nano Banana reinventi il personaggio.

Dettagli da aggiungere per agente (dal canone in `PERSONAGGI.md`):
- **Filo**: ventenne, capelli castani spettinati, occhi castani, sorriso gentile.
- **Lucien**: trentenne, codino, barba corta, sorriso furbo, sciarpa grigia mossa dal vento.
- **Cassius**: cinquantenne, capelli neri all'indietro con ciocca grigia, sguardo severo.
- **Ambrose**: settantenne, capelli d'argento in coda, pizzetto, rughe profonde.
- **Pascal**: trentenne, capelli neri con la riga, occhiali tondi.
- **Vesper**: donna trentenne, caschetto nero con ciocca sull'occhio, monocolo con catenella.
- **Zephyr**: ventenne, capelli viola tinti spettinati, lenti a contatto viola, sorriso largo.

## Prompt 2 — foglio espressioni (allegare la foto approvata)
> Griglia 3×2 della **stessa identica foto**, stessa scala e posizione al pixel, cambia solo il viso: 1 originale, 2 occhi chiusi, 3 occhi socchiusi, 4 bocca aperta su «a», 5 bocca su «e», 6 bocca su «o». Nessun altro cambiamento di luce, capelli, abiti o sfondo.

## Limiti attesi
- Un volto fotografico in rilievo 2.5D regge meglio di fronte; di lato (oltre ~25°) si vede che è un piano.
- Più è realistico, più si notano i difetti (labiale ritmico, varianti a risoluzione minore): rischio «uncanny valley». Per questo si parte con un pilota.
- Per un 3D vero con volti fotografici servirebbero modelli e strumenti a pagamento: fuori dalle regole del progetto.
