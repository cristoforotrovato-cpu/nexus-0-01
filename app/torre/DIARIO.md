# Diario dei miglioramenti — Watchtower 3D

Ogni voce riporta: data, passo del piano (STILE.md §3), cosa è cambiato, punteggio, fps e prossima mossa.

Punteggio da 1 a 5 su sei criteri: forma · luce · materiali · movimento · carattere · prestazioni.

## 15/12/2026 · v0 — prova di base
- Avatar procedurale con testa-schermo, 4 stati, gesti per agente, chat con sample e voce tts.
- Punteggio: forma 2 · luce 1 · materiali 1 · movimento 3 · carattere 3 · prestazioni 5.
- Fps: 30 su iPhone simulato.

## 15/12/2026 · v1 — S1 luce e materiali, primo pezzo di S2
- Toon shading a tre fasce (MeshToonMaterial), contorni a scafo invertito, luce principale calda e controluce ciano (rim), tone mapping ACES.
- Bloom (UnrealBloomPass) con qualità adattiva: si spegne da solo sotto i 24 fps, e c'è un tasto per sceglierla a mano.
- Cielo a gradiente, skyline lontana con finestre accese, polvere di luce.
- Punteggio: forma 2 · luce 3 · materiali 3 · movimento 3 · carattere 3 · prestazioni 4.
- Fps: il simulatore senza GPU scende a 16–25 fps con il bloom e passa da solo alla qualità ridotta. Sull'iPhone vero va misurato.
- Prossima mossa: dopo la decisione del Direttore (15/12, PERSONAGGI.md), portare l'avatar alle proporzioni anime (7 teste, gambe lunghe, spalle nette) e trasformare la testa-monitor in visore-schermo; poi giacche e mantelle a pannelli e inserti argento.

## 15/12/2026 · v2 — volti anime
- Decisione del Direttore: volti anime scoperti. Il volto è una texture disegnata dal codice (occhi a strati con riflessi, ciglia, sopracciglia, bocca, guance) su una testa sferica toon, con capelli a ciocche, frangia e accessori (monocolo, occhiali, cappello).
- Ammiccare, sguardo e espressioni cambiano con lo stato; la bocca segue la voce. Il primo piano si attiva con un tasto e in automatico quando l'agente parla.
- Il simbolo dello schermo diventa un piccolo ologramma accanto alla tempia.
- Luci riequilibrate: meno esposizione, luce d'accento spostata sulla scrivania, tonalità della pelle ancorate.
- Punteggio: forma 3 · luce 3 · materiali 3 · movimento 3 · carattere 4 · prestazioni 4, totale 20 su 30.
- Fps: in simulazione senza errori, qualità ridotta circa 30.
- Limiti visibili: frange a coni ancora rigide, corpo ancora «robotico» rispetto alla testa, pelle un po' piatta.
- Prossima mossa: frangia e ciocche a nastro curvo (al posto dei coni), con ombra del capello sulla fronte; poi il corpo con collo, spalle e giacca in proporzioni anime.

## 15/12/2026 · v3 — direzione «Ponte olografico» (DIREZIONE.md)
- Agenti resi come ologrammi: shader con fresnel, linee di scansione e sfarfallio, contorno nel colore d'accento, occlusori per non vedere attraverso la testa.
- Volti anime ridisegnati in linee di luce, con pupille trasparenti e sopracciglia luminose.
- Ambiente: pavimento a griglia con impulsi radiali, fascio del proiettore, tre anelli orbitali, particelle che salgono.
- Tre pannelli olografici con nome, ruolo, stato, attività e registro del 15/12; inquadratura leggermente inclinata in primo piano.
- Punteggio: forma 3 · luce 4 · materiali 4 · movimento 3 · carattere 4 · prestazioni 3, totale 21 su 30.
- Fps: nel simulatore senza GPU 14–18 (più shader). Sull'iPhone va misurato: la qualità adattiva spegne il bloom sotto i 24.
- Prossima mossa: tappa 2 di DIREZIONE.md, la sala comune con i sette in semicerchio (geometria condivisa, un solo pannello per agente, primo piano al tocco). Poi, a parte, rimuovere il doppio contorno del mento.

## 15/12/2026 · v4 — sala comune (tappa 2 di DIREZIONE.md)
- I sette agenti in semicerchio, ciascuno alla sua postazione: scrivania, sedia, fascio del proiettore, anello a terra e targa olografica con nome e stato.
- Al centro c'è un nucleo olografico; in alto un pannello con il registro e l'ultimo passaggio di lavoro.
- Passaggi di lavoro come archi di luce con un impulso che viaggia dal mittente al destinatario; all'arrivo l'anello del destinatario si accende. Sequenza di esempio, presa dal ciclo del 15/12.
- Stati di esempio diversi per agente: lavora, aspetta te, pausa, dorme.
- Interazione: si tocca un agente o il suo nome per avvicinarsi; «Primo piano» segue la testa; «Sala» torna alla vista d'insieme. La chat parla con l'agente selezionato.
- Prestazioni: i volti si ridisegnano a turno (quello selezionato 20 volte al secondo, gli altri circa 3).
- Punteggio: forma 3 · luce 4 · materiali 4 · movimento 4 · carattere 4 · prestazioni 3, totale 22 su 30.
- Fps: nel simulatore senza GPU 14–17. Sull'iPhone va misurato.
- Prossima mossa: tappa 3 di DIREZIONE.md, collegare i pannelli e gli stati a `torre/stato` del Quartier generale (dichiarare la capacità db e leggere lo stesso documento). Poi rifinire capelli e corpi.

## 15/12/2026 · v5 — interfaccia «alla Apple» e dati veri (tappa 3)
- Misura del Direttore sull'iPhone: 4,2 ms per fotogramma. Il calcolo del telefono è largo, c'è margine per altro dettaglio.
- Interfaccia ridisegnata secondo i principi Apple:
  - la scena occupa tutto lo schermo e i comandi galleggiano in vetro smerigliato;
  - titolo grande con un sottotitolo di stato;
  - controllo segmentato Sala / Agente / Volto;
  - dock degli agenti con un punto colorato, dove il nome compare solo sul selezionato;
  - barra di chat in basso, con un foglio che si apre trascinando la maniglia o scrivendo;
  - le opzioni secondarie (stato di anteprima, voce, rotazione, qualità, prestazioni) sono nel menu «…», con interruttori iOS;
  - font di sistema, bersagli da 44 px, animazioni a molla, «riduci movimento» rispettato.
- Dati veri: la sala legge `torre/stato` dal proprio db, ogni 60 secondi e al ritorno nell'app. Stati e attività degli agenti, registro, sequenza dei passaggi di lavoro (ricavata dagli eventi) e riepilogo «N al lavoro · N aspettano te». La skill `/ciclo-ricerca` ora scrive lo stato in entrambe le app.
- In verticale la sala si allontana da sola per mostrare tutti e sette.
- Punteggio: forma 3 · luce 4 · materiali 4 · movimento 4 · carattere 4 · prestazioni 4, totale 23 su 30.
- Prossima mossa: tappa 4, rifinitura dei personaggi (capelli a nastro curvo al posto dei coni, mani, abiti a pannelli), sfruttando il margine di calcolo misurato.

## v6 — 15/12/2026 — l'osservatorio
- Scopo dichiarato dal Direttore: la Watchtower è la sala da cui gli agenti fanno la ronda sui canali ufficiali (DIREZIONE.md, «Lo scopo»).
- Script `strumenti/ronda/ronda.py` (senza AI) su 11 fonti; prima ronda: 58 novità lette, 15 schede in `torre/radar`.
- Nell'app: il nucleo diventa un globo olografico con un punto pulsante per scheda, nel colore dell'agente; il tasto globo o un tocco sul globo apre il foglio Radar (filtri, «Apri la fonte», «Approfondisci»).
- Ronda programmata ogni lunedì alle 7:23 (trig_01UfgjKZQci4F9tJqq4CYx2S).
- Punteggio 24 (+1: l'app ora serve al lavoro, non solo a guardare).

## v7 — 15/12/2026 — anime realistico
- Capelli: ciocche curve e assottigliate (nastri lungo curve Catmull-Rom, orientati sulla testa) al posto dei coni; frangia, ciocche laterali e nuca per ogni stile.
- Volto: cranio ovale con mento affusolato modellato nella geometria (via la sfera della mascella, che faceva una banda scura); iride a raggi con anello, piega della palpebra, ciglia esterne, naso con luce.
- Corpo: proporzioni più adulte (testa al 90%, collo più lungo, braccia più sottili), busto modellato a tornio con vita, giacca a pannelli olografici con bordi nel colore d'accento, colletto, spalline e cintura; mani con palmo, quattro dita e pollice.
- Immagini: volti-v7.png, sala-v7.png. Prova: nessun errore.
- Punteggio 26 (+2: i personaggi leggono come anime realistici, non più come pupazzi).
- Prossima mossa: espressioni più ricche (sopracciglia e bocca legate al testo che dicono), ciocche che ondeggiano con il movimento, aberrazione cromatica leggera.

## v8 — 15/12/2026 — i ritratti ufficiali
- Il Direttore ha consegnato i sette ritratti ufficiali: diventano canone (PERSONAGGI.md, «Canone»). Copie leggere (480 px) in `prova/ritratti/`.
- Ologrammi allineati ai ritratti: capelli, occhi, barba, rughe, abiti (gilet, abito con cravatta, cappotto lungo, uniforme, giacca tattica, giacca con cappuccio e toppe) e oggetti (cartellina, binocolo, timbro, orologio, quaderno, accendino); monocolo da Cassius a Vesper; cappello di Vesper tolto.
- Accenti: Ambrose oro `#E6C36A`, Zephyr viola `#A97BFF`.
- Nell'app: scheda agente con il ritratto ufficiale (toccando il nome in alto o di nuovo l'agente nel dock).
- Immagini: volti-v8.png, sala-v8-agenti.png. Prova: nessun errore.
- Punteggio 28 (+2: personaggi riconoscibili e coerenti con l'identità ufficiale).
- Da fare: la ciocca sull'occhio di Vesper non si vede ancora; il pannello 3D in vista Agente si sovrappone al controllo segmentato; capelli tirati indietro ancora un po' a righe.

## v9 — 15/12/2026 — ologrammi in rilievo e Terra
- Scelta del Direttore: soluzione A (ritratti in rilievo) e Terra olografica.
- Ogni agente è il suo ritratto ufficiale scontornato, con la profondità stimata (strumenti/ologrammi): in piedi davanti alla postazione, con respiro, capelli che ondeggiano, bordo nel colore d'accento, luce che si abbassa se dorme o è in pausa e alone che pulsa quando parla.
- Sullo sfondo la Terra olografica: NASA Blue Marble e Black Marble, giorno e notte sull'ora reale, atmosfera, meridiani, anello orbitale; le schede del Radar si accendono sulle città delle fonti (Bruxelles, Lussemburgo, Roma, Ithaca, San Francisco). Toccare la Terra apre il Radar. Il globo centrale è stato tolto.
- Gli avatar procedurali restano nel codice (nascosti) come riserva.
- Limiti: gli ologrammi si guardano bene entro circa 25° di lato; le pose sono quelle dei ritratti.
- Punteggio 34 (+6: il realismo è quello delle illustrazioni ufficiali).
- Prossima mossa: palpebre che battono e bocca che si muove (ritagliate dai ritratti), il pannello centrale spostato per non coprire la Terra, la Terra anche nel Quartier generale.

## v10 — 15/12/2026 — i monitor degli agenti
- Proposta del Direttore: niente più agenti alle scrivanie, ma schermi ai lati con i volti. La Terra resta al centro.
- Sette monitor olografici in due colonne inclinate verso il centro (a sinistra Filo, Lucien, Pascal, Zephyr; a destra Cassius, Ambrose, Vesper). Ognuno mostra il volto dal ritratto ufficiale in rilievo (parallasse secondo la posizione della camera), respiro e righe di scansione; sotto, nome, ruolo, stato a pastiglia, attività in corso e numero di schede nel Radar.
- Dinamici: barra di scansione se lavora, bordo che pulsa se aspetta te, volto spento e «z z z» se dorme, equalizzatore se parla; selezionato si illumina. Le linee dei passaggi di lavoro ora collegano i monitor.
- Interattivi: toccare un monitor lo apre (vista Agente), Volto ingrandisce sul viso, toccare di nuovo apre la scheda con il ritratto intero.
- L'inquadratura della sala si adatta alla larghezza dello schermo, così in verticale si vedono tutti e sette.
- Punteggio 37 (+3: più leggibile e più utile da telefono).

## v11 — 15/12/2026 — lo spazio e la chiamata olografica
- Richiesta del Direttore: un solo schermo, olografico, che si accende quando un agente prende la parola dopo una chiamata; interfaccia dinamica e tridimensionale; l'ambiente diventa lo spazio.
- Niente più sala: la Terra olografica fluttua nello spazio, tra 6 000 stelle che scintillano, una nebulosa, il Sole nella sua posizione reale e la Luna.
- I sette agenti sono satelliti in orbita, ciascuno con la sua orbita, il suo colore e il suo nome.
- Chiamata: tocchi un satellite o un nome → il satellite squilla (anelli e un raggio verso di te) → lo schermo si materializza dalla linea centrale con un'interferenza, tra archi rotanti e due pannelli laterali inclinati («In linea» con stato e attività; «Dal Radar» con le schede dell'agente).
- Una capsula in alto sostituisce i tre pulsanti: nome, timer, «Volto» per ingrandire, tasto rosso per chiudere. Alla chiusura lo schermo si dissolve e la camera torna sull'orbita.
- Piano B preparato: guida `VROID.md` per costruire i modelli 3D con VRoid Studio (gratuito); il caricatore VRM entra con il primo file.
- Punteggio 40 (+3: più scenico e più semplice da usare).

## v12 — 15/12/2026 — realismo «cinematografico NASA»
- Scelte del Direttore: realismo su agenti, Terra e spazio, schermo olografico; agenti con ritratti animati ora e modelli VRoid poi; stile cinematografico NASA; peso in equilibrio.
- Terra: luce del Sole reale con il terminatore, riflesso del Sole sugli oceani, nuvole che scorrono e fanno ombra, rilievo delle montagne, luci delle città calde sul lato notte, atmosfera sottile che si arrossa al tramonto. La Terra si orienta perché il Sole arrivi sempre di lato (giorno e notte visibili insieme). Texture da three-globe (licenza MIT): `terra/nuvole.jpg`, `terra/mare-rilievo.jpg`.
- Spazio: via lattea con polveri scure al posto della nebulosa viola; stelle dai colori naturali; via l'anello olografico intorno alla Terra.
- Schermo: fascio di luce volumetrico dal proiettore sotto lo schermo, polvere luminosa, leggero sfarfallio; lo zoom «Volto» ora punta sul viso reale di ciascuno (prima Lucien mostrava solo i capelli).
- Provato e scartato: palpebre e bocca dipinte sopra i ritratti. Sulle illustrazioni sembravano macchie, contrarie allo stile scelto. Restano i micro-movimenti della testa. Le palpebre e la bocca vere arriveranno con i modelli VRoid o con varianti dei ritratti (occhi chiusi, bocca aperta).
- Punteggio 43 (+3).

## v13 — 15/12/2026 — le espressioni vive
- Il Direttore ha generato con Nano Banana, per ciascuno dei sette, un foglio 3x2: originale, occhi chiusi, occhi socchiusi, bocca «a», «e», «o».
- Verifica: il primo riquadro coincide con l'ologramma (scala 1:1, spostamento massimo 2 px) e le varianti si spostano al massimo di 1 px.
- Nuovo strumento `strumenti/ologrammi/espressioni.py`: trova dove ogni variante differisce dall'originale, tiene solo occhi (sopra) e bocca (sotto), corregge il colore e innesta quelle zone sul ritratto nitido. Uscita: un atlante `olo/<id>-v.jpg` per agente (circa 50 KB).
- Nello schermo di chiamata: battito di ciglia naturale (ogni 2–5,5 secondi, a volte doppio) e labbra che passano tra «a», «e», «o» mentre l'agente parla con la voce (TTS).
- Limiti: le varianti sono a risoluzione più bassa del ritratto (si nota solo da vicino); gli occhi chiusi di Cassius sono un po' chiari; il labiale è ritmico, non legato ai fonemi reali.
- Punteggio 46 (+3: gli agenti sono vivi).

## v14 — 15/12/2026 — la Terra dal vivo, alla Apple
- Indirizzo del Direttore: realismo «stile Apple», cioè luce pulita, colori calibrati, nessun effetto gridato.
- Nuvole reali del giorno prima da NASA GIBS (mediana di tre satelliti per togliere il riflesso del Sole; nella notte polare resta la mappa di base). Le nuvole ora sono ferme, perché sono quelle vere.
- La ISS dove si trova adesso, con l'orbita dei prossimi 95 minuti: il browser la calcola dagli elementi orbitali di CelesTrak (satellite.js). Toccandola si leggono quota, velocità e posizione.
- Il cielo vero: 5 044 stelle del catalogo HYG, nitide e senza scintillio, che ruotano con il tempo siderale; la via lattea è allineata al piano galattico reale.
- Resa: bloom solo sulle vere alte luci, oceani blu profondo, nuvole più morbide, vignettatura leggera; in chiamata lo sfondo si abbassa e la chiamata si apre con il simbolo Nexus.
- Riga dei crediti sotto l'invito (NASA, HYG, CelesTrak).
- La ronda del lunedì ora aggiorna anche nuvole e ISS (`strumenti/terra/`).
- Punteggio 50 (+4).

## v15 — 16/12/2026 — volti centrati e 42 fonti in 11 campi
- Richiesta del Direttore: volti centrati e mai tagliati; la Watchtower deve guardare oltre IA ed economia, verso geologia, biologia, medicina, sviluppo, guerra, capitalismo, cultura e diritti, usando fonti pubbliche, gratuite e rispettose della privacy.
- Volti: l'inquadratura di ogni agente (in sala e in chiamata) si centra sui punti reali di occhi e bocca; in «Volto» lo zoom scende da 1,55 a 1,25 e si centra su tutta la testa, così capelli e mento restano dentro.
- Ronda: da 11 a 42 fonti ufficiali in 11 campi (catalogo `strumenti/ronda/fonti.json`); tutte rispondono. 14 provate e scartate, con il motivo nel README.
- Privacy: solo titolo, link, data e fonte; mai nomi di autori o abstract.
- Radar: filtri per campo, con colore e numero di schede; ogni scheda porta il campo. I terremoti si accendono sul globo nel punto vero.
- Prima ronda allargata: 161 novità, 47 schede nel Radar.
- Punteggio 53 (+3).

## v15.2 — 16/12/2026 — librerie dentro l'app
- three.js 0.169.0 (con gli effetti di post-produzione) e satellite.js 5.0.0 ora stanno in `prova/lib/`, prese dai pacchetti ufficiali npm, con licenze e impronte SHA-256 (`lib/README.md`).
- L'app non scarica più codice da CDN esterni: meno superficie d'attacco, nessuna dipendenza da jsdelivr. Prova con ogni richiesta esterna bloccata: zero richieste, zero errori.
- Resta il riquadro rosso che mostra a schermo eventuali errori.

## v15.3 — 16/12/2026 — prove automatiche su GitHub
- A ogni push e pull request GitHub prova da solo l'app su un iPhone simulato, con la rete esterna bloccata: 10 verifiche (scena, Radar, filtri, link https, chiamate, Volto, nessun errore, nessuna richiesta esterna). Le schermate restano 14 giorni tra i risultati.
- Prove della ronda senza rete: catalogo valido (campi, agenti, licenze, https), ogni tipo di fonte letto bene, luoghi dei terremoti, e un controllo privacy che fallisce se nel Radar finiscono nomi di autori o campi non ammessi.
- Controllo segreti: blocca chiavi, token, password ed email personali nei file del repository.
- Ogni lunedì, prima della ronda, un giro di salute su tutte le 42 fonti con tabella dell'esito.
- Azioni di GitHub fissate per impronta (non per etichetta) e permessi in sola lettura: difesa dagli attacchi alla catena di fornitura.

## v15.4 — 16/12/2026 — briefing del mattino e widget iPhone
- Widget «Watchtower Briefing» (artifact privato): le 3 schede del giorno con il colore del campo e la fonte; ogni scheda apre la fonte ufficiale. Il formato grande aggiunge le novità del giorno per campo. Anche sulla schermata di blocco.
- Ogni mattina alle 6:43 un'attività programmata legge le novità degli ultimi 2 giorni (`ronda.py --giorni 2`), sceglie 3 schede di campi diversi, scrive `app/torre/briefing/oggi.json`, fa push e manda una notifica al telefono.
- Il widget legge quel file pubblico ogni ora circa: non serve il connettore degli artifact.

## v16 — 16/12/2026 — coda «Da decidere» e temi da seguire
- Nuovo pulsante con la spunta: la coda delle decisioni in attesa, con Sì/No e Annulla. Le scelte restano nel database privato; le esegue la sessione successiva. Vedi `CODA.md`.
- Radar: «＋ Tema» con parole chiave; le schede corrispondenti salgono in cima con la stella e hanno il loro filtro.
- `ronda.py --temi FILE` marca gli elementi che nominano un tema. Prove: 18/18 sul telefono, 7 test della ronda.

## 16/12/2026 — controllo di sicurezza di tutte le repo
- Nessun segreto e nessun dato personale di terzi nella storia di nexus-0-01, P-contro-NP e divario-retributivo-di-genere; il materiale sul lavoro è solo aggregato.
- Aggiunti: analisi del codice CodeQL (`.github/workflows/codeql.yml`), Dependabot, `SECURITY.md` con la segnalazione privata, regole `.gitignore` per i segreti, `persist-credentials: false` nelle prove.

## v16.1–16.2 — 16/12/2026 — stile Nexus su widget e app
- Widget «Terminale Nexus»: blu notte, solo ciano, etichette mono, `>` e cursore a blocco; mostra la coda (solo il numero) e la domanda del giorno di Zephyr (CANALE APERTO). Il briefing scrive i campi `attesa` e `domanda`.
- App: Inter e JetBrains Mono copiati nel repo (OFL, nessuna CDN); intestazioni mono maiuscole con filetto ciano; il ciano è l'unico accento (bottoni, interruttori, Sì, temi). I colori dei campi restano solo come segni nel Radar. Prove: 18/18.

## v16.3 — 16/12/2026 — modalità voce
- Microfono sempre visibile. Nel browser e nell'app desktop detta e invia da solo dopo una pausa; su iPhone apre la tastiera per dettare col suo microfono.
- Comandi capiti dall'app, senza AI e senza token: «aiuto», «briefing», «cosa c'è da decidere» poi «sì», «no», «salta», «annulla»; «passami Cassius»; «Cassius, …» per parlare a un agente; «apri il radar», «apri la coda», «chiudi»; «basta». Le risposte sono lette ad alta voce con la voce dell'agente. Un sì a voce registra la scelta e si può annullare; nulla parte da solo.
- Prove: 24/24 (6 nuove per la voce).

## v16.4 — 16/12/2026 — Vesper in foto (pilota iperrealismo)
- Il Direttore ha generato con Nano Banana la versione fotografica di Vesper, fedele al canone (uniforme nera con l'oro, monocolo, caschetto, sguardo freddo), con il prompt di `IPERREALISMO.md`. Il primo tentativo aveva cambiato abiti ed espressione ed è stato scartato.
- Nuovo `strumenti/ologrammi/prep-foto.py` (scontorno `isnet-general-use`). Ologramma, profondità, punti del viso e ritratto della scheda aggiornati; l'illustrazione resta in `prova/ritratti/anime/`.
- Battito di ciglia e labiale di Vesper sospesi finché non arriva il foglio delle espressioni sulla foto. Test: 26/26, con il Volto di Vesper.

## v16.5 — 16/12/2026 — più fluida su iPhone
- Misura: il JavaScript pesa 2–3 ms a fotogramma; il limite è la GPU. Sotto la soglia c'erano scatti da shader compilati al volo (60 ms) e da 7 schede ridisegnate nello stesso fotogramma.
- Ora: 60 fps (30 a riposo dopo 30 s senza tocchi in sala, per la batteria); risoluzione che scende da 2× a 1,25× se i fotogrammi calano e risale quando torna fluida, prima di spegnere il bagliore; shader compilati tutti prima del primo fotogramma; controllo errori degli shader solo con `?debug`; schede degli agenti ridisegnate una alla volta.

## v17 — 16/12/2026 — ordini agli agenti e artefatti
- Nuovo pannello **Ordini** (tasto in alto): Nuovo, Attivi, Da approvare, Archivio, Artefatti. Un ordine ha compito, agente, testo e stato; dalle schede si approva, si chiede di rifare con una nota, si scarta, si annulla.
- La Redazione (attività programmata, 3 volte al giorno) esegue gli ordini con gli agenti e le skill del repo e riporta esito e link; «Esegui ora» la avvia subito tramite il connettore Claude Code (permesso ristretto a `fire_trigger`). Regolamento in `ORDINI.md`.
- A voce: «ordina a Lucien…», «ordina subito a…», «ordini».
- Artefatti: elenco dei propri artifact di Claude con il link, aggiornato dalla Redazione.
- Sicurezza: politica minima nella pagina, limiti agli ordini, un avvio al minuto. Documenti per uno store: `STORE.md`, `NOTICE.md`, `PRIVACY.md`. Test: 29/29.

## v17.1 — 16/12/2026 — microfono vero, barra unica, cassaforte
- Microfono a tre livelli: dettatura di Claude (Chrome, app desktop), riconoscimento vocale del sistema se la pagina lo ha, altrimenti (iPhone) tastiera con il suo microfono e invio automatico quando smetti di parlare. Stati visibili: rosso che pulsa quando ascolta, ciano quando aspetta la tastiera, fumetto con l'istruzione.
- Barra in alto unica, a capsula di vetro; badge con significato (grigio per le novità del Radar, ciano per le decisioni, arancio per gli ordini da approvare); badge vuoti nascosti; sottotitolo su una riga; ogni tasto risponde al tocco; anelli di focus per la tastiera.
- Riservatezza: noindex, no-referrer, link senza referrer; Cassaforte con backup cifrato e ripristino. `SICUREZZA.md`. Test: 31/31.

## 16/12/2026 — repo diviso
- Il repo storico è diventato **`nexus-watchtower`**, privato (rinominato dal Direttore): storia completa, PR #1, app, Redazione, ordini, diario.
- Nuova vetrina **`nexus-0-01`** con una storia di un solo commit: paper, ricerche, kit, pipeline, brand, manuale, schede, programmi degli agenti, metodo sui dati ufficiali, `briefing/oggi.json`. Tolti i riferimenti alla Watchtower e il nome del profilo personale nell'archivio.
- Attività programmate (ronda, briefing, Redazione, miglioramento del venerdì) spostate sul repo privato; il briefing copia anche `briefing/oggi.json` nella vetrina; il widget lo legge da lì.

## v18 — 16/12/2026 — Plancia, Paper, Studio, Salute, risparmio
- **Plancia** (primo tasto in alto, a griglia): un'unica scheda con quattro viste. Badge = decisioni in attesa + ordini da approvare.
  - **Oggi**: saluto, quattro riquadri (da decidere, da approvare, al lavoro, dal radar) che aprono il pannello giusto, prossime uscite, tre segnali del radar, prossimi giri delle attività.
  - **Paper**: versione, data, DOI (o «in attesa»), errata con le ultime voci, post collegato; «Fai verificare» (Cassius), «Aggiorna» con nota (Filo), «Ricava un post» (Filo). Programmi ancora senza paper in fondo.
  - **Studio**: calendario a 14 giorni con le uscite; caroselli da sfogliare col dito (miniature WebP leggere); «Nota su questa slide» diventa un ordine a Vesper con kit e numero di slide.
  - **Salute**: le quattro attività programmate, con l'ultimo giro (regolare, in ritardo, non riuscito, in pausa) letto in diretta e «Rilancia ora» con doppia conferma (consuma token; al massimo una volta ogni 5 minuti).
- Dati di Paper e Studio: `strumenti/app/indice.py` li ricava dal repo (`dati/redazione.json`); si rigenerano a ogni pubblicazione dell'app.
- Prestazioni: fino a 120 fotogrammi mentre tocchi, dove lo schermo e il sistema lo permettono (nella vista web di iPhone il sistema di solito si ferma a 60); 20 fotogrammi sotto un pannello aperto, perché lì la sala si vede sfocata; Basso consumo di iOS riconosciuto da solo (30 fps e risoluzione ridotta); interruttore «Risparmio energetico» nel menu.
- Voce: «oggi», «paper», «studio», «salute».
- Permesso in più all'app: leggere lo stato delle attività programmate (`list_triggers`). Test: 37/37.

## v18.1 — 16/12/2026 — Fili: dagli incroci alle idee
- Nuova vista **Fili** nella Plancia (e i due più forti in «Oggi»). Un motore locale e gratuito legge ogni scheda del radar e riconosce 19 concetti in italiano e in inglese (IA, privacy, minori, lavoro, clima, regole, sovranità tecnologica…). Trova i temi che tornano su più fonti e più campi e gli incroci tra due concetti.
- **Ricorrenze**: ogni giorno l'app salva nel suo database privato (`torre/storia`, 30 giorni) quante volte compare ogni concetto. Così un filo risulta «nuovo», «in crescita» o «ricorrente».
- Per ogni filo: i segnali con link alle fonti ufficiali; se un paper Nexus lo tocca già («aggiornarlo invece di ripartire») o se è uno «spazio libero»; quattro suggerimenti (paper, post, app o strumento, domanda di ricerca).
- Ogni filo ha quattro tasti. Tre diventano ordini: «Approfondisci» (Lucien), «Proponi un paper» (Filo), «Idee con Zephyr». «Segui» lo aggiunge ai temi che segui. Voce: «fili» o «cosa sta emergendo». Test: 38/38.
- Il motore non usa servizi esterni né chiamate a Claude: costa zero token. La parte creativa vera la fanno gli agenti, solo quando tocchi un tasto.

## v18.2 — 16/12/2026 — Fili della settimana (Zephyr)
- Il venerdì alle 19:17 parte una nuova attività programmata: legge le fonti ufficiali degli ultimi 7 giorni e calcola i fili con lo stesso motore dell'app, portato in Python (`strumenti/fili/fili.py`; concetti condivisi in `strumenti/fili/concetti.json`). Poi Zephyr scrive 3 proposte: almeno un paper e un'app o strumento, ognuna con perché ora, primo passo, agente e limite.
- Uscita: `app/torre/fili/settimana.json` e `redazione/fili/AAAA-MM-GG.md` nel repo privato. Con il connettore degli artifact anche nell'app, in cima a Plancia → Fili, con il tasto «Fai partire», che crea un ordine.
- Notifica sul telefono con il titolo della settimana e le 3 proposte. Salute ora segue cinque attività. Test: 39/39.

## v18.3 — 16/12/2026 — Zephyr fa analisi serie
- Il giro del venerdì cerca opportunità di guadagno, crescita e miglioramento. Per ogni proposta fa un'analisi su fonti pubbliche (al massimo 12 ricerche web): confronti con progetti simili (cosa si può prendere, con la licenza, e cosa no), potenziale di brevetto con l'anteriorità trovata, etica (GDPR, AI Act, sicurezza, persone vulnerabili). Una proposta che non regge eticamente viene sostituita.
- Nell'app ogni proposta ha un riquadro «Analisi» che si apre al tocco. Restano valutazioni preliminari e private: niente divulgazione prima di un parere. Test: 39/39.

## v19 — 16/12/2026 — widget allineato, Salute personale
- Widget: mostra i Fili (stesso motore dell'app) nel formato extra-grande, in quello orizzontale per iPad e nella schermata di blocco; la striscia «Fili» e quella in alto aprono la Watchtower. Il briefing del mattino scrive i primi 3 fili in `oggi.json` (solo nomi di concetti pubblici).
- Plancia: la vista che si chiamava «Salute» (le attività programmate) ora è **Attività**. **Salute** è nuova: i dati dell'Apple Watch (passi, battito a riposo, variabilità cardiaca, sonno, energia attiva, esercizio) importati da un Comando rapido di iOS. Medie a 7, 30 o 90 giorni, confronto col periodo prima, mini-grafici.
- Privacy: dati sanitari (art. 9 GDPR) solo nel database privato dell'app (`salute/AAAA-MM-GG`). Mai nei repo, nel widget o mandati agli agenti; inclusi nel backup cifrato della Cassaforte; «Cancella tutto» con conferma. Valori impossibili scartati all'import. Non è un parere medico.
- Né le pagine né i widget di Claude possono leggere Salute di Apple direttamente: il Comando rapido (gratuito, sul telefono) è il ponte. Voce: «salute», «attività». Test: 40/40.

## v20 — 16/12/2026 — Incroci, salute in un repo privato, strumenti rifacibili
- Nuovo repo **privato** `nexus-salute`. `salute.py` (solo Python standard) prende i file grezzi del Comando rapido e produce: dataset pulito (`dati/giorni.csv`), dizionario dei dati (`schema.json`), osservazioni con «direzioni» da provare (variazioni, tendenze, giorno della settimana, incroci tra misure anche col giorno dopo), grafici SVG in stile Nexus e matrice delle correlazioni.
- Il Comando rapido può spedire i dati direttamente lì, con un token limitato a quel solo repo. Un'azione rifà il report a ogni arrivo. Prove su dati sintetici, compresa la riproducibilità. Nessun agente legge quel repo.
- Plancia → **Incroci**: due serie qualsiasi (salute, radar per concetto, ordini e decisioni) sullo stesso tempo, ognuna con la sua scala. Mostra la nuvola di punti, la r di Pearson con quanti giorni e un giudizio a parole («correlazione non vuol dire causa»), e i 4 incroci più forti già calcolati. Se il legame è forte e non riguarda la salute, «Fai verificare a Pascal». Voce: «incroci».
- Salute: «Esporta CSV» per il repo privato; «12.345» all'italiana ora è letto come dodicimila.
- Revisione: lo storico dei Fili si scrive solo se è cambiato (prima: una scrittura al minuto).
- Riproducibilità: prove del motore dei Fili (anche lo stesso risultato dell'app), indice senza orario e controllato in CI, `strumenti/README.md` con i moduli riusabili, `strumenti/rifai.sh` per rifare e verificare tutto. Test: 41/41 + 11.

## v21 — 16/12/2026 — Cerca ovunque, Banco delle opportunità
- **Cerca ovunque**: campo in cima alla Plancia (e a voce «cerca …»). Cerca in un colpo radar, fili, banco, ordini, decisioni, paper, slide e artefatti. Parole in qualsiasi ordine, tutto in locale, niente rete. Tocca un risultato e ti porta dove sta.
- **Banco delle opportunità** (tab «Banco», a voce «banco»): le idee scelte (proposte di Zephyr, fili o scritte a mano) avanzano per stadi Idea → Verifica → Prototipo → Uscita. Punteggio ICE (impatto × fiducia ÷ sforzo) regolabile. A ogni stadio c'è l'ordine giusto: Cassius verifica, Zephyr fa il prototipo, Filo prepara l'uscita. Si salva nel database privato `banco/`.
- Pulsanti «Nel banco» sulle proposte della settimana e sui fili.
- Prove: 43/43 (2 nuove: banco, ricerca).
- Prossima mossa: nuove fonti ufficiali gratuite da verificare una per una (C3), mappa dei fili (C2).

## v22 — 16/12/2026 — mappa dei fili, gesti, guida, senza rete, blocco, briefing in cuffia, pulizia
- **Nuove fonti (C3)**: EPO (brevetti europei), EIC (innovazione UE), JRC (ricerca UE), ESA (scienza spaziale). Ogni fonte è stata provata una per una; quelle lasciate fuori, con il motivo, sono nel README della ronda. Nuovo concetto «Brevetti» nei fili. In tutto 46 fonti.
- **Mappa dei fili (C2)**: in «Fili», i 10 temi del radar come costellazione. Cerchio = segnali, linea = compaiono nella stessa notizia, arancio = già filo. Tocca un tema e vedi i suoi segnali (ricerca «#Tema»).
- **Gesti (A2)**: scorri a destra o a sinistra sulla Plancia per cambiare scheda; trascina giù il titolo di un pannello per chiuderlo. Lo scroll verticale resta nativo.
- **Guida (A4)**: cinque schede alla prima apertura, poi «Guida › Rivedi» dal menu.
- **Senza rete (D1)**: l'ultima copia di radar, decisioni, ordini, artefatti, fili della settimana e banco resta sul telefono e si vede subito all'apertura, con l'avviso «Senza rete · copia delle HH:MM». Al ritorno della rete si ricarica da solo. La salute non entra mai nella copia.
- **Blocco con codice (D2)**: 6 cifre, PBKDF2-SHA256 (210 000 giri) con sale casuale, solo su questo telefono. Si richiude dopo 2 minuti in background; dopo 5 errori l'attesa cresce. «Codice dimenticato» funziona solo dopo 15 minuti. Mentre è bloccata, la sala non disegna e non scarica nulla.
- **Ascolta il briefing (AirPods)**: pulsante in Oggi e a voce «leggimi il briefing». Legge decisioni, fili, radar, uscite e banco, mai la salute.
- **Pulizia**: ESLint (no-undef, no-unused-vars, no-redeclare…) passa senza errori né avvisi. Tolto il codice morto: il vecchio volto e la vecchia posa, mai chiamati, e 12 variabili inutili. Corretto un ciclo di «Paper» che dichiarava una variabile senza usarla. Il campo di ricerca è a 16 px, così iOS non zooma quando lo tocchi.
- Prove: 50/50 (7 nuove).

## v23 — 16/12/2026 — ordini senza rete, mappa nel tempo
- **Ordini senza rete**: senza connessione, ordini, decisioni e idee del banco restano in coda sul telefono, nell'ordine in cui li scrivi. Partono da soli appena torna la rete (prima di ricaricare i dati, così niente si perde). Sullo stesso documento vale l'ultima scrittura. La Plancia mostra «Senza rete · N in attesa», l'ordine porta «Attende la rete». Gli ordini «subito» non avviano la Redazione finché sei offline. La salute non entra mai in coda.
- **Mappa nel tempo**: in «Fili» c'è un cursore sugli ultimi 7 giorni (dalla storia dei fili) e il pulsante «Ripercorri la settimana». I 10 temi restano fermi al loro posto e cambia solo quanto pesano. ↑ indica un tema nuovo o in crescita sul giorno prima, ↓ uno in calo.
- Prove: 52/52 (2 nuove). ESLint pulito.

## v24 — 16/12/2026 — opportunità EPO/EIC, salute in Oggi, armonia dell'interfaccia
- **Zephyr e brevetti**: la routine del venerdì cerca nei segnali della settimana le notizie EPO ed EIC. Se ce ne sono, almeno una proposta nasce da lì, con il campo `segnale` mostrato in app come «Opportunità EPO/EIC» e « · da EPO/EIC» nella notifica.
- **Salute in Oggi**: una riga privata con la tendenza della settimana su sonno, passi e battito a riposo (↑/↓ sulla settimana prima). Si nasconde con un tocco, il tocco sulla riga apre Salute. Non entra nella copia senza rete, non si legge a voce, non va agli agenti.
- **Interfaccia più armoniosa**:
  - «Fine» uguale in tutti i pannelli;
  - «Aggiorna» con lo stile dell'app;
  - mini-grafici della salute che partono dal primo giorno con dati, invece di restare schiacciati in un angolo;
  - le schede scorrevoli sfumano ai bordi e la scheda attiva resta sempre in vista;
  - transizione morbida tra le schede (View Transitions, rispetta «Riduci movimento»);
  - al massimo 3 azioni in vista per card, il resto sotto «•••».
- Prove: 53/53. ESLint pulito.
