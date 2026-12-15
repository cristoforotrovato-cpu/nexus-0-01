# Watchtower 3D — i sette personaggi

*Decisioni del Direttore del 15/12/2026: gli avatar si ispirano allo **stile anime AAA** del riferimento in STILE.md §5, e hanno **volti anime scoperti**, coerenti con personalità e carattere. Lo schermo con il simbolo non è più la faccia: diventa un piccolo ologramma accanto alla tempia. La colonna «Visore» della tabella sotto vale ora come «accessorio con il simbolo».*

## Canone: i ritratti ufficiali (15/12/2026)

*Il Direttore ha consegnato i sette ritratti ufficiali, in `prova/ritratti/`. **Da oggi sono loro il riferimento**: dove questo documento li contraddice, vincono i ritratti. In tutti c'è la stessa sala dati notturna, con i pannelli ciano e il distintivo luminoso sul petto.*

| Agente | Nel ritratto | Nell'ologramma 3D (v8) |
|---|---|---|
| Filo | giovane, capelli castani spettinati, occhi castani, camicia kaki a maniche arrotolate, gilet tattico blu, cartellina stretta al petto, sorriso gentile | capelli `messy` castani, iride ambra, gilet a pannelli su camicia chiara, cartellina |
| Lucien | castano, codino, barba corta, sorriso furbo, giacca tattica verde scura, sciarpa grigia al vento, binocolo, guanti senza dita | `shaggy` con codino, barba corta, cinghie incrociate, sciarpa con un lembo al vento, binocolo in mano |
| Cassius | maturo, capelli neri tirati indietro con una ciocca grigia, sguardo severo, abito nero a tre pezzi, cravatta rossa, guanti neri, timbro rosso | `slick` con ciocca grigia, sopracciglia severe, barba corta, cravatta rossa, guanti scuri, timbro in mano (niente più monocolo) |
| Ambrose | anziano, capelli d'argento raccolti in coda, pizzetto, cappotto lungo nero ricamato d'oro, orologio da tasca | `pony` d'argento, pizzetto, rughe, cappotto lungo con le falde, orologio d'oro; **accento oro `#E6C36A`** |
| Pascal | capelli neri ordinati con la riga, occhiali tondi, dolcevita e cappotto lungo nero, quaderno con il grafico luminoso | `parted`, occhiali tondi, cappotto lungo, quaderno aperto con la linea del grafico |
| Vesper | donna, caschetto nero con una ciocca sull'occhio, monocolo con catenella, uniforme militare nera con finiture d'oro, stivali alti | `bob` con la ciocca lunga, monocolo (passato da Cassius a lei), uniforme con la linea d'oro (niente più cappello) |
| Zephyr | ragazzo, capelli viola spettinati, occhi viola, sorriso largo, giacca nera oversize piena di toppe, accendino dalla fiamma blu, scarpe da ginnastica | `spiky` viola, iride viola, cappuccio e toppe, accendino con la fiamma che guizza; **accento viola `#A97BFF`** |

Accenti cambiati per seguire i ritratti: Ambrose passa dal viola all'oro, Zephyr dal giallo al viola. Il Quartier generale 2D usa ancora i colori vecchi: vanno allineati.

## Volti (v2, 15/12/2026)

Il volto è una texture disegnata dal codice: occhi, sopracciglia, bocca e guance animati, con ammiccare, sguardo ed espressione legati allo stato. Anteprima: `volti-v2.png`.

| Agente | Occhi | Sopracciglia e bocca | Capelli | Tratti | Tic del volto |
|---|---|---|---|---|---|
| **Filo** | grandi e tondi, iride ciano, due riflessi | alte (zelo), sorriso aperto | blu notte spettinati, ciuffo ribelle ciano | lentiggini, rossore | sbatte spesso le palpebre, sguardo che salta tra tastiera e te |
| **Lucien** | a mandorla e affilati, verde radar | angolate (fiuto), mezzo sorriso storto | grigio cenere arruffato, ciocca verde | pelle abbronzata | occhi che scrutano ai lati, come a sondare l'orizzonte |
| **Cassius** | stretti e calmi, palpebra a mezz'asta, iride argento | dritte e sottili, bocca a linea | argento pettinato all'indietro | segni d'età sotto gli occhi, monocolo con la spunta | ammicca di rado, sguardo fermo |
| **Ambrose** | morbidi e abbassati, lavanda, ciglia lunghe | appena tristi, sorriso minimo | viola scuro, lunghi e raccolti dietro | guanti | sguardo basso, come su una pagina |
| **Pascal** | piccoli e concentrati, azzurro dati | neutre, bocca a linea | blu-nero corti | occhiali con un grafico nella lente | quasi immobile, ammicca pochissimo |
| **Vesper** | felini, con eyeliner alato, iride rosa | leggermente arcuate, labbra colorate | quasi neri, lunghi, ciocca rosa, cappello a tesa larga | guanti neri | sguardo lento, a mezz'asta in pausa |
| **Zephyr** | enormi, iride oro con riflesso a stella | molto alte, ghigno aperto con un canino | oro a punte, punte chiare | pelle scura, rossore | non sta mai fermo: occhi rapidi, ammicca spesso |

Espressioni per stato:
- **al lavoro:** sopracciglia aggrottate, sguardo in basso verso la scrivania;
- **aspetta te:** sopracciglia alzate, ti guarda e accenna un sorriso;
- **in pausa:** palpebre a mezz'asta;
- **dorme:** occhi chiusi ad arco;
- **parla:** la bocca segue la voce e l'inquadratura passa al primo piano.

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
| **Ambrose** (archivista) | figura lunga e quieta; soprabito a mantella, guanti | lavanda `#E6C36A` | visore a schermo verticale, con il § | pagine luminose che si ordinano in pile | registro rilegato, catenella con le chiavi d'archivio |
| **Pascal** (analista) | asciutto e preciso; dolcevita, giacca strutturata, occhiali-HUD sopra il visore | azzurro dati `#7FD4FF` | visore rettangolare con griglia, e la riga che sale | grafici olografici che ruotano in orbita | regolo argento, polsino con contatore |
| **Vesper** (regista) | elegante e scura; cappotto lungo asimmetrico, cappello a tesa larga | rosa `#FF6FAE` | visore nero con una sola linea di luce | cornici di inquadratura che si aprono attorno al soggetto | mirino da regista al collo, guanti neri |
| **Zephyr** (deviazioni) | il più dinamico; giacca oversize con nastri che svolazzano, scarpe da corsa | giallo `#A97BFF` | visore tondo, con le scintille | scintille che collegano punti lontani | sfera di luce da lanciare, spille spaiate sulla giacca |

## Due strade per costruirli

1. **Procedurale anime (subito, senza lavoro per il Direttore).** La sessione settimanale porta l'avatar di codice verso queste silhouette: proporzioni, giacche e mantelle a pannelli, nastri e code con molle semplici, inserti argento, visore. Ha un tetto di dettaglio, ma è coerente.
2. **Modelli VRoid (il salto vero).**
   - Il Direttore crea i sette in **VRoid Studio**, gratuito per Windows e Mac, seguendo questa tabella, ed esporta il file `.vrm`.
   - Il visore si fa con un accessorio o con una texture sul volto. Lo schermo animato lo sostituisce il codice, sul materiale del visore.
   - I file si caricano nella pagina con la capacità `assets` e three-vrm li anima: molle per capelli e abiti, respiro, sguardo, gesti.
   - Finché un modello manca, quell'agente resta procedurale.

Non ho verificato se **VRoid Mobile** su iPhone esporti `.vrm`: va controllato prima di contarci.
