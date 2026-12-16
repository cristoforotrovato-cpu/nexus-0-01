# Librerie incluse nell'app

L'app non scarica più codice da CDN esterni: tutto quello che esegue sta qui, con versione e impronta fissate.

| File | Libreria | Versione | Licenza | SHA-256 |
|---|---|---|---|---|
| three.module.min.js | three.js | 0.169.0 | MIT (LICENSE-three.txt) | f7cee3c7533449a1505cc12cb5128b89e3d4fd3d7ea62b05f9f5464a217472ee |
| addons/ | three.js, effetti di post-produzione (EffectComposer, RenderPass, UnrealBloomPass, OutputPass e dipendenze) | 0.169.0 | MIT | — |
| satellite.min.js | satellite.js | 5.0.0 | MIT | 272c249d24483d4afaa5ca267661e92f20effa6c4fd1c1bb6a73adcdf051ca3a |

Origine: pacchetti ufficiali npm (`npm pack three@0.169.0 satellite.js@5.0.0`). Per aggiornarle: scaricare la nuova versione da npm, sostituire i file, aggiornare la tabella e rifare la prova completa dell'app.

## Caratteri (v16.2)
`fonts/`: Inter 5.3.2 (400, 600, 700) e JetBrains Mono 5.3.1 (400, 600), sottoinsieme latino, da npm `@fontsource/inter` e `@fontsource/jetbrains-mono`. Licenza SIL Open Font License 1.1 (`fonts/LICENSE-*.txt`). Sono i due caratteri del Template Base Nexus (C2): Inter per i testi, JetBrains Mono per etichette e intestazioni.
