# Predisposizione per uno store — stato strutturale

*16/12/2026. Verifica tecnica e documentale, non consulenza legale. Prima di un deposito o di una pubblicazione serve un professionista (consulente in proprietà industriale per brevetti e marchi, legale per privacy e contratti).*

## Dov'è oggi l'app
La Watchtower è una pagina web che gira dentro Claude (artifact). Usa i servizi della piattaforma tramite un solo punto di accesso nel codice, `use(nome)`: `db` (dati), `tts` (voce), `sample` (risposte degli agenti), `dictation` (dettatura), `mcp` (avvio della Redazione). Per uscire da Claude basta sostituire quel punto con un livello proprio. Il resto dell'app (3D, pannelli, voce, ordini) è già indipendente.

## Cosa serve per l'App Store (e cosa costa)
| Requisito | Stato | Nota |
|---|---|---|
| Contenitore nativo (WKWebView, es. Capacitor) | da fare | codice gratuito |
| Account Apple Developer | da fare | **99 USD l'anno**: è l'unico costo inevitabile, contro la regola «sempre gratuito» |
| Backend proprio al posto di `use()` (dati, voce, modello AI) | da fare | il modello AI ha un costo per uso fuori da Claude |
| Funzioni non solo «sito impacchettato» (linea guida 4.2) | in buona parte | 3D, voce, ordini, widget, notifiche |
| Informativa privacy e «privacy nutrition label» | bozza: `PRIVACY.md` | |
| Privacy manifest (`PrivacyInfo.xcprivacy`) | da fare con il contenitore | |
| Trasparenza IA (AI Act art. 50, linee guida Apple sui contenuti generati) | fatto in app e nei post | volti e testi dichiarati come IA |
| Accessibilità (VoiceOver, contrasto, riduzione del movimento) | in buona parte | etichette ARIA, `prefers-reduced-motion` |
| Licenze di terze parti incluse | fatto: `NOTICE.md` | |
| Nessun segreto nel codice, nessuna richiesta esterna non dichiarata | fatto | verificato dai test automatici a ogni push |

## Proprietà intellettuale (struttura)
- **Codice dell'app**: scritto per Nexus, nessuna parte copiata da altri prodotti. Le librerie hanno licenze permissive (MIT, OFL) compatibili con un uso commerciale e chiuso: vedi `NOTICE.md`.
- **Personaggi e ritratti**: originali del progetto, generati con IA su direzione del Direttore. Va notato che in UE e negli USA le immagini generate interamente da IA hanno una tutela d'autore incerta. La protezione più solida passa da **marchio** (nome «Nexus 0.01», logo) e dal contributo creativo umano documentato (direzione, scelte, ritocchi: il `DIARIO.md` ne è la traccia datata).
- **Brevetti**: il software «in quanto tale» non è brevettabile in Europa; lo è solo un'invenzione con effetto tecnico. Gli elementi più originali da valutare con un consulente sono la catena agenti-ordini-verifica con approvazione umana obbligatoria e la pipeline ritratti → ologrammi in rilievo con espressioni innestate. **Prima di pubblicare dettagli tecnici nuovi** (il repo è pubblico) conviene parlarne con il consulente: una divulgazione può impedire un brevetto successivo.
- **Marchio**: verificare la disponibilità di «Nexus 0.01» (EUIPO, UIBM) prima di investirci: «Nexus» da solo è molto usato.
- **Dati**: NASA (pubblico dominio), catalogo stellare HYG (licenza CC BY-SA: obbliga a citare e a condividere allo stesso modo il file derivato `terra/stelle.json`), orbite CelesTrak.

## Sicurezza (v17)
- Nessuna libreria da CDN: tutto incluso, con impronte SHA-256 (`prova/lib/README.md`).
- Testi da dati, agenti e connettori scritti solo come testo, mai come HTML; link aperti solo se `https://`.
- Politica di sicurezza minima nella pagina: niente plugin, niente cambio di base degli indirizzi, niente invio di moduli.
- Permesso `mcp` ristretto a un solo strumento (`fire_trigger`) di un solo connettore: l'app può avviare la Redazione, non creare, cambiare o cancellare attività.
- Ordini limitati per lunghezza, agenti e compiti a elenco chiuso, un avvio al minuto.
- Database privato (lettura e scrittura solo del proprietario).
- Test automatici a ogni push: scena, pannelli, voce, ordini, nessun errore, nessuna richiesta esterna; controllo dei segreti e Dependabot sul repo privato; CodeQL sulla vetrina pubblica (scelta del Direttore: solo strumenti gratuiti, e sui repo privati personali CodeQL non lo è).
