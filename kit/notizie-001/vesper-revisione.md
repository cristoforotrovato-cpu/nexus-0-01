# Vesper, revisione visiva, Notizie #001 «Il conto» (passaggio 1 di 2)

Giudizio d'insieme: percorso dell'occhio coerente (Filo Ciano in basso che avanza, ciano razionato, #E6E6E6 su #121212 leggibile). La copertina mantiene la promessa: corridoio buio, scontrino al secondo sguardo. Tre slide (4, 5, 6) tradiscono il visivo dichiarato in slide.json e tornano a essere testo con decorazione. Il marchio Nexus è escluso dalla revisione, come da consegna.

## Bloccanti

1. **Slide 1, header sovrapposto.** «NOTIZIE #001 · COPERTINA» (a sinistra) e «NEXUS 0.01 · 1/7» (a destra) risultano stampati due volte con un piccolo scarto, quindi illeggibili (zona x 90–510 e 705–990, y ~117). Le slide 2–7 non hanno il difetto. Correzione: disegnare l'header una sola volta, con la stessa baseline y=116 delle altre slide. Verificare in build.py che il livello header non sia composto due volte sulla copertina (ad esempio il passaggio dell'animazione che ridisegna il frame con un offset). Rigenerare solo la slide 1.

2. **Slide 4, manca il visivo.** slide.json prevede una catena di quattro anelli (investitori, capannoni, aziende, utenti) con una freccia di denaro, e l'anello dei capannoni più luminoso. La PNG è una lista di quattro righe con puntini ciano tutti uguali: nessun oggetto più luminoso del testo, nessun percorso dell'occhio (§8, §8.5). Correzione: anelli Ø 72 px, centri x=190, 420, 650, 880 a y=330, collegati da una linea ciano 3 px con punta di freccia. L'anello «capannoni» pieno ciano #00BFFF e Ø 96, gli altri con solo contorno #5A6572. Sotto ogni anello, un'etichetta mono di una parola (PAGA, GUADAGNA, DECIDE, RISCHIA). Le quattro frasi scendono in corpo 34 px nella metà inferiore (y 560–1000), senza puntini. Usare un solo ciano pieno per slide.

3. **Slide 5, due tasselli vuoti.** I quadrati «MISURA» e «IPOTESI» (x 90–371 e 400–681, y 472–733) sono grigi pieni e senza contenuto. Letti accanto al tassello tratteggiato, dicono «vuoto» tre volte e il non-so perde forza. Correzione: MISURA riempito con la barra piena della slide 3 (grigio #7A8087, altezza 60 px, centrata nel tassello). IPOTESI con la stessa barra a tratteggio sottile in #5A6572. Il tassello NON-SO resta l'unico vuoto, con il ? ciano. Così «il vuoto è il messaggio» regge. Opzionale: alzare il blocco di 60 px per ridurre il vuoto y 900–1230.

## Facoltativi

4. **Slide 6, tre icone identiche.** Sono tre lenti uguali (x 100–205, y ~425, 635, 845), mentre slide.json prevede perimetro, calendario e moneta. Correzione: tre glifi diversi, stessa linea ciano 4 px, stesso ingombro 105 px. Perimetro: quadrato tratteggiato. Calendario: rettangolo con due tacche in alto. Moneta: cerchio con barra. Togliere «1. 2. 3.» dal testo solo se i glifi portano il numero, altrimenti tenerlo. Il testo non si tocca.

5. **Slide 7, striscia CANALE APERTO.** Il trattino lungo è attaccato all'etichetta («CANALE APERTO—», x ~322–345) e la baseline è y=117, mentre le altre slide stanno a 116. Correzione: spazio di 14 px prima del trattino, baseline y=116, colore del trattino #5A6572 invece del grigio chiaro. Il prompt ciano con cursore a blocco funziona e non si tocca.

6. **Slide 7, firma troppo piccola.** I crediti (y 1045–1150) sono in mono ~18 px, al limite della leggibilità su telefono. Correzione: portarli a 21 px con interlinea 30 px, spostando il blocco da y~1045 a y~1000. Il vuoto sopra il prompt (y 140–460) assorbe lo spostamento. Il testo non cambia, quindi non va segnalato a Filo.

7. **Slide 2, vuoto in basso.** Il testo termina a y~1000 e fino a 1230 non c'è nulla, mentre il visivo in alto è già forte. Correzione: alzare di 40 px il blocco testo (rule a y=610, corpo da y=680). Non aggiungere elementi.

8. **Slide 1, titolo.** «paga?» resta da solo sulla seconda riga (y~1085). Alla seconda passata si può restringere il titolo a 76 px, con a capo dopo «miliardi.», così «Chi li paga?» sta insieme. Senza modificare il testo. La dimensione dello scontrino (47×75 px, x 905–952, y 610–685) è giusta: non ingrandirlo, il dettaglio deve restare al secondo sguardo.

## Note
- Slide 3 coerente con il manuale: 95% corrisponde al rapporto 2.746/2.887, la barra AI (857 px su 901) è tratteggiata perché prevista, la fonte è dichiarata. Nessun intervento.
- slide.json ha 8 voci (la FIRMA separata), le PNG sono 7 con la firma compatta nella 7, come previsto da §6.3. Va bene, ma i colophon restano in slide 7: confermare con Filo.
- Seconda passata (ultima): solo punti 1, 2 e 3 se vengono accettati. Il resto è abbandono consapevole, non lavoro mancante.
