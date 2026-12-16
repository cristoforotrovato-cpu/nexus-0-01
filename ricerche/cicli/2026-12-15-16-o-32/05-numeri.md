# 05 — Numeri del ciclo: «Il 16% o il 32%?» (STANDARD, 15/12/2026)

Analista: Pascal (Sigma). Script: `calcoli.py` (esegui `python3 -I calcoli.py`). Input: `dati/eurostat-isoc_eb_ai-E_AI_TANY.csv`, sha256 367e8af1...49df verificato uguale alla scheda di Lucien (04-ricognizione.md). Query originale nella scheda 04 (opensdmx non rieseguito: niente rete in questo compito). Consegno i risultati ad Ambrose per i registri.

## Numeri del ciclo
| # | Grandezza | Valore | Formula / input | Fonte (scheda n.) | Note di confrontabilita' |
|---|---|---|---|---|---|
| 1 | Italia GE10 2021/23/24/25 | 6,17 / 5,05 / 8,20 / 16,40 % | CSV, E_AI_TANY, PC_ENT | Eurostat ISOC_EB_AI (scheda 1) | 2022 assente. Definizione per anno non verificata |
| 2 | UE27 GE10 2021/23/24/25 | 7,65 / 8,06 / 13,48 / 19,95 % | idem | idem | News Eurostat arrotonda 2025 a 20,0 |
| 3 | IT 2024->2025 | +8,20 punti; x2,000 | 16,40-8,20; 16,40/8,20 | idem; Istat Statreport ICT 2025; Istat 2026 nota vii | NON OMOGENEO (confermato: 7 tecnologie nel 2024, 8 nel 2025; Istat 2025 e news Eurostat) |
| 4 | UE27 2024->2025 | +6,47 punti; x1,480 | 19,95-13,48; 19,95/13,48 | idem; news Eurostat 11/12/2025 | NON OMOGENEO (confermato: categoria nuova nel 2025, senza dati 2024, dichiarazione Eurostat; entita' non-so) |
| 5 | IT 2023->2024 | +3,15 punti; x1,624 | 8,20-5,05 | idem | definizione non verificata |
| 6 | IT 2021->2023 | -1,12 punti; x0,818 | 5,05-6,17 | idem | 2 anni (2022 assente); sotto soglia S2 = stabile |
| 7 | UE27 2021->2023 | +0,41 punti; x1,054 | 8,06-7,65 | idem | idem |
| 8 | IT 2021->2025 | +10,23 punti; x2,658 | 16,40-6,17 | idem | serie non a definizione costante accertata |
| 9 | UE27 2021->2025 | +12,30 punti; x2,608 | 19,95-7,65 | idem | idem |
| 10 | Divario UE27-IT 2021/23/24/25 | 1,48 / 3,01 / 5,28 / 3,55 punti | UE27-IT | idem | IT/UE: 0,807 / 0,627 / 0,608 / 0,822 |
| 11 | Variazione divario 2024->2025 | -1,73 punti | 3,55-5,28 | idem | sotto soglia S3: stabile |
| 12 | Variazione divario 2021->2025 | +2,07 punti | 3,55-1,48 | idem | sopra soglia S3 per un soffio; 2022 assente |
| 13 | 2025 per classe, IT | 10-49: 14,23; 50-249: 27,62; GE250: 53,09 % | CSV | idem | classi senza pesi: non ricomponibili |
| 14 | 2025 per classe, UE27 | 17,00; 30,36; 55,03 % | CSV | idem | divario UE-IT: 2,77 / 2,74 / 1,94 punti |
| 15 | GE250/10-49, 2025 | IT 3,73; UE27 3,24 | rapporto | idem | stesso anno e perimetro |
| 16 | 16,4% vs 32% | NON CALCOLATO | - | schede 1, 4 (QEF), 5 | vedi sezione non omogenei |

## Soglie dichiarate
Fissate nello script prima dei risultati:
- S1. Il CSV non riporta errore campionario (OBS_FLAG vuoto): nessun test di significativita'. L'Istat pubblica intervalli di confidenza (2025 [15,5; 17,3]; 2026 [28,2; 30,8], verificati da Cassius, non nel CSV). Le soglie seguenti sono mie convenzioni (ipotesi dichiarata), non margini d'errore della fonte.
- S2. |variazione| >= 2,0 punti: «cresce»/«scende»; sotto: «stabile».
- S3. Divario Italia-UE27 «diverso da zero» solo se >= 2,0 punti; «si allarga/si chiude» se varia di >= 2,0 punti.
- S4. Confronto tra anni solo se esistono entrambe le rilevazioni (2022 manca) e a definizione costante; altrimenti etichetta NON OMOGENEO.
- S5. Confronto tra fonti solo se coincidono soglia addetti, settori, periodo e definizione.

## Confronti NON omogenei
1. **16,4% (Istat/Eurostat) contro 32% (Invind, Banca d'Italia): non confrontabili, nessun calcolo.** Soglia: >=10 contro >=20 addetti. Periodo: 2025 contro inizio 2026. Indagine diversa (ICT UE/Istat contro Invind). Definizione: «almeno una di 8 tecnologie elencate» contro «strumenti di IA» (testo QEF senza definizione). Settori Invind non noti. Il QEF stesso usa il dato Eurostat >=10 per il confronto UE. Solo bracketing qualitativo: 32 sta sopra 10-49 (14,23) e 50-249 (27,62), sotto GE250 (53,09) di Eurostat 2025; non e' una stima del >=20 (GE20/GE50 non esistono nel dataset, mancano i pesi).
2. **Italia 2024->2025 (8,20 -> 16,40, x2,000) e UE27 2024->2025 (13,48 -> 19,95, +6,47; x1,480): non omogeneo (confermato).** Italia: Istat (Statreport ICT 2025, glossario e Figura 1) conferma l'aggiunta di una tecnologia (IA generativa di immagini, video e audio); 8 tecnologie nel 2025 da Istat 2026 (nota vii) e news Eurostat, 7 nel 2024 dall'edizione Istat 2024. UE27: la news Eurostat dell'11/12/2025 dichiara che la categoria e' nuova nel questionario 2025 e non ha dati 2024 (misura). Nessuna nota formale di rottura di serie in Istat; OBS_FLAG vuoto nel CSV (nessun flag «b»): l'assenza di flag non prova omogeneita'. Nessuna stima 2025 a definizione 2024: il salto mescola crescita e definizione piu' larga e non si scompone. Resta non-so l'entita' dell'effetto. Il 2026 Istat (15/12/2026) non e' nel CSV Eurostat: nessuna differenza 2026-2025 calcolata qui. *[allineato alla correzione 11 di 07-verdetto, 15/12]*
3. **Italia 2021->2023 (calo di 1,12 punti)**: dentro soglia S2 (stabile); eventuale effetto di domanda/questionario e' ipotesi non verificata.
4. **Invind 27% -> 32%**: +5 punti (dati QEF, non ricalcolabili dal CSV), stesso perimetro dichiarato; definizione costante non verificata.
5. **«Quattro punti» del QEF** = 19,95-16,40 = 3,55, arrotondato: coerente.

## Output integrale di calcoli.py
```
sha256 CSV: 367e8af1cec8d59fee98884ea253ca270cf94955b8d1d30aa231a6e22ad349df OK

=== SOGLIE (fissate prima di leggere i risultati) ===
S1 Il CSV non riporta errore campionario (OBS_FLAG vuoto): nessun test di significativita'. (L'Istat pubblica intervalli di confidenza: 2025 [15,5; 17,3]; 2026 [28,2; 30,8], verificati da Cassius, non nel CSV.)
S2 Soglia convenzionale (ipotesi dichiarata, non margine d'errore della fonte): |variazione| >= 2.0 punti => 'cresce'/'scende'; sotto => 'stabile'.
S3 Divario Italia-UE27 'diverso da zero' solo se |differenza| >= 2.0 punti; 'si chiude/si allarga' se il divario varia di >= 2.0 punti.
S4 Confronto tra anni consecutivi solo se esiste la rilevazione di entrambi (2022 assente) e solo a definizione costante; altrimenti etichetta NON OMOGENEO.
S5 Confronto tra fonti solo se soglia addetti, settori, periodo e definizione coincidono.

=== (1) SERIE GE10, % imprese, NACE C10-S951_X_K ===
anno  Italia  UE27
2021    6.17   7.65
2022    n.d.   n.d.
2023    5.05   8.06
2024    8.20  13.48
2025   16.40  19.95

=== (2) VARIAZIONI GE10: punti = b - a ; rapporto = b / a ===
Italia 2021->2023: -1.12 punti; rapporto 0.818 (-18.2%); soglia S2: stabile  [2021->2023: 2 anni, 2022 assente]
Italia 2023->2024: +3.15 punti; rapporto 1.624 (+62.4%); soglia S2: cresce
Italia 2024->2025: +8.20 punti; rapporto 2.000 (+100.0%); soglia S2: cresce
Italia 2021->2025: +10.23 punti; rapporto 2.658 (+165.8%); soglia S2: cresce
UE27 2021->2023: +0.41 punti; rapporto 1.054 (+5.4%); soglia S2: stabile  [2021->2023: 2 anni, 2022 assente]
UE27 2023->2024: +5.42 punti; rapporto 1.672 (+67.2%); soglia S2: cresce
UE27 2024->2025: +6.47 punti; rapporto 1.480 (+48.0%); soglia S2: cresce
UE27 2021->2025: +12.30 punti; rapporto 2.608 (+160.8%); soglia S2: cresce
Italia 2025/2024 = 16.4/8.2 = 2.0000
UE27 2025/2024 = 19.95/13.48 = 1.4800

=== (3) DIVARIO UE27 - Italia, GE10 (punti; rapporto IT/UE) ===
2021: 7.65 - 6.17 = 1.48 punti; IT/UE = 0.807; soglia S3: non distinguibile
2022 n.d.
2023: 8.06 - 5.05 = 3.01 punti; IT/UE = 0.627; soglia S3: diverso
2024: 13.48 - 8.20 = 5.28 punti; IT/UE = 0.608; soglia S3: diverso
2025: 19.95 - 16.40 = 3.55 punti; IT/UE = 0.822; soglia S3: diverso
variazione divario 2021->2023: +1.53 punti => stabile
variazione divario 2023->2024: +2.27 punti => si allarga
variazione divario 2024->2025: -1.73 punti => stabile
variazione divario 2021->2025: +2.07 punti => si allarga

=== (4) PROFILO PER CLASSE DI ADDETTI, 2025 ===
classe   Italia   UE27   UE-IT(pt)  IT/UE
10-49     14.23  17.00      2.77   0.837
50-249    27.62  30.36      2.74   0.910
GE250     53.09  55.03      1.94   0.965
GE10      16.40  19.95      3.55   0.822
Rapporto GE250/10-49: IT 3.73; UE27 3.24
Differenza GE250 - 10-49 (punti): IT 38.86; UE27 38.03
Nota: la classe GE50/GE20 non esiste nel dataset; nessuna media ponderata ricostruibile (mancano i pesi).

=== (6) CONFRONTI NON OMOGENEI ===
6a) 16% (Eurostat/Istat) contro 32% (Invind, Banca d'Italia): NON CONFRONTABILI come differenza o rapporto.
    soglia addetti: >=10 contro >=20 | periodo: 2025 contro inizio 2026 | indagine: ICT UE/Istat contro Invind |
    definizione: 'almeno una di 8 tecnologie elencate' contro 'strumenti di IA' (testo QEF non la riporta) | settori Invind: non noti.
    Calcolo NON eseguito: 32/16,4 e 32-16,4 non sarebbero grandezze interpretabili.
    Solo bracketing qualitativo (ipotesi dichiarata): 32 cade tra 10-49 e GE250 del 2025 Eurostat:
      10-49: 14.23 -> 32 > 14.23
      50-249: 27.62 -> 32 > 27.62
      GE250: 53.09 -> 32 < 53.09
    Non e' una stima del valore Eurostat per >=20: nessuna ricomposizione.
6b) Invind 27% (2025) -> 32% (inizio 2026): stessa fonte, stesso perimetro dichiarato; +5 punti (dati del QEF, non ricalcolabili da CSV); soglia S2: cresce; definizione costante NON verificata.
6c) Italia GE10 2024->2025: +8.20 punti, rapporto 2.000. ETICHETTA: NON OMOGENEO (confermato).
    Fonti: Istat Statreport ICT 2025 (glossario, Figura 1): aggiunta una tecnologia (IA generativa di immagini, video, audio);
    8 tecnologie: Istat 2026 (nota vii) e news Eurostat 11/12/2025; 7 nel 2024: edizione Istat 2024. Nessuna stima 2025 a definizione 2024.
    Nessuna nota formale di rottura di serie in Istat; nel CSV OBS_FLAG vuoto (nessun flag 'b'). Assenza di flag NON significa serie omogenea.
    La variazione mescola crescita reale e definizione piu' larga: la quota non e' scomponibile coi dati qui presenti.
    Stesso scarto UE27: +6.47 punti, rapporto 1.480: NON OMOGENEO (confermato). Dichiarazione Eurostat (news 11/12/2025):
    la categoria 'generating pictures, videos, sound/audio' e' nuova nel questionario 2025 e non ha dati 2024. Misura; resta non-so la sua entita'.
    2021 e 2023: definizione non verificata; il calo italiano 2021->2023 puo' essere effetto di domanda/questionario (ipotesi).
    Il 2026 (Istat, 15/12/2026) NON e' nel CSV Eurostat: nessuna differenza 2026-2025 calcolata qui.
6d) UE27 GE10 2025: dataset 19.95 vs news Eurostat 20,0: arrotondamento; Italia-UE 'quattro punti' (QEF) = 19.95-16.40 = 3.55 arrotondato.
```

## Cosa i numeri NON dicono
- Non dicono se l'adozione sia davvero raddoppiata: il x2,000 del 2024->2025 e' NON OMOGENEO (confermato: 7 tecnologie nel 2024, 8 nel 2025, per Istat e news Eurostat; per l'UE27 la categoria nuova non ha dati 2024). Quanto del salto sia definizione e quanto crescita e' non-so.
- Non dicono quanto sia grande l'errore campionario: il CSV non lo riporta; le soglie sono convenzionali.
- Non dicono nulla sul 2022 (assente) ne' se il calo italiano 2021->2023 sia reale.
- Non dicono che l'Italia sia «a meta'» o «il doppio» rispetto a un'altra misura: 16,4% e 32% sono grandezze diverse (soglia, periodo, definizione).
- Non dicono il valore Eurostat per >=20 addetti, ne' la media ponderata delle classi.
- Non dicono perche' il divario con l'UE27 sia salito al 2024 e sceso al 2025: la discesa (-1,73) e' sotto soglia S3.
- Misurano l'adozione dichiarata (almeno una tecnologia), non l'intensita' d'uso ne' la produttivita'; il QEF dice che l'integrazione intensiva e' al 5%.
- Non sono previsioni.
