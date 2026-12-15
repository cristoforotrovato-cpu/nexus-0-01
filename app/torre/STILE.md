# Watchtower 3D — salto di stile

*15/12/2026. Il riferimento è il **livello di cura** di un gioco come Wuthering Waves, non i suoi personaggi né i suoi asset, che non si copiano.*

## 1. Da cosa viene quel livello

Il look «anime 3D AAA» viene da cinque ingredienti. Ognuno ha un equivalente gratuito sul web.

| Ingrediente | Cosa fa | Sul web, gratis |
|---|---|---|
| **Toon shading** (cel shading) | luce a due o tre fasce nette invece del gradiente realistico; ombre colorate, non grigie | shader **MToon** di `pixiv/three-vrm` (MIT); `MeshToonMaterial` di three.js |
| **Contorni** | linea scura attorno alle sagome, di spessore variabile | MToon (contorno con lo «scafo invertito»); `OutlineEffect` di three.js |
| **Rim light ed emissivi** | un bordo di luce sulle silhouette, parti luminose | MToon (rim); `pmndrs/postprocessing` per il **bloom** (licenza Zlib) |
| **Post-produzione** | bloom, tone mapping, correzione colore, profondità di campo, anti-aliasing | `pmndrs/postprocessing` oppure gli `addons` di three.js (UnrealBloomPass, OutputPass) |
| **Modelli e animazioni d'autore** | proporzioni, capelli e vesti che si muovono, espressioni | **VRoid Studio** (gratuito, esporta VRM); animazioni Mixamo o VRMA; molle dei capelli già in three-vrm |

Riferimento tecnico, per studiare la tecnica e non per usarlo direttamente: `ColinLeung-NiloCat/UnityURPToonLitShaderExample` (MIT, Unity). È l'esempio aperto più citato di shading «stile gacha anime», con fasce di luce, ombra del viso e contorni.

Licenze controllate il 15/12/2026, con data dell'ultimo commit:
- three-vrm: MIT, 11/12/2026;
- postprocessing: Zlib, 01/11/2026;
- three.js: MIT, 15/12/2026;
- NiloCat: MIT, 02/07/2026.

## 2. Il limite da dire subito

Un gioco così ha centinaia di artisti e un motore nativo. Nel browser dell'iPhone possiamo arrivare a uno **stile anime curato**: toon shading, contorni, bloom, luce da set, ambienti leggeri. **Il vero salto però non viene dal codice, viene dai modelli.**

- Gli avatar procedurali, cioè fatti da forme generate dal codice, si possono rendere eleganti, «robot-schermo» in stile anime, ma non arriveranno mai a un personaggio modellato.
- Con **VRoid Studio** si creano personaggi anime completi in poche ore ciascuno, senza saper modellare. three-vrm li anima già: respiro, sguardo, sbattere d'occhi, capelli con fisica, espressioni.
- I sette hanno la testa-schermo. In VRoid si può fare un corpo anime con il volto sostituito da un visore-schermo, oppure un volto umano stilizzato con lo schermo come accessorio. **La decisione è tua, perché cambia l'identità degli agenti.**

## 3. Piano di miglioramento

| Passo | Cosa | Chi |
|---|---|---|
| **S1 · Luce e materiali** | toon shading a fasce, contorni, rim ciano, bloom sugli schermi, tone mapping ACES, luce da set (key, fill, controluce), pavimento riflettente finto | codice |
| **S2 · Ambiente** | ufficio-osservatorio: vetrate con skyline notturno, ologrammi, polvere di luce, nebbia volumetrica finta | codice |
| **S3 · Animazione** | curve di easing, anticipazione e overshoot nei gesti, pesi d'inerzia, transizioni morbide fra stati, cambio d'inquadratura quando parla | codice |
| **S4 · Personaggi** | sette modelli VRM (VRoid) caricati con three-vrm e MToon; gli idle passano allo scheletro VRM | **tu** crei i modelli, io li integro |
| **S5 · Prestazioni** | qualità adattiva (alta, media, bassa) secondo i fps, texture compresse, pausa fuori vista | codice |

I passi S1–S3 si possono fare subito, senza asset. Il passo S4 è quello che porta davvero verso il riferimento.

## 4. Miglioramento continuo

Ogni sessione di miglioramento fa un solo passo piccolo:

1. **Legge** questo file e il registro `app/torre/DIARIO.md`.
2. **Sceglie** la voce successiva del piano.
3. **Implementa** sulla pagina di prova.
4. **Si guarda:** screenshot su iPhone simulato, fps, nessun errore.
5. **Valuta** con una scheda fissa da 1 a 5 su sei criteri: forma, luce, materiali, movimento, carattere, prestazioni.
6. **Pubblica** solo se il punteggio sale e i fps restano ≥ 30. Altrimenti annota e non pubblica.
7. **Scrive** in `DIARIO.md` cosa ha fatto, il punteggio e la prossima mossa.

Il Direttore vede il diario e la pagina; può fermare, correggere la rotta o bocciare una modifica in qualsiasi momento.

## 5. Riferimento visivo del Direttore (15/12/2026)

L'immagine condivisa è un'illustrazione promozionale di Wuthering Waves (© Kuro Games). Nel progetto non entra: niente copie, ricalchi, personaggi o elementi riconoscibili. Ne prendiamo solo i **principi**, da tradurre nel linguaggio Nexus.

| Principio | Come lo vediamo | Traduzione Nexus (in 3D, sulla Watchtower) |
|---|---|---|
| Palette a tre ruoli | viola-indaco dominante, bianco e argento per i materiali, giallo come unico accento | blu notte dominante, ciano per luci e interfacce, **un solo accento per agente** (giallo per Zephyr, rosa per Vesper…) |
| Materiali a contrasto | tessuto opaco nero accanto a metallo bianco lucido e plastica satinata | corpo opaco scuro, inserti bianco-argento con riflesso netto, schermo emissivo |
| Interfaccia diegetica | ologrammi, cerchi di mira, punto rosso REC, testo tecnico sovrapposto alla scena | HUD dentro la scena: anelli olografici, ticker, cornici di inquadratura (Vesper), radar (Lucien) |
| Motivo legato al ruolo | la pellicola cinematografica avvolge tutto il quadro | ogni agente ha un motivo proprio che esce dallo schermo nello spazio: pagine (Ambrose), grafici (Pascal), scintille (Zephyr) |
| Effetti di lente | aberrazione cromatica sui bordi, bagliore, riflessi iridescenti | aberrazione cromatica leggera ai bordi, bloom selettivo, un velo iridescente sugli ologrammi |
| Composizione | diagonali forti, primo piano molto vicino, profondità a strati | inquadrature in diagonale quando l'agente parla, primo piano sulla testa-schermo, sfondo in tre piani |

**Attenzione:** quella è un'illustrazione 2D dipinta a mano. Il 3D in tempo reale del gioco è più semplice: cel shading, contorni, bloom. In 3D puntiamo a quei principi, non a uguagliare la splash art.

Prossimi passi derivati, da inserire nel piano S1–S3:
- un passaggio di aberrazione cromatica e vignetta;
- inserti bianco-argento sugli avatar;
- un anello olografico attorno a chi sta lavorando;
- un'inquadratura in diagonale durante la chat.
