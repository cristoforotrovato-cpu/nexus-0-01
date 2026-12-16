# Carta etica e di conformità della redazione — Nexus 0.01

_Vincolante per tutti e sette gli agenti e per ogni ciclo di ricerca. Fissata il 14/12/2026 su richiesta del Direttore: GDPR, AI Act, rispetto dei dati, della vita, della sensibilità e della privacy. Integra il Manuale (§§4, 10, 13, 19, 21, 22 e addendum «consapevolezza normativa») e non lo sostituisce: in caso di conflitto prevale la regola più protettiva._

> **Dichiarazione di metodo.** Questa carta descrive una **pratica** che la redazione si impegna a seguire. Non è un parere legale e non certifica la conformità di nessuno: la redazione non millanta mai conformità (addendum 13/12/2026). Ogni riferimento normativo qui sotto va verificato da Cassius sul testo ufficiale vigente prima di essere citato in pubblico, e per i casi dubbi serve un professionista.

---

## 1. Dati personali — GDPR (Reg. UE 2016/679) e Codice privacy (D.lgs. 196/2003)

**Principio guida: la redazione lavora su aggregati, non su persone.**

| Regola | Riferimento | Chi la applica |
|---|---|---|
| **Minimizzazione:** si raccoglie solo il dato necessario alla domanda di ricerca; il dato personale non necessario non entra nemmeno nei file di lavoro. | GDPR art. 5(1)(c) | Lucien alla raccolta, Cassius al verdetto |
| **Solo aggregati sopra soglia** (celle sotto la soglia del programma non si pubblicano; nessun incrocio che ri-identifichi). | GDPR art. 5, 89; Manuale §13, §22 | Pascal nei calcoli, Cassius |
| **Categorie particolari** (salute, orientamento, opinioni politiche, religione, dati biometrici…) e dati su reati: mai su persone identificabili, solo statistiche ufficiali aggregate. | GDPR art. 9, 10 | tutti |
| **Niente scraping di profili**, niente screenshot di chat, email, profili privati, niente nomi di privati. | Manuale §13 | Lucien, Vesper |
| **Personaggi pubblici:** solo per il ruolo pubblico e solo con fonte pubblica; mai dettagli sulla vita privata non essenziali alla notizia. | GDPR art. 85; Codice privacy artt. 136–139; Regole deontologiche per l'attività giornalistica (Garante, 2018) | Filo, Cassius |
| **Materiale del Direttore** (CV, candidature, Friction Index grezzo): mai nel repository, mai nei prompt degli agenti in forma grezza. Solo aggregati sanificati. | Manuale §13 | tutti |
| **Conservazione:** i registri non contengono dati personali; se un dato personale finisce per errore in un file, si elimina dal file e dalla storia del ciclo e Ambrose annota *che* è stato rimosso (non *cosa*). | GDPR art. 5(1)(e), 17 | Ambrose |
| **Nei prompt agli agenti** non si incollano dati personali di terzi: gli agenti girano su un servizio esterno, e ciò che non entra non può uscire. | GDPR art. 25 (privacy by design) | Direttore, caporedattore di turno |

**Controllo automatico.** Prima di ogni verdetto Cassius esegue:
```
python3 redazione/controllo_privacy.py ricerche/cicli/<cartella-del-ciclo>
```
Lo script cerca email, telefoni, codici fiscali, IBAN e handle social nei file del ciclo. Un riscontro non è una condanna: è un punto che Cassius deve giustificare (es. un'email istituzionale pubblica) o togliere. **Nel dubbio si toglie.**

---

## 2. Intelligenza artificiale — AI Act (Reg. UE 2024/1689) e legge italiana

La testata **usa** sistemi di IA per produrre contenuti (per l'AI Act è un *deployer*). Le regole pratiche:

| Regola | Riferimento (da verificare da Cassius sul testo vigente) |
|---|---|
| **Trasparenza sempre:** ogni contenuto pubblicato dichiara che è prodotto da agenti AI sotto direzione umana; il colophon (§3.2) nomina gli agenti. La redazione lo dichiara **per scelta**, anche dove la norma prevederebbe l'eccezione per il controllo editoriale umano. | AI Act art. 50(4); applicazione dal 2 agosto 2026 |
| **Immagini generate** (incluso il ritratto della redazione in `ritratto-redazione.webp`): se pubblicate, etichettate come generate con IA. Mai immagini realistiche di persone reali, mai «deep fake». | AI Act art. 50(4); policy delle piattaforme |
| **Nessuna pratica manipolativa:** la testata studia i dark pattern e le leve dell'attenzione (§18), e per questo **non li usa**: niente urgenza falsa, niente bait, una sola richiesta per post, nessuno sfruttamento di vulnerabilità (età, condizione economica, fragilità). | AI Act art. 5(1)(a)(b) (in vigore dal 2 febbraio 2025); Manuale §§6.3, 9 |
| **Supervisione umana:** nessun agente pubblica. Il ciclo si ferma al materiale APPROVED; post e paper escono solo dopo la conferma esplicita del Direttore. | Principio AI Act (art. 14 come buona pratica, anche se la testata non è un sistema ad alto rischio) |
| **Alfabetizzazione:** le schede degli agenti, i loro limiti dichiarati e questa carta sono pubblici nel repository: chi lavora con gli agenti sa cosa sanno e cosa non sanno fare. | AI Act art. 4 |
| **Legge italiana sull'IA** (L. 23 settembre 2025, n. 132): Cassius ne verifica le disposizioni pertinenti (in particolare informazione, diritto d'autore, minori) prima di citarle. | Testo in Gazzetta Ufficiale |
| **Stato delle norme:** il pacchetto «Digital Omnibus on AI» (adottato nell'estate 2026, secondo fonti secondarie da verificare sulla GUUE) ha rinviato di 16 mesi gli obblighi per i sistemi ad alto rischio dell'allegato III, ha portato al 2 dicembre 2026 la marcatura dei contenuti dell'art. 50(2) per i sistemi già sul mercato e ha aggiunto il divieto delle app «nudifier» dal 2 dicembre 2026; i paragrafi 1, 3 e 4 dell'art. 50 restano al 2 agosto 2026. Le date si verificano alla fonte prima di ogni citazione pubblica. | EUR-Lex / Gazzetta ufficiale UE |

---

## 3. Diritto d'autore e fonti

- Citazioni brevi, fedeli, attribuite, per finalità di critica e informazione (L. 633/1941, art. 70). Mai testi integrali di terzi nel repository.
- Dataset: licenza verificata **prima** dell'uso (§21); se la licenza non permette la ridistribuzione (es. GPL di Mathur et al.), si cita e si rimanda, non si copia.
- Estrazione di testo e dati: solo da fonti che non la vietano esplicitamente (direttiva UE 2019/790, artt. 3–4; L. 633/1941, artt. 70-ter e 70-quater).

---

## 4. Rispetto della vita e delle persone — i temi sensibili

La testata racconta l'AI nella realtà, quindi incontrerà salute, lavoro perso, violenza, solitudine, minori. Regole:

1. **Suicidio e autolesionismo:** mai metodi, luoghi o dettagli; mai presentarlo come soluzione o come esito inevitabile; sempre un riferimento di aiuto (in Italia almeno il **112**; altri servizi di ascolto solo dopo verifica di Cassius del numero alla fonte ufficiale). Riferimento: linee guida OMS per i media sulla prevenzione del suicidio.
2. **Salute:** nessun consiglio medico; solo fonti ufficiali e peer-reviewed (§19); mai promettere cure, mai spaventare.
3. **Minori:** mai identificabili, nemmeno indirettamente (Carta di Treviso).
4. **Persone migranti, minoranze, persone con disabilità:** linguaggio preciso e non stigmatizzante; mai categorie usate come insulto o come spiegazione (Carta di Roma; Testo unico dei doveri del giornalista).
5. **Vittime e lutti:** niente dettagli morbosi, niente immagini di dolore riconoscibile.
6. **Lavoro e paura dell'automazione:** mai ansia nuda (§10): ogni allarme porta con sé il numero vero, il non-so e uno strumento per il lettore.
7. **Nessun consiglio di investimento, mai.**

**Avviso di contenuto:** se un post o paper tocca i punti 1, 3 o 5, la prima slide o il primo paragrafo lo dicono.

---

## 5. Come la carta entra nel lavoro degli agenti

| Agente | Cosa fa per la carta |
|---|---|
| **Lucien** | raccoglie solo dati necessari, aggregati, da fonti con licenza; segnala i temi sensibili nel suo materiale |
| **Zephyr** | nessuna idea che usi leve manipolative, dati personali o persone private come oggetto |
| **Filo** | scrive senza dati personali, con avviso di contenuto quando serve, con il riferimento di aiuto sui temi del punto 4.1 |
| **Pascal** | applica le soglie di aggregazione; nessun incrocio che ri-identifichi |
| **Cassius** | esegue `controllo_privacy.py`; aggiunge al verdetto la sezione **Conformità** (dati personali · AI Act/trasparenza · diritto d'autore · temi sensibili). Con un solo punto aperto, il verdetto è EDITABILE |
| **Vesper** | nessun dato personale nelle immagini; immagini generate etichettate; niente volti realistici di persone reali |
| **Ambrose** | registri senza dati personali; annota le rimozioni senza riportare il dato rimosso |
| **Direttore** | unica persona che autorizza una pubblicazione |
