# app/ — Quartier generale Nexus

La plancia di gioco della redazione, pubblicata come artifact di claude.ai (privato del Direttore).

- `index.html` — l'app: squadra con livelli ed esperienza, energia del mese (budget dei token del piano strategico), settimana delle tre uscite con i passi dei kit, missioni con il comando `/ciclo-ricerca` da copiare, trofei, conversazione rapida con ogni agente.
- `ritratto.webp`, `volti/*.webp` — il ritratto ufficiale e i volti ritagliati da `redazione/ritratto-redazione.webp` (immagine generata con IA, dichiarata).

Lo stato del gioco (esperienza, missioni, settimane) è privato del Direttore e non contiene dati personali di terzi. Le conversazioni con gli agenti nell'app non hanno accesso al web e non producono fonti: la ricerca si fa con una missione in Claude Code.

## Cabina di regia (15/12/2026)

È la sezione in alto ed è pensata per iPhone. Costa zero: non usa chiavi API e non condivide dati.

- **Prossima uscita**, con la checklist di pubblicazione: visto di Cassius, slide, caption, etichetta AI, Instagram, Threads. Quando tutti i passaggi sono spuntati la squadra guadagna XP.
- **Canali**, in tre gruppi:
  - Pubblica: Instagram, Threads, LinkedIn, YouTube.
  - Crea: Muse, Claude, Gemini.
  - Archivio: GitHub, la PR, Claude Code, Notion.

  I link si modificano dall'app. Muse resta vuoto finché il Direttore non inserisce il link che usa.
- **Prompt pronti** nello stile Nexus, ciascuno con un tasto «copia e apri»:
  - copertina per Muse;
  - Cassius sulla caption, in Claude;
  - seconda opinione su una cifra, in Gemini;
  - post LinkedIn ricavato dal paper.
- **Banco della caption**, che controlla:
  - i caratteri, con il limite di Instagram o di Threads;
  - le parole e la Lettura (parole ÷ 8,33);
  - gli hashtag;
  - le righe obbligatorie;
  - che non ci siano email di privati.

  Il testo resta sul telefono e non viene salvato.

L'app non può leggere né scrivere nelle chat di Muse, Claude o Gemini. Li apre nel punto giusto e il prompt si incolla.

**Installarla su iPhone:** apri il link in Safari, già connesso a claude.ai, poi Condividi → «Aggiungi alla schermata Home».

## Watchtower (15/12/2026)

È la scena in testa all'app: il ritratto della redazione con le sette postazioni.
- Ogni agente ha un punto luminoso e un'etichetta. **Ciano pulsante** vuol dire al lavoro, **ambra ✋** in attesa del Direttore, **grigio ᶻᶻ** in pausa.
- La barra in alto mostra l'ora di Roma, la fase del giorno (alba, giorno, sera, notte, con una tinta che cambia la scena), quanti agenti sono attivi e la prossima uscita.
- Il nastro in basso fa scorrere gli ultimi eventi.
- Toccando un agente si apre la sua conversazione.

**Da dove arriva lo stato.** Le missioni aperte nell'app accendono subito la squadra. Lo stato dei cicli lo pubblica la sessione principale a fine ciclo nel documento `torre/stato` del database dell'artifact: non serve un server e non si consumano token degli agenti. Il formato è questo:

```json
{"aggiornato":"15/12/2026 17:30",
 "verdetto":{"esito":"APPROVED","cosa":"Kit Notizie #001"},
 "agenti":{"cassius":{"stato":"lavora|attende|pausa","attivita":"…"}},
 "eventi":[{"t":"15/12 15:58","chi":"lucien","testo":"…"}]}
```

L'idea di registrare gli eventi in un file e lasciare che una vista li legga viene dal lampo del 15/12 (`ricerche/cicli/2026-12-15-lampo-watchtower/`). Da quei progetti abbiamo preso solo l'idea, nessuna grafica.
