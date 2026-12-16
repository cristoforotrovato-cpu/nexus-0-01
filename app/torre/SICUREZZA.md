# Watchtower, la stanza invisibile — sicurezza e riservatezza

*16/12/2026 (v17.1). Cosa c'è già, cosa manca e dove finisce il lecito.*

## Già fatto
- **Invisibile ai motori**: `noindex, nofollow, noarchive`; nessun link uscente porta con sé l'indirizzo dell'app (`no-referrer`, `noreferrer`).
- **Nessuna traccia in rete**: zero richieste a server esterni, zero CDN, zero analisi d'uso; verificato dai test a ogni push.
- **Dati privati**: database dell'app leggibile e scrivibile solo dal proprietario; l'artifact è privato.
- **Cassaforte** (menu ⋯): backup di tutto il database cifrato sul telefono (AES-GCM 256, chiave da PBKDF2-SHA256 con 310 000 giri). La frase segreta non viene salvata né inviata: senza di lei il file è illeggibile per chiunque, Claude compreso. Ripristino dallo stesso menu.
- **Permessi minimi**: l'app può solo avviare la Redazione (`fire_trigger`), non creare o cancellare attività; nessun accesso a posta, file o account.
- **Difese nel codice**: testi esterni scritti solo come testo, link solo `https://`, politica minima di sicurezza nella pagina, ordini a elenco chiuso e limitati.

## Il punto debole vero: il repo pubblico
`cristoforotrovato-cpu/nexus-0-01` è pubblico: chiunque vede codice, diario, ricerche, struttura della redazione e orari delle attività. Tre strade, da decidere:
1. **Repo privato** (gratuito su GitHub): massima riservatezza. Va cambiato il widget, che oggi legge il briefing dall'indirizzo pubblico del repo.
2. **Due repo**: uno privato (app, redazione, ordini, diario) e uno pubblico solo con ciò che serve al portfolio (paper e caroselli approvati).
3. Lasciarlo pubblico e accettare che la struttura sia visibile.
Consiglio la 2: la Watchtower diventa invisibile e il portfolio resta in vetrina.

## Altri passi da fare da GitHub (tuoi)
Passkey o 2FA sull'account, «Keep my email private», secret scanning e push protection, regole sul branch main, cancellazione del vecchio tag `verifica-rcd-v1.0`.

## Osservare, sì: entro questi confini
La Watchtower osserva **fonti ufficiali e pubbliche** (istituzioni, agenzie, dati aperti) e i **segnali aggregati**. Non profila persone, non raccoglie dati di privati, non entra in account o sistemi altrui, non aggira protezioni o termini d'uso: sarebbe illecito (GDPR, codice penale sull'accesso abusivo) e contrario al manifesto Nexus. Dentro questi confini può guardare lontano quanto vuoi, sotto la tua direzione.
