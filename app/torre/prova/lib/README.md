# Librerie incluse nell'app

L'app non scarica più codice da CDN esterni: tutto quello che esegue sta qui, con versione e impronta fissate.

| File | Libreria | Versione | Licenza | SHA-256 |
|---|---|---|---|---|
| three.module.min.js | three.js | 0.169.0 | MIT (LICENSE-three.txt) | f7cee3c7533449a1505cc12cb5128b89e3d4fd3d7ea62b05f9f5464a217472ee |
| addons/ | three.js, effetti di post-produzione (EffectComposer, RenderPass, UnrealBloomPass, OutputPass e dipendenze) | 0.169.0 | MIT | — |
| satellite.min.js | satellite.js | 5.0.0 | MIT | 272c249d24483d4afaa5ca267661e92f20effa6c4fd1c1bb6a73adcdf051ca3a |

Origine: pacchetti ufficiali npm (`npm pack three@0.169.0 satellite.js@5.0.0`). Per aggiornarle: scaricare la nuova versione da npm, sostituire i file, aggiornare la tabella e rifare la prova completa dell'app.
