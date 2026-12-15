# Watchtower 3D — i sette personaggi

*Decisione del Direttore del 15/12/2026: gli avatar si ispirano allo **stile anime AAA** del riferimento in STILE.md §5. Interpretazione adottata: **corpo e abiti anime, volto coperto da un visore-schermo**. Il visore conserva l'identità dei ritratti: lo schermo con il simbolo resta la «faccia». Se il Direttore preferisce volti anime scoperti, cambiano solo le teste.*

Regole comuni:
- proporzioni anime: 7–7,5 teste, gambe lunghe, spalle nette, mani espressive;
- tre materiali: tessuto opaco scuro, inserti bianco-argento lucidi, accento emissivo;
- un solo colore d'accento per agente, sempre lo stesso;
- un motivo di ruolo che esce dal visore nello spazio;
- niente elementi presi da personaggi di giochi esistenti;
- abiti sobri e professionali: è una redazione.

| Agente | Silhouette e abiti | Accento | Visore | Motivo di ruolo | Accessorio |
|---|---|---|---|---|---|
| **Filo** (stagista) | giovane e snello; giacca corta da tecnico con maniche arrotolate, pantaloni cargo | ciano `#00BFFF` | visore piatto e largo, con il cursore | righe di testo che scorrono nell'aria | tablet sottobraccio, badge «STAGE» |
| **Lucien** (inviato) | il più alto; trench lungo da reporter che si muove con il passo, stivali | verde radar `#39D98A` | visore stretto a fessura, con il punto radar | onde radar concentriche attorno a lui | borsa a tracolla piena di fascicoli, antenna sulla spalla |
| **Cassius** (revisore) | composto, postura eretta; completo a tre pezzi, gilet, polsini argento | bianco `#E8F6FF` | visore ovale incorniciato d'argento, con la spunta | sigilli di verifica che compaiono e si chiudono | penna stilografica, timbro APPROVED alla cintura |
| **Ambrose** (archivista) | figura lunga e quieta; soprabito a mantella, guanti | lavanda `#C9A6FF` | visore a schermo verticale, con il § | pagine luminose che si ordinano in pile | registro rilegato, catenella con le chiavi d'archivio |
| **Pascal** (analista) | asciutto e preciso; dolcevita, giacca strutturata, occhiali-HUD sopra il visore | azzurro dati `#7FD4FF` | visore rettangolare con griglia, e la riga che sale | grafici olografici che ruotano in orbita | regolo argento, polsino con contatore |
| **Vesper** (regista) | elegante e scura; cappotto lungo asimmetrico, cappello a tesa larga | rosa `#FF6FAE` | visore nero con una sola linea di luce | cornici di inquadratura che si aprono attorno al soggetto | mirino da regista al collo, guanti neri |
| **Zephyr** (deviazioni) | il più dinamico; giacca oversize con nastri che svolazzano, scarpe da corsa | giallo `#FFD23F` | visore tondo, con le scintille | scintille che collegano punti lontani | sfera di luce da lanciare, spille spaiate sulla giacca |

## Due strade per costruirli

1. **Procedurale anime (subito, senza lavoro per il Direttore).** La sessione settimanale porta l'avatar di codice verso queste silhouette: proporzioni, giacche e mantelle a pannelli, nastri e code con molle semplici, inserti argento, visore. Ha un tetto di dettaglio, ma è coerente.
2. **Modelli VRoid (il salto vero).**
   - Il Direttore crea i sette in **VRoid Studio**, gratuito per Windows e Mac, seguendo questa tabella, ed esporta il file `.vrm`.
   - Il visore si fa con un accessorio o con una texture sul volto. Lo schermo animato lo sostituisce il codice, sul materiale del visore.
   - I file si caricano nella pagina con la capacità `assets` e three-vrm li anima: molle per capelli e abiti, respiro, sguardo, gesti.
   - Finché un modello manca, quell'agente resta procedurale.

Non ho verificato se **VRoid Mobile** su iPhone esporti `.vrm`: va controllato prima di contarci.
