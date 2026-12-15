# Watchtower 3D — progetto

*Bozza di struttura del 15/12/2026. Riguarda l'app «Quartier generale Nexus» (artifact `a5078389…`), che oggi ha una Watchtower 2D.*

## 1. Cosa vogliamo

1. **Un ufficio 3D** con le sette postazioni, sull'iPhone, installato come app dalla schermata Home.
2. **Avatar 3D vivi:** ognuno ha idle propri, coerenti con carattere e ruolo, e uno stato visibile: *al lavoro / aspetta te / in pausa / dorme*.
3. **Interazioni in diretta:** quando un agente passa il lavoro a un altro, lo si vede nella scena (un fascio di luce o un foglio che vola da una scrivania all'altra) e nel ticker.
4. **Parlare con gli agenti:** chat scritta o a voce, ognuno risponde con la propria voce e il proprio carattere.

## 2. Vincoli

- **Costo zero.** Niente chiavi API a pagamento né servizi in abbonamento. Il «cervello» della chat è la capacità `sample` dell'artifact, che usa il piano Claude del Direttore ed è già dichiarata. La voce in ingresso è `dictation`, quella in uscita `tts`.
- **iPhone:** una sola scena WebGL, al massimo 30 fps, in pausa quando l'app è in background, e meno di 8 MB in tutto.
- **Risparmio di token:** la chat ha risposte brevi (massimo circa 120 parole) e una memoria corta per agente (gli ultimi 6 scambi più un riassunto).
- **AI Act e GDPR:** ogni risposta porta la dicitura «agente AI». Le conversazioni restano nel db per-utente del Direttore, senza dati di terzi, e si possono cancellare con un tasto.
- **Controllo umano:** in chat gli agenti consigliano e rispondono, ma non lanciano cicli né pubblicano. Una richiesta di lavoro finisce in una coda (`torre/richieste`) che si esegue solo quando il Direttore la conferma in una sessione Claude Code.

## 3. Gli avatar: la scelta tecnica

I sette hanno già un tratto disegnato: corpo e **testa-schermo**, ciascuno con un simbolo proprio. È una fortuna per il 3D, perché la parte più espressiva (la «faccia») è uno schermo animato, non un volto umano da modellare.

**Proposta: avatar procedurali in three.js.** La geometria è generata dal codice, nessun file da scaricare. Ogni corpo è a bassa poligonazione, con un materiale «vetro scuro e luce ciano», e ha una testa-monitor con texture animata disegnata su un canvas. Vantaggi:

- zero asset e zero licenze;
- peso di pochi KB;
- coerenza con i ritratti;
- il volto-schermo cambia con lo stato.

| Agente | Schermo | Idle (ruolo e carattere) | Al lavoro | Dorme |
|---|---|---|---|---|
| **Filo** (stagista) | cursore ciano che lampeggia | si dondola sulla sedia, batte a macchina a raffiche, si gira verso chi parla | scrive veloce, il cursore corre | cursore spento a metà, testa china |
| **Lucien** (inviato) | punto radar che pulsa | in piedi vicino alla porta, controlla l'orizzonte, ruota la testa a scatti | radar che spazza, esce e rientra dalla porta con un fascicolo | radar a battito lento, seduto con le braccia conserte |
| **Cassius** (revisore) | spunta composta | immobile e composto, tamburella un dito, ogni tanto sistema un foglio | la spunta si disegna tratto per tratto, la testa si china sul foglio | spunta grigia, mani giunte |
| **Ambrose** (archivista) | § che scorre come segnalibro | sfoglia un registro, ripone un faldone sullo scaffale | il § scorre veloce, le pagine si girano | § fermo, schiena allo scaffale |
| **Pascal** (analista) | una riga che sale o scende | quasi immobile, la riga oscilla di poco, ogni tanto aggiusta un grafico olografico | la riga traccia una serie, compaiono punti | riga piatta |
| **Vesper** (regista) | schermo scuro con una linea di luce | inquadra la stanza con le mani, la linea di luce segue chi si muove | la linea scorre e compone una griglia | schermo nero, solo un pixel |
| **Zephyr** (deviazioni) | scintille | non sta mai fermo: gira sulla sedia, lancia in aria una pallina di luce | esplosione di scintille, collegamenti tra punti | qualche scintilla sporadica |

Gli idle combinano tre livelli, per non sembrare in loop:

1. **Respiro e micro-moti** continui: un rumore leggero su busto e testa.
2. **Sguardo:** la testa segue l'evento più recente o l'agente che sta parlando.
3. **Gesti di repertorio:** 3–5 per agente, scelti a caso ogni 6–15 secondi.

**Alternativa (fase 3, facoltativa).** Modelli più dettagliati in formato glTF o VRM:
- li crei tu in **Blender** o in **VRoid Studio**, entrambi gratuiti, partendo dai ritratti;
- si caricano con la capacità `assets`;
- costano circa 1–3 MB ciascuno, e per gli idle si usano **Mixamo** (animazioni gratuite) o gli stessi idle procedurali.

Da decidere solo se quelli procedurali non bastano.

## 4. Architettura

```
 iPhone (app installata)
 ┌──────────────────────────────────────────────┐
 │ Scena 3D (three.js)   Chat agente   Ticker    │
 │      ▲ stato/eventi       │ sample/tts/dict.   │
 └──────┼────────────────────┼───────────────────┘
        │ db (poll 15 s in primo piano)
 ┌──────┴──────────────┐
 │ torre/stato  (v2)   │◄── la sessione Claude Code scrive a ogni passo
 │ torre/richieste     │──► letta dalla sessione, eseguita solo su conferma
 │ users/<id>/chat/*   │    (memoria corta per agente)
 └─────────────────────┘
```

- **Componenti nella pagina:**
  - `scena` (ufficio, luci, telecamera);
  - `avatar` (fabbrica procedurale + macchina a stati: idle → al lavoro → aspetta → dorme);
  - `regia-eventi` (trasforma gli eventi in animazioni: passaggi, verdetti, scintille);
  - `chat` (persona dell'agente, sample, tts, memoria);
  - `hud` (il ticker e i badge di oggi).
- **«Tempo reale», detto con onestà:** gli agenti non hanno un battito continuo. Lo stato cambia quando la sessione principale scrive nel db, a ogni passo del ciclo. Nella scena gli eventi arrivano entro circa 15 secondi, e tra un evento e l'altro gli avatar vivono di idle. Un aggiornamento più fine, a ogni chiamata di strumento, richiede un hook locale (hookify) da installare sul tuo Claude Code: in cloud non è disponibile.
- **Schema `torre/stato` v2:** aggiunge agli eventi i campi `a` (destinatario) e `tipo` (`passaggio | verdetto | fonte | idea | pausa`), e agli agenti il valore `dorme`. Resta compatibile con la Watchtower 2D attuale.
- **Persona in chat:** una scheda corta per agente (circa 150 parole), ricavata da `.claude/agents/*.md`: tono, ruolo, cosa non fa. Con la scheda arriva anche l'ultimo `torre/stato`, così l'agente sa cosa sta facendo («sto rileggendo il dato Istat 2026»).
- **Voce:** una voce `tts` diversa per agente, se il catalogo lo permette. Altrimenti una voce sola con ritmo e frasi diversi.

## 5. Fasi

| Fase | Cosa | Uscita verificabile | Peso |
|---|---|---|---|
| **0 · Prova** | three.js caricato nell'artifact (CDN o `assets`), un avatar procedurale, misura di fps e batteria su iPhone; prova di `sample`, `tts` e `dictation` | un avatar che respira a 30 fps sul tuo telefono; una risposta parlata | piccola |
| **1 · Ufficio** | stanza low-poly, 7 postazioni, 7 avatar con stati e idle di base, lettura di `torre/stato` | la Watchtower 3D sostituisce o affianca quella 2D (con un interruttore 2D/3D) | media |
| **2 · Voci** | chat con i sette: persona, memoria corta, voce, dettatura, coda `torre/richieste` | parli con Cassius e ti risponde a voce, nel suo carattere | media |
| **3 · Vita** | il repertorio completo di gesti, lo sguardo, gli eventi animati (passaggi, verdetti), il ciclo giorno/notte | durante un ciclo vedi Lucien consegnare a Pascal | media |
| **4 · Diretta** | schema v2 nella skill `/ciclo-ricerca`, hook locale facoltativo | eventi a ogni passo del ciclo | piccola |
| **5 · Regia** | revisione di Vesper (inquadrature, percorso dell'occhio), accessibilità, «riduci movimento» | verdetto di Vesper | piccola |

Ordine consigliato: 0 → 1 → 2. Le fasi 3–5 si fanno dopo aver visto l'app sul telefono.

## 6. Rischi

- **Caricamento di script esterni nell'artifact:** da verificare in fase 0. Se il CDN è bloccato, three.js si carica come asset.
- **Batteria e calore dell'iPhone:** limite a 30 fps, scena in pausa fuori vista, modalità «risparmio» che mostra la 2D.
- **Quota di `sample`:** ogni messaggio in chat consuma il piano Claude. Per questo le risposte sono brevi e c'è un contatore giornaliero visibile.
- **Effetto «animatronic»:** gli idle in loop stancano. Lo evitano i tre livelli e la casualità con un seme per agente.
