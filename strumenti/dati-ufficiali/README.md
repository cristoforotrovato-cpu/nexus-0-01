# Dati ufficiali alla fonte (Istat, Eurostat, BCE, OCSE)

Lo strumento è `opensdmx` (licenza MIT, di onData): una riga di comando che interroga le API SDMX degli istituti statistici. È gratuito e non serve una chiave per Eurostat, Istat, BCE e OCSE.

- **Installazione:** `pip install opensdmx`. La esegue lo script di avvio dell'ambiente «nexus-0-01».
- **Rete:** l'ambiente «nexus-0-01» autorizza `esploradati.istat.it`, `sdmx.istat.it`, `ec.europa.eu`, `data-api.ecb.europa.eu`, `sdmx.oecd.org` e `www.bancaditalia.it`.

## Come si interroga

```bash
export OPENSDMX_PROVIDER=eurostat      # oppure istat, ecb, oecd (vedi: opensdmx providers)
opensdmx info isoc_eb_ai               # dimensioni del dataset
opensdmx constraints isoc_eb_ai        # valori davvero presenti, da guardare prima di filtrare
opensdmx -o csv get isoc_eb_ai --freq A --nace_r2 C10-S951_X_K --geo IT \
  --indic_is E_AI_TANY --unit PC_ENT --size_emp GE10
```

## Prima prova (15/12/2026): imprese italiane che usano l'AI

Fonte: Eurostat, dataset ISOC_EB_AI, ultimo aggiornamento 15/06/2026. Imprese con almeno 10 addetti, esclusi i servizi finanziari, che usano almeno una tecnologia di AI (E_AI_TANY), in percentuale.

| Anno | Italia |
|---|---|
| 2021 | 6,17% |
| 2023 | 5,05% |
| 2024 | 8,2% |
| 2025 | 16,4% |

Il 2022 non è presente nei dati. È una misura (indagine), non una previsione. Questo dato serve allo Standard «Il 16% o il 32%?», e Pascal lo ricalcola prima di usarlo.

## Regole

- Ogni numero porta con sé il codice del dataset, la data di ultimo aggiornamento e i filtri usati, così chiunque può rifare la query.
- Prima di confrontare due serie va controllato che siano davvero confrontabili: soglia di addetti, settori, anno. «16%» e «32%» possono misurare perimetri diversi.
