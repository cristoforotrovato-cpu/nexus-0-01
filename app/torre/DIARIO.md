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
