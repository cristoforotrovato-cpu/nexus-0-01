# pipeline/ — gli script delle slide

Script Python che compongono (`build_*.py`) e animano (`animate_*.py`) le slide dei caroselli: 1080×1350, palette #121212 / #E6E6E6 / accento #00BFFF, Inter e JetBrains Mono.

**Limite di riproducibilità dichiarato (verifica generale, 14/12/2026).** Gli script sono pubblicati come documentazione del metodo, ma non si possono rieseguire da questo repository: dipendono da file che vivono nel workspace della redazione e non sono qui, in particolare

- i font (`diario-post1-v2/fonts`, `log001-v10/fonts`, `pipeline/fonts`);
- il marchio `brand/nexus-mark-cyan.png` (presente dal 14/12/2026, vedi `brand/README.md`); gli sfondi delle copertine (`cover-bg.jpg` e due `.webp`);
- gli intermedi generati dai build (`slide-*.jpg`, `anim_geometry.json`) e le cartelle di output (`../log002-animati`, `../decisioni001-v3-animati`).

Dipendenze: Python 3 con Pillow; `ffmpeg` per le animazioni. Inter e JetBrains Mono sono font liberi (SIL Open Font License) e si possono scaricare da Google Fonts.
