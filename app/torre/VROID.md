# Piano B — i sette in 3D con VRoid Studio

Lo schermo di chiamata della Watchtower (v11) oggi mostra il ritratto ufficiale in rilievo. Il piano B lo sostituisce con un modello 3D vero, in stile anime, che si muove, batte le palpebre e muove la bocca mentre parla.

## Perché VRoid
- **VRoid Studio** (pixiv) è gratuito, gira su Mac e Windows ed esporta in formato **VRM**, uno standard aperto.
- La Watchtower legge i VRM con **three-vrm** (licenza MIT), senza servizi a pagamento.
- I modelli li costruisce il Direttore partendo dai ritratti ufficiali. Non si copiano personaggi o modelli di giochi esistenti: Wuthering Waves resta solo un riferimento di stile (toni pastello, contorni puliti, luce morbida).

## Come si costruisce un agente (circa 1–2 ore ciascuno)
1. Apri VRoid Studio, «Nuovo», scegli il corpo base (maschile o femminile).
2. **Volto**: occhi, sopracciglia e bocca dalla tabella qui sotto; usa il ritratto ufficiale in `prova/ritratti/` come riferimento sullo schermo accanto.
3. **Capelli**: parti da un preset vicino e modifica le ciocche a mano.
4. **Abiti**: preset più colori; i dettagli (stemmi, ricami) si dipingono nella texture.
5. **Esporta**: «Esporta VRM», versione VRM 1.0, poligoni ridotti a circa 30 000, texture 1024 px. Il file non deve superare circa 15 MB.
6. Nei metadati VRM indica come autore «Nexus 0.01» e come uso «solo questo progetto».
7. Salva il file come `prova/vrm/<id>.vrm` (per esempio `vrm/cassius.vrm`) e caricalo nel repo o mandamelo in chat.

| Agente | Corpo e volto | Capelli | Abiti e oggetto |
|---|---|---|---|
| Filo | giovane, occhi castani, sorriso gentile | castani spettinati | camicia kaki con le maniche arrotolate, gilet tattico blu; cartellina |
| Lucien | barba corta, sorriso furbo | castani con codino | giacca tattica verde scura, sciarpa grigia, guanti senza dita; binocolo |
| Cassius | maturo, sguardo severo | neri tirati indietro, una ciocca grigia | abito nero a tre pezzi, cravatta rossa, guanti neri; timbro rosso |
| Ambrose | anziano, pizzetto | d'argento raccolti in coda | cappotto lungo nero ricamato d'oro; orologio da tasca |
| Pascal | occhiali tondi | neri ordinati, con la riga | dolcevita e cappotto lungo nero; quaderno |
| Vesper | donna, monocolo con catenella | caschetto nero, una ciocca sull'occhio | uniforme militare nera con finiture d'oro, stivali alti |
| Zephyr | ragazzo, occhi viola, sorriso largo | viola spettinati | giacca nera oversize con toppe, scarpe da ginnastica; accendino dalla fiamma blu |

## Cosa farà la Watchtower quando arriva il primo file
- Se esiste `vrm/<id>.vrm`, la chiamata mostra il modello al posto del ritratto, dentro la stessa cornice olografica.
- Il modello avrà un'animazione idle adatta al carattere, le palpebre che battono e la bocca a tempo con la voce (TTS).
- Gli agenti senza modello continuano a usare il ritratto: si può procedere uno alla volta.
