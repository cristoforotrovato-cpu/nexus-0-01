# 04 — Ricognizione di Lucien: «Il 16% o il 32%?» (STANDARD, 15/12/2026)

Materiale grezzo per Filo (sintesi) e Cassius (verifica). Formula: «la fonte dice», mai «è vero». Data di accesso di tutte le schede: 2026-12-15. Fonti usate: 6 su 8 (3 istituzionali/atto-primari, 1 dataset, 2 ricerche web). Limiti dichiarati: www.istat.it NON raggiungibile dalla sessione (host non risolto), quindi l'Istat primario non è stato letto; le due stampe di Istat sono snippet di motore di ricerca.

## Query riproducibile Eurostat (salvata)
```
export OPENSDMX_PROVIDER=eurostat
opensdmx -o csv get isoc_eb_ai --freq A --nace_r2 C10-S951_X_K --geo IT --geo EU27_2020 \
  --indic_is E_AI_TANY --unit PC_ENT --size_emp <GE10|10-49|50-249|GE250>
```
File: `/home/user/nexus-0-01/ricerche/cicli/2026-12-15-16-o-32/dati/eurostat-isoc_eb_ai-E_AI_TANY.csv` (hash sul file: vedi riga sha256 in fondo). Ultimo aggiornamento del dataset (colonna LAST UPDATE): 15/06/26 11:00:00. Interrogato il 2026-12-15 ~19:33 UTC. Il 2022 non è presente.

## Schede

- Fonte: Eurostat, dataset ISOC_EB_AI «Artificial intelligence by size class of enterprise», aggiornamento 15/06/2026 — https://ec.europa.eu/eurostat/databrowser/product/page/ISOC_EB_AI
  Tipo: istituzionale / dataset   Licenza / uso: riuso Eurostat (CC BY 4.0, da verificare da Cassius)   Accesso: 2026-12-15
  Cosa dice: serie E_AI_TANY («almeno una tecnologia di AI»), % di imprese (PC_ENT), codici sopra.
  Numero chiave (% imprese, NACE C10-S951_X_K):

  | Anno | IT GE10 | UE27 GE10 | IT 10-49 | UE27 10-49 | IT 50-249 | UE27 50-249 | IT GE250 | UE27 GE250 |
  |---|---|---|---|---|---|---|---|---|
  | 2021 | 6,17 | 7,65 | 5,35 | 6,12 | 10,02 | 12,55 | 24,33 | 28,41 |
  | 2022 | n.d. | n.d. | n.d. | n.d. | n.d. | n.d. | n.d. | n.d. |
  | 2023 | 5,05 | 8,06 | 4,36 | 6,41 | 7,30 | 13,07 | 24,08 | 30,48 |
  | 2024 | 8,20 | 13,48 | 6,89 | 11,21 | 14,71 | 20,97 | 32,50 | 41,17 |
  | 2025 | 16,40 | 19,95 | 14,23 | 17,00 | 27,62 | 30,36 | 53,09 | 55,03 |

  (10-249 Italia: 5,84 / 4,68 / 7,74 / 15,70 per 2021/23/24/25; UE27: 7,05 / 7,38 / 12,64 / 18,90.)
  Perimetro e limiti: ≥10 addetti, sezioni NACE C–J, L–N e gruppo 95.1 (esclusi servizi finanziari K); indagine UE «ICT usage and e-commerce in enterprises». Misura (indagine), non previsione. UE27 GE10 2025 = 19,95 nel dataset; Eurostat news arrotonda a 20,0. La classe «GE50» non esiste nel dataset: la soglia ≥20 della Banca d'Italia NON è riproducibile (10-49 contiene 10-19; 50-249 e GE250 sono separate, nessun peso per ricomporre). Approssimazioni solo per bracketing qualitativo: Invind 32% cade sopra 10-49 (14,23) e sopra 50-249 (27,62), sotto GE250 (53,09). Non mediare, non fondere.
  Differenza 2023: Eurostat 5,05 contro Istat 5,0 (snippet): coerente con un arrotondamento a una cifra (ipotesi mia; la nota Istat primaria non letta). Non-so da chiudere con Istat.

- Fonte: Eurostat, «20% of EU enterprises use AI technologies», news 11/12/2025 — https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2
  Tipo: istituzionale   Licenza: CC BY 4.0 (da verificare)   Accesso: 2026-12-15
  Cosa dice: «In 2025, 20.0% of EU enterprises with 10 or more employees used artificial intelligence (AI) technologies», da 13,5% nel 2024. Popolazione: «all enterprises with at least 10 employees or self-employed persons»; sezioni NACE C–J, L–N, gruppo 95.1. Elenca otto tecnologie (text mining; riconoscimento vocale; generazione di testo/voce/codice; generazione di immagini/video/audio; riconoscimento immagini; machine learning; RPA con AI; macchine autonome).
  Numero chiave: UE 20,0%, ≥10 addetti, 2025.
  Perimetro e limiti: il testo non cita la formulazione della domanda né i valori per l'Italia. Istat 2024 (snippet) parla di «sette» tecnologie, Eurostat 2025 ne elenca otto: possibile estensione della definizione tra 2024 e 2025, NON verificata (Cassius: confrontare i questionari 2024 e 2025). Se confermata, la serie 8,2% -> 16,4% non è a definizione costante.

- Fonte: Eurostat, metadati ISOC_E (esms) — https://ec.europa.eu/eurostat/cache/metadata/en/isoc_e_esms.htm
  Tipo: istituzionale   Accesso: 2026-12-15
  Cosa dice: popolazione «enterprises with 10 or more employees and self-employed persons»; indagine di norma nel primo semestre, i dati si riferiscono alla situazione corrente nel periodo di indagine; settore finanziario volontario («In 2026, the financial sector is covered on a voluntary basis»).
  Perimetro e limiti: la pagina non riporta testo della domanda né la lista tecnologie per anno; rinvia alla scheda nazionale italiana isoc_e_simsie_it.htm (non letta).

- Fonte: Banca d'Italia, QEF n. 1009, Bellomarini, Bertolotti, Citino et al., «L'adozione dell'intelligenza artificiale: effetti su produttività e politiche a sostegno», 3 giugno 2026 — https://www.bancaditalia.it/pubblicazioni/qef/2026-1009/ (PDF: .../QEF_1009_26.pdf)
  Tipo: istituzionale (fonte primaria, letta)   Licenza: da verificare (riuso Banca d'Italia con citazione)   Accesso: 2026-12-15
  File scaricato: QEF_1009_26.pdf, sha256 8b21687913a3323660a8248ce68b6867af26693b1a6fe12c1293744c3d73dc41 (copia in sessione, non nel repository)
  Cosa dice (citazione, pp. 5 e sezione 2): «Secondo i risultati dell'indagine Invind condotta dalla Banca d'Italia sulle imprese con almeno 20 addetti, la quota di imprese che utilizzano strumenti di IA, dopo essere raddoppiata nel 2025 al 27 per cento, è salita ulteriormente, portandosi al 32 per cento all'inizio del 2026». «La quota di imprese che dichiara un'integrazione intensiva dell'IA nei processi aziendali rimane contenuta (5 per cento).» «L'adozione si conferma più diffusa tra le imprese di maggiore dimensione e nei servizi.» IA generativa: «30 per cento circa». Confronto UE: «secondo dati comparabili, relativi al 2025 e alle imprese con 10 e più addetti, il tasso di adozione in Italia è inferiore di quattro punti rispetto alla media UE» (nota 4: Eurostat 2026).
  Numero chiave: 32%, imprese ≥20 addetti, inizio 2026 (27% nel 2025).
  Perimetro e limiti: il testo NON riporta numerosità del campione, pesi, periodo esatto di rilevazione, formulazione della domanda, definizione di «strumenti di IA», settori (dice solo «industria e servizi» come distinzione e rinvia al riquadro della Relazione Annuale sul 2025, nota 2). Il QEF stesso usa i dati Eurostat ≥10 addetti, non il 32%, per il confronto europeo: la Banca d'Italia non fonde i due perimetri. «Quattro punti» = 20,0 - 16,4 = 3,6 arrotondato (aritmetica mia). Misura (indagine), non previsione.

- Fonte: Istat, «Imprese e ICT — anno 2025», comunicato 15/12/2025 — https://www.istat.it/comunicato-stampa/imprese-e-ict-anno-2025/
  Tipo: istituzionale (NON letto: host non raggiungibile; solo snippet via ricerca web)   Accesso: 2026-12-15
  Cosa dice (snippet): 16,4% delle imprese con almeno 10 addetti usa almeno una tecnologia di IA, da 8,2% (2024) e 5,0% (2023); PMI 15,7%, grandi 53,1% (già in scheda del 14/12); divario grandi-PMI da 25 a 37 punti. Edizione 2024: «almeno una delle sette tecnologie di Intelligenza Artificiale (IA) analizzate».
  Numero chiave: 16,4%, ≥10 addetti, 2025. Coincide con Eurostat IT GE10 2025 (16,40) e con Eurostat IT GE250 (53,09 contro 53,1 grandi): il dato Eurostat è lo stesso dell'Istat, perché Istat conduce l'indagine.
  Perimetro e limiti: settori, periodo di riferimento, domanda: non letti. Edizione 2026: nessuna trovata nei risultati alla data (non-so; ricontrollo da fare sul sito Istat quando raggiungibile). Dataset Istat SDMX `6_39_DF_DCSP_ICT_10` («Intelligenza Artificiale», dimensioni FREQ, REF_AREA, DATA_TYPE, ECON_ACTIVITY_NACE_2007, PERS_EMPL_SIZE_CLASS) esiste ma l'API ha dato connessione resettata: dati non estratti.

- Fonte: ricerca web (Banca d'Italia, Considerazioni finali del Governatore sul 2025, 29/05/2026), snippet — https://www.bancaditalia.it/pubblicazioni/interventi-governatore/integov2026/20260529-panetta/
  Tipo: fuori standard come letta (solo snippet; la pagina primaria esiste)   Accesso: 2026-12-15
  Cosa dice (snippet via stampa): il Governatore cita un uso dell'IA «fino al 30%» delle imprese da Invind. Non verificato; il 30% è diverso dal 27% e dal 32%: indicativo di una stima intermedia o di un campione diverso (ipotesi).

## Scheda comparativa dei numeri centrali

| | Istat «Imprese e ICT 2025» | Eurostat ISOC_EB_AI | Banca d'Italia QEF 1009 (Invind) |
|---|---|---|---|
| Numero | 16,4% | IT 16,40; UE27 19,95 (20,0) | 32% (27% nel 2025) |
| Definizione | almeno una tecnologia di IA (elenco tecnologico, 7 nel 2024 secondo snippet) | E_AI_TANY: almeno una di 8 tecnologie elencate | «strumenti di IA»; definizione non nel testo |
| Soglia addetti | ≥10 | ≥10 | ≥20 |
| Settori | non letto (Eurostat: C–J, L–N, 95.1) | C10-S951_X_K, esclusi finanziari | «industria e servizi»; dettaglio non nel testo |
| Periodo | 2025 (indagine nel 1º semestre, secondo metadati UE) | 2025 | «inizio 2026» |
| Domanda | non letta | non nel metadato | non nel testo |
| Fonte e data | Istat 15/12/2025 | Eurostat agg. 15/06/2026 | Banca d'Italia 03/06/2026 |
| Classe | misura | misura | misura |

Confrontabilità (solo dati): differiscono soglia (10 contro 20), anno di riferimento (2025 contro inizio 2026), indagine (ICT UE contro Invind), e della definizione e dei settori Invind il testo letto non dà il dettaglio. La serie Eurostat per classe non ricostruisce il perimetro ≥20. Giudizio finale spetta a Cassius.

## Non-so
1. Domanda esatta e settori Invind, campione e pesi: nel riquadro della Relazione Annuale sul 2025 (non letto) o nella nota metodologica Invind. Chi: Cassius.
2. [PARZIALMENTE CHIUSO 15/12, vedi Integrazione Istat] Istat primario letto: settori, definizione, periodo chiusi. Restano aperti: nota sul 2023 a 5,0 (Eurostat 5,05; il PDF non spiega l'arrotondamento) ed eventuale edizione 2026 (non cercata).
3. [CHIUSO 15/12] Cambio di definizione 2024-2025 confermato da Istat: 7 tecnologie nel 2024, 8 nel 2025 (aggiunta IA generativa di immagini/video/audio). Resta non-so quanta parte del salto 8,2 -> 16,4 sia dovuta a questo: Istat non fornisce una serie a definizione costante.
4. Rango Italia in UE nel 2025: non verificato (non necessario).

## Riepilogo
Fonti per tipo: istituzionali/dataset 5 (Eurostat dataset, news, metadati; QEF 1009 letto; Istat via snippet), fuori standard/snippet 1 (Considerazioni finali). Peer-reviewed 0. Dato italiano: trovato (Istat/Eurostat 16,4% ≥10 addetti 2025; Invind 32% ≥20 addetti inizio 2026); mancante: testo della domanda, settori e campione Invind.

## Segnali deboli
1. Il QEF 1009 non usa il 32% per il confronto europeo ma passa ai dati Eurostat ≥10 addetti: la Banca d'Italia stessa tiene separati i perimetri. Nessuno lo aveva chiesto: è la frase da citare nel chiarimento.
2. Eurostat elenca otto tecnologie nel 2025, Istat ne indicava sette nel 2024: se l'elenco è stato esteso, il salto 8,2% -> 16,4% mescola crescita reale e definizione più larga. Domanda nuova per Cassius.
3. Il divario Italia-UE27 (GE10) è cresciuto, non si è chiuso: 1,5 punti nel 2021 (7,65-6,17), 3,0 nel 2023, 5,3 nel 2024 (13,48-8,20), 3,6 nel 2025 (19,95-16,40). Nel 2023 l'Italia scende (6,17 -> 5,05) mentre l'UE sale. Domanda aperta: perché il 2023 italiano è sotto il 2021 (cambio di domanda 2021/2023?). Aritmetica mia sulle serie.

sha256 del CSV Eurostat: 367e8af1cec8d59fee98884ea253ca270cf94955b8d1d30aa231a6e22ad349df

## Integrazione Istat (15/12)

- Fonte: Istat, «Imprese e ICT. Anno 2025» (Statistiche Report, con nota metodologica e glossario), 15/12/2025 — https://www.istat.it/wp-content/uploads/2025/12/Statreport_ICT2025.pdf (comunicato: https://www.istat.it/comunicato-stampa/imprese-e-ict-anno-2025/, non aperto: solo risultato di ricerca)
  Tipo: istituzionale (primaria, letta per intero nelle parti rilevanti)   Licenza / uso: riuso Istat con citazione (CC BY 3.0 IT per i contenuti Istat, da verificare da Cassius)   Accesso: 2026-12-15
  File scaricato: Statreport_ICT2025.pdf, 775.346 byte, sha256 0717043a81a58cb32b5291a351f342055017ddd466a3ba0e212d505f62c110bf (copia in sessione, non nel repository)
  Cosa dice:
  - Definizione (glossario): l'IA «si riferisce a sistemi che utilizzano tecnologie per l'elaborazione di informazioni tratte da un testo non strutturato (text mining), il riconoscimento di immagini, il riconoscimento vocale, la generazione del linguaggio naturale, il miglioramento delle prestazioni attraverso l'apprendimento automatico dai dati [...]». Nota iv: l'obiettivo è «misurare l'uso attivo e consapevole dell'IA»; indicatore = almeno una tecnologia tra quelle elencate. Escluse automazione tradizionale, previsioni econometriche, chatbot con risposte pre-programmate.
  - Tecnologie 2025: 8 (text mining; riconoscimento vocale; generazione di linguaggio naturale; generazione di immagini, video, suoni/audio «aggiunta nel modello ICT 2025»; riconoscimento/elaborazione immagini; machine learning; automazione flussi di lavoro (RPA); robot/droni/veicoli autonomi). Nel 2024: 7 (edizione 2024 «sette tecnologie»).
  - Soglia: imprese con almeno 10 addetti (PMI = 10-249; grandi = 250+). Campione 26.246 imprese su universo di selezione 218.446; censuaria sopra i 250 addetti.
  - Settori: Ateco 2007 C (manifattura, per divisioni), D-E, F, G, H (con H53 postali a parte), I, J, L, M, N, più gruppo 951 (riparazione computer e comunicazione); esclusi i servizi finanziari (K) (dall'elenco della popolazione di riferimento; esclusione di K inferita dall'assenza in elenco).
  - Periodo: indagine «tra i mesi di maggio e luglio 2025»; dotazioni e comportamenti riferiti «alla situazione rilevabile al 2025» (solo vendite online e fatturazione elettronica riferite al 2024).
  - Valori: «il 16,4% delle imprese con almeno 10 addetti utilizza almeno una tecnologia di IA, [...] rispetto all'8,2% del 2024 e al 5,0% del 2023». PMI 15,7% (7,7% nel 2024); grandi 53,1% (32,5%). Il 19,3% del testo è il Nord-ovest (8,9% nel 2024), non le PMI.
  - Discontinuità: nessuna dichiarazione esplicita di «rottura di serie» tra 2024 e 2025, ma nel glossario e nella Figura 1: «Nel questionario Eurostat 2024 viene richiesta la tecnologia IA per generare linguaggio scritto o parlato. Nel questionario Eurostat 2025 viene aggiunta anche la tecnologia IA per generare immagini, video, suoni, audio» e «* Nel 2024 viene considerata solo IA generativa di linguaggio naturale, nel 2025 si aggiunge anche l'IA generativa di immagini, video, suoni/audio». Il PDF confronta comunque 2025 con 2024 senza correzione. Il Regolamento di attuazione UE 2024/1883 definisce i fenomeni del 2025.
  Numero chiave: 16,4% (2025) contro 8,2% (2024), imprese >=10 addetti, sezioni sopra, rilevazione maggio-luglio.
  Perimetro e limiti: misura da indagine campionaria. Nel PDF la quota IA generativa 2025 incorpora la voce nuova: la sola voce «IA generativa» passa da 3,7 a 9,7 (Figura 1), non confrontabile a perimetro costante. Non c'è una stima 2025 sulla vecchia definizione, quindi non so quanto del raddoppio sia crescita reale.

Fonti usate in totale: 7 su 8 (1 aggiunta, istituzionale primaria). Dato 16,4% Istat = Eurostat IT GE10 2025 (16,40): ora verificato alla fonte.
