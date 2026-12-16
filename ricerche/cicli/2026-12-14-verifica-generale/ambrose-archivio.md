# Verifica generale — perimetro COERENZA DELL'ARCHIVIO (Ambrose)

Data: 14/12/2026. Modalità: sola registrazione, nessuna correzione (mandato del Direttore). Metodo: grep e letture mirate sul repository; esistenza dei link verificata con Glob. Il manuale §§ storici non è stato segnalato per i nomi di funzione (regola: il manuale conserva la storia).

Formato di ogni voce: problema · file e riga · precedente o norma violata.

---

## 1. Versioni, date, stati

1. **Notizie #001 — versione sbagliata nell'indice.** paper/README.md riporta «v2.0, 14/12/2026»; il frontespizio e il titolo dicono v2.1 (paper/notizie/001-il-conto.md:3, :9). · Norma: paper/README.md (tabella «Paper collegati ai post») deve riflettere il frontespizio; «ogni cambio porta la sua data».
2. **Decisioni #001 — versione sbagliata nell'indice.** paper/README.md:23 riporta «v1.0, 13/12/2026»; il frontespizio è v1.1 del 14/12 (paper/decisioni/001-ancoraggio.md:3, :9). · Stessa norma del punto 1.
3. **Stato datato non aggiornato.** README.md:28 «Stato al 13/12/2026» e paper/README.md (tabella programmi) non registrano le versioni del 14/12 (Notizie v2.1, Decisioni v1.1, addendum del Manuale 14/12). · Norma: la data dello stato deve seguire l'ultima modifica registrata.
4. **Registro delle ricerche: righe datate 13/12 con versioni del 14/12.** ricerche/registro-ricerche.md:9 cita «paper v2.1» e :10 «paper v1.1», entrambe con data 2026-12-13; le due versioni sono del 14/12 (paper/notizie/001-il-conto.md:9; paper/decisioni/001-ancoraggio.md:9). Non è stato annotato alcun cambio. · Norma: Ambrose, «si barra e si annota (con data) cosa è cambiato». Errore di registrazione dell'Archivista; non corretto per mandato.
5. **DOI di programma: «alla prima release» già avvenuta.** paper/banco-italia-ai/README.md:17, paper/misurato/README.md:8, paper/friction-index/README.md:8 dicono «— (alla prima release del repository, dopo l'attivazione Zenodo)». La release n. 1 è del 13/12 (paper/README.md:29; registro-unico.md BIA-REL-01). · Norma: stato coerente con BIA-REL-01 e con paper/README.md.
6. **Wording contraddittorio sul DOI di concetto.** paper/README.md:35 dice che il DOI di concetto «vive solo in questa pagina e nel README principale»; ma README.md (righe 33–36) non lo contiene, e paper/README.md:31 dice che non viene scritto finché non verificato. Il valore è coerente (non scritto ovunque: CITATION.cff:4–8, registro-unico.md BIA-REL-01); la frase no. · Norma: paper/README.md, «Come si cita».
7. **Stato della pre-registrazione rCD non allineato.** README.md:33 («pre-registrazione del test fuori campione, nel pacchetto») e .zenodo.json (riga 1, descrizione: «la pre-registrazione del test fuori campione… dichiarati prima dei dati») presentano la pre-registrazione come esistente. verifica-rcd/preregistrazione-rcd-fuori-campione.md:3 dice «pronto per il deposito su OSF… DOI del deposito: da inserire»; :153 «Stato: pronto per il deposito OSF». Nessun identificativo OSF nel repo. · Norma: README.md:36 («si depositano su OSF Registries: il timestamp di un terzo è la prova»); paper/README.md:14 («nessun deposito viene dichiarato prima che il registro lo confermi»). Rischio: la release n. 1 è stata pubblicata con una pre-registrazione non ancora depositata.
8. **Titolo del pacchetto rCD con numero di Collana incoerente da verificare.** verifica-rcd/README.md:1 «Nexus 6.00» e :6 «Collana Nexus (Vol. 6.00…)». La testata è Nexus 0.01 e il Manuale cita «Vol. 2.00» (manuale-redazione-nexus.md, §14). · Da verificare: se è un refuso di titolo, va segnalato a Cassius; se il Vol. 6.00 esiste, la citazione va confrontata con la fonte.
9. **README del pacchetto rCD senza versione, data o DOI.** verifica-rcd/README.md non riporta versione (verifica-rcd-v1.0), data di release né DOI; compaiono solo in CITATION.cff, .zenodo.json, paper/README.md. · Bassa priorità: il pacchetto è citato dal suo record Zenodo.
10. **Repository avanti rispetto alla release.** CITATION.cff:31–32 fissa version verifica-rcd-v1.0 / 2026-12-13; il repo contiene modifiche del 14/12 (Notizie v2.1, Decisioni v1.1, Manuale v1.3). · Informazione, non errore: CITATION.cff dichiara «da aggiornare a ogni release». Da decidere quando si fa la prossima release.

**Coerenti (verificato):** DOI 10.5281/zenodo.25163676, versione verifica-rcd-v1.0 e data 13/12/2026 coincidono in CITATION.cff:30–32, .zenodo.json, README.md:33, paper/README.md:29, registro-unico.md BIA-REL-01. Stato Banco Italia (bozza depositabile, firma del Direttore mancante, incroci non calcolati, errata a zero) coerente tra banco-italia-ai/README.md, registro-unico.md BIA-PRE-01/02 e BIA-CALC-01, preregistrazioni/2027-01-rifiuto-previsioni.md. Friction Index e MISURATO coerenti con paper/README.md salvo il punto 5.

---

## 2. Nomi (cast definitivo contro nomi di funzione)

11. **Intestazioni di sezione con nomi di funzione storici nei testi non storici.** schede-agenti.md:12 «## CHECK — il Revisore», :19 «## VAULT — l'Archivista», :27 «## SCOUT — l'Inviato», :34 «## LENS — il Regista (in attivazione)». · Norma: manuale §15 e addendum di allineamento (manuale-redazione-nexus.md:539): il cast definitivo è Cassius, Ambrose, Lucien, Vesper. L'allineamento è stato fatto solo nel Manuale, non nelle schede.
12. **Nomi di funzione usati come nomi nel corpo delle schede.** schede-agenti.md:25 «Vault compila il sunto…»; :31 «a Check per la verifica»; :32 «quello è di Check»; :44 «il più silenzioso dopo Vault»; :54 «Spark propone, Check verifica»; :55 «Vault le archivia»; :56 «Spark non costruisce». · Norma: come sopra.
13. **Colonna «Funzione» della tabella di riepilogo mista.** schede-agenti.md:71 usa il ruolo («Coordinamento») per Filo; :72–77 usano i nomi storici («Scout», «Check», «Vault», «Index», «Lens», «Spark»). Stessa colonna, due registri. · Norma: coerenza interna della scheda.
14. **Vesper al maschile.** schede-agenti.md:76 «Vesper, il Regista». · Norma: cast definitivo «la Regista» (come in .claude/agents/vesper.md:3 e 8, e nel brief). La stessa scheda riporta anche «## LENS — il Regista» a :34 (come da punto 11).
15. **Terminologia del verdetto non aggiornata nelle schede.** schede-agenti.md:10 («il Visto non è suo»), :13 («firma il VISTO ✓ o boccia»), :17 («verifica finale… prima del Visto»). · Norma: manuale-redazione-nexus.md:536 (addendum terminologico 13/12): il verdetto si chiama APPROVED o EDITABILE; «Visto» resta solo come soprannome storico di Cassius.
16. **Campo funzione nel generatore dei volti.** redazione/genera_volti.py:128–138 tiene `funzione="Scout"/"Check"/"Vault"/"Index"/"Lens"/"Spark"`. Nessuna occorrenza di questi nomi negli SVG (redazione/volti/*.svg) né in redazione/index.html. · Da verificare: se il campo non è usato in output, è un residuo innocuo; se lo è, va allineato.

**Non segnalati (scelta dichiarata):** i nomi di funzione nella descrizione di ciascun agente (.claude/agents/*.md, es. «funzione Vault») e nel manuale §15 sono coerenti con la mappa nome-funzione fissata dal Direttore; restano come riferimento storico.

**Coerenti (verificato):** README.md:17–20 e redazione/index.html, app/index.html, redazione/genera_volti.py (campi `detto`), CITATION.cff:26, .zenodo.json (autori), .claude/skills/ciclo-ricerca/SKILL.md e redazione/come-usarli.md: nessun nome di funzione usato come nome di persona.

---

## 3. Collegamenti interni (file .md)

Verificati con Glob circa 50 link relativi.

17. **Link rotto nel template.** paper/TEMPLATE-paper.md:49 `[errata/errata.md](errata/errata.md)` punta a paper/errata/errata.md, che non esiste (le errata sono in paper/<programma>/errata/). · Norma: i link relativi devono risolvere. Bassa gravità: il file è un template, ma il link esce copiato in ogni paper nuovo finché non viene corretto.

Tutti gli altri link relativi risolvono: README.md (schede-agenti.md, redazione/index.html, .claude/agents/, paper/, verifica-rcd/, CITATION.cff, manuale-redazione-nexus.md); paper/README.md (banco-italia-ai/, friction-index/, misurato/, notizie/001-il-conto.md, notizie/dati/, decisioni/001-ancoraggio.md, TEMPLATE-paper.md); paper/banco-italia-ai/README.md (preregistrazioni/, registro-unico.md, errata/errata.md); paper/decisioni/README.md (001-ancoraggio.md, errata/errata.md); paper/decisioni/001-ancoraggio.md:164; portfolio/README.md (tutti i link ../ compresi paper/verifiche/001-mathur-dark-patterns.md, app/, pipeline/, ricerche/piano-strategico.md, redazione/controllo_privacy.py).

---

## 4. Riferimenti a file fuori dal repository (buchi per chi legge da GitHub)

18. schede-agenti.md:25 — `~/workspace/archivio-conversazioni.md` (banca degli spunti di Vault).
19. schede-agenti.md:47; ricerche/piano-strategico.md:83; manuale-redazione-nexus.md:419; .claude/skills/ciclo-ricerca/SKILL.md:21 — `registro-token.md`: citato come registro operativo, ma assente dal repository e non referenziato come workspace.
20. manuale-redazione-nexus.md:138 — `vignette/scheda-personaggio-stagista.md` (scheda ufficiale di Filo).
21. manuale-redazione-nexus.md:464 — `idea-suprema-banco-di-prova.md` (documento di fondazione del Banco).
22. manuale-redazione-nexus.md:536 e :545 — `~/SOUL.md` (terminologia di Cassius e formazione normativa degli agenti).
23. manuale-redazione-nexus.md:566 — `~/workspace/nexus-0-01/manuale-redazione-nexus.md` dichiarato «file principale»; la copia GitHub è «sincronizzata a ogni edizione». Il repo non è la fonte autorevole del Manuale: rischio di divergenza non rilevabile da GitHub.
24. paper/notizie/001-il-conto.md:315 — kit `~/workspace/nexus-0-01/notizie001-v3/` e `notizie001-v2/`.
25. paper/decisioni/001-ancoraggio.md:163 — kit `decisioni001-v3/` (workspace).
26. paper/banco-italia-ai/registro-unico.md:9–14, :18, :21 — `banco-italia-ai/passo1-fattibilita.md`, `approfondimento-idee-1-2.md`, `progetto-rifiuto-previsioni.md`, `pannello-redazione.md`, `ciclo-verifiche/`, `proposta-struttura-direttore.md`, appendice del passo 1 (BIA-CALC-02). Il registro dice «workspace»: lo stato è tracciato, la prova non è pubblica. Il dataset grezzo (BIA-DATI-01) è deliberatamente fuori repo: coerente con §13 e con la fonte.
27. paper/banco-italia-ai/preregistrazioni/2027-01-rifiuto-previsioni.md:3 — `piattaforma/checklist-attivazione.md` (workspace); :5 — «Ciclo di Verifiche, giro 02» (workspace).
28. **Dataset dichiarato a corredo ma assente.** paper/verifiche/001-mathur-dark-patterns.md:12 e :266 dichiarano `aggregati-nexus.csv` (CC BY 4.0) «pubblicati a corredo»; nel repo non esiste (Glob paper/verifiche/**: solo il .md). Insieme a `ricalcolo-pascal.py`, `ricalcolo-regola-d-e-aggregati.py`, `incrocio.md`, tutti nel workspace. · Norma: template «Materiali collegati» (TEMPLATE-paper.md:47–48: «dati derivati… stessa versione di questo paper»); paper/README.md:41. Gravità media: un paper che dichiara dati a corredo e non li pubblica non è riproducibile da GitHub.
29. paper/decisioni/001-ancoraggio.md:23 — «programma di Razionalità mediata, §1.4»: documento del filone non presente nel repo; il filone non è in paper/README.md (tabella programmi).
30. ricerche/registro-ricerche.md, colonna «cartella»: le righe del 13/12 puntano a file in paper/, non a cartelle di ciclo in ricerche/cicli/. La sola cartella di ciclo presente è quella di oggi. · Bassa gravità: le cartelle dei cicli chiusi del 13/12 non risultano nel repo.
31. verifica-rcd/README.md:5–6 — «Collana Nexus, Vol. 6.00, §4.1, §4.4»; manuale §14 cita la Collana (R13, R14, Vol. 2.00). Fonti della Collana non nel repo.
32. Non trovato: `strategia/metodo-post-nexus.md` (citato come esempio nel brief) non compare in nessun file del repository.

---

## 5. Incroci (manuale §20)

Regola: ogni paper dichiara quali paper e dataset Nexus incrocia, o «nessun incrocio»; l'Archivista traccia ogni incrocio nel Registro Unico (manuale-redazione-nexus.md:494–497).

33. **Il template non prevede il campo.** paper/TEMPLATE-paper.md, tabella del frontespizio (righe 5–13): nessuna riga «Incroci». La dichiarazione dipende dalla memoria dell'autore del paper. · Norma: manuale §20, primo obbligo («in frontespizio o in sezione dedicata»).
34. **Notizie #001 senza dichiarazione.** paper/notizie/001-il-conto.md, frontespizio (righe 5–13): nessun campo incroci, nessun «nessun incrocio» nel corpo. · Norma: manuale §20, «un paper che non incrocia nulla lo dichiara».
35. **Decisioni #001: filone dichiarato, incroci no.** paper/decisioni/001-ancoraggio.md:21–23 e :158 dichiarano il filone «Razionalità mediata» e la tesi del Direttore come capostipite. Il filone non dichiara quali paper o dataset Nexus incrocia. · Norma: manuale §20; il registro del filone non esiste nel repo.
36. **Verifica Mathur: incrocio nel corpo, non nel frontespizio, non tracciato.** paper/verifiche/001-mathur-dark-patterns.md:103 («§6 L'incrocio») e :105 (§6.1, Gray et al. × MISURATO). L'incrocio con MISURATO c'è; il frontespizio (righe 5–15) non lo dichiara; il documento di incrocio è nel workspace (`incrocio.md`, :266). Nessun registro lo traccia. · Norma: manuale §20, primo e secondo obbligo.
37. **Il Registro Unico esiste solo per il Banco.** paper/banco-italia-ai/registro-unico.md è l'unico registro del genere. Per Notizie, Decisioni, Verifiche e MISURATO non esiste registro: gli incroci dichiarati o pianificati non hanno dove essere tracciati. · Norma: manuale §20, secondo obbligo; ambrose.md:17 (Registro Unico «quando esiste»). Il registro è previsto dalla norma, ma non è stato creato per gli altri programmi.
38. **Incrocio pianificato non registrato.** ricerche/piano-strategico.md:50 «Incrocia il Friction Index (§20)». Nessun registro, nessun paper collegato lo riporta. · Norma: manuale §20, analisi incrociata trimestrale (manuale-redazione-nexus.md:498).
39. **Pacchetto rCD senza dichiarazione.** verifica-rcd/README.md non contiene alcuna dichiarazione di incroci (né «nessun incrocio»). · Bassa gravità: non è un paper, ma è una release citabile della testata.
40. **Banco Italia: coerente.** paper/banco-italia-ai/README.md:12, :15 e registro-unico.md BIA-CALC-01 tracciano gli incroci interni C1–C6 con stato «non ancora». Il registro non contiene incroci con altri paper o dataset Nexus; il README non dichiara incroci esterni al programma. Coerente con il paper n. 1 non ancora esistente.

---

## 6. Errata

41. **Correzione pubblica senza registro.** paper/notizie/001-il-conto.md:17 («Si corregge un errore della v1.0»), :129 (riga 4, «SMENTITA nella forma») e :318 («errata… registrata qui»). La correzione Cahn esiste solo nel paper. Non esiste paper/notizie/errata/ né una voce E-NN. · Norma: paper/README.md:41 («ogni programma ha il suo registro pubblico delle errata»); manuale-redazione-nexus.md §1.3 (errata corrige di bordo). Gravità media-alta: è l'unico errore pubblico corretto del repository e non è in nessun registro.
42. **Registri errata «da aprire» per programmi attivi.** paper/misurato/README.md:11 e paper/friction-index/README.md:13 («da aprire alla prima pubblicazione»). Le verifiche (paper/verifiche/) non hanno né README né registro. · Norma: paper/README.md:41.

---

## 7. Altro (numerazione e indice)

43. **Numerazione non uniforme.** paper/notizie/001-il-conto.md:3 «Paper Notizie n. 001»; paper/decisioni/001-ancoraggio.md:3 «Paper Decisioni n. 01»; paper/verifiche/001-mathur-dark-patterns.md:3 «Paper Verifiche n. 001», e «Verifica Nexus n. 1» nel titolo (:1). paper/README.md:23 usa «Decisioni #001». · Norma: TEMPLATE-paper.md:3 («Paper [PROGRAMMA] n. [NN]»).
44. **Indice incompleto.** paper/README.md non elenca paper/verifiche/ (Verifica Nexus n. 1) nella tabella programmi né in «Paper collegati ai post»; paper/notizie/ e paper/verifiche/ non hanno README. CITATION.cff:17–20 elenca i programmi (Banco, Friction, MISURATO) e non cita verifiche o notizie. · Norma: paper/README.md («ogni paper vive in paper/, organizzato per programma»).

---

## Riepilogo dei conteggi

- Problemi registrati: 44 voci (di cui 2 da verificare sul testo, 8 e 16; 3 di gravità media-alta: 7, 28, 41; 1 buco di conformità: 33).
- Link relativi .md: circa 50 verificati, 1 rotto (punto 17).
- File fuori repo citati: 14 riferimenti distinti (punti 18–32, compreso un riferimento non trovato).
- Paper con incroci dichiarati nel frontespizio: 0 su 4 (Notizie, Decisioni, Mathur, rCD non lo fanno; il Banco non ha ancora paper).

Nessuna correzione è stata applicata: tutto ciò che è stato trovato è registrato qui per decisione del Direttore.

Ambrose, Archivista.
