# Ronda della Watchtower

Ogni settimana lo script `ronda.py` legge 42 canali ufficiali e tiene solo le novità. Non usa l'AI, quindi non spende token. Poi un agente sceglie fino a 30 schede, coprendo il più possibile tutti i campi, e le carica nel Radar dell'app (documento `torre/radar`).

## Fonti per campo
Il catalogo è in `fonti.json`. Ogni fonte ha i campi campo, nome, canale, agente, tipo, url, filtro e licenza.

| Campo | Fonti |
|---|---|
| Digitale e IA | Commissione UE · Strategia digitale, AgID, arXiv · Computer e società, CORDIS · Risultati ricerca UE, GitHub · Strumenti open source, arXiv · Intelligenza artificiale |
| Dati | Istat, Eurostat · Notizie, data.europa.eu · Nuovi dataset, dati.gov.it · Nuovi dataset |
| Scienza | OpenAlex · Ricerca più citata della settimana, DOAJ · Riviste ad accesso aperto, Zenodo · Pubblicazioni aperte, JRC · Centro comune di ricerca UE, ESA · Scienza spaziale |
| Terra (geologia, clima, disastri) | USGS · Terremoti significativi, INGV · Terremoti in Italia (M≥4), GDACS · Allerte disastri (ONU-UE), Copernicus · Clima, arXiv · Geofisica e atmosfera |
| Vita (biologia, biodiversità) | bioRxiv · Biologia, PLOS ONE, arXiv · Biologia quantitativa, GBIF · Nuovi dati sulla biodiversità |
| Salute e medicina | ECDC · Malattie e prevenzione, EMA · Farmaci, medRxiv · Medicina, Europe PMC · Biomedicina ad accesso aperto, ClinicalTrials.gov · Sperimentazioni digitali |
| Economia e sviluppo | BCE · Comunicati, arXiv · Economia, arXiv · Fisica dei sistemi sociali, EPO · Brevetti europei, notizie, EIC · Consiglio europeo per l'innovazione |
| Pace e guerra | ONU · Notizie, SIPRI · Pace e armamenti |
| Diritti e privacy | FRA · Agenzia UE per i diritti fondamentali, EDPB · Protezione dei dati UE, Garante privacy |
| Istituzioni (UE e Italia) | EUR-Lex · Nuova legislazione UE, Parlamento europeo · Comunicati, Gazzetta Ufficiale · Serie generale, Governo italiano · Comunicati |
| Cultura e società | SocArXiv · Scienze sociali, arXiv · Biblioteche e archivi digitali, arXiv · Storia e filosofia della scienza |

## Regole (legali, gratuite, privacy)
- Solo fonti pubbliche: istituzioni, agenzie UE e ONU, archivi accademici ad accesso aperto, preprint. Nessuna chiave, niente a pagamento, niente login.
- Si salvano solo titolo, link, data e fonte; per i terremoti anche il luogo (latitudine e longitudine dell'evento, che diventa un punto sul globo). **Mai** nomi di autori, affiliazioni, abstract o dati di persone. Il testo delle fonti non si copia: si rimanda al link.
- Licenze: indicate per fonte in `fonti.json` (molti metadati sono CC0 o CC BY; i contenuti UE si riusano citando la fonte).
- Cortesia: una sola richiesta per fonte alla settimana, User-Agent generico, attesa e un nuovo tentativo se la fonte non risponde.
- Le schede sono segnalazioni, non verità: prima di pubblicare, Cassius verifica sempre la fonte primaria.

## Uso
- `python3 strumenti/ronda/ronda.py` scrive `radar.json` con le novità (tutti i giri: ~150 novità). Con `--segna` le aggiunge anche a `visti.txt`, così la ronda dopo non le ripropone.
- Una novità è tale se ha meno di 45 giorni (`FRESCO`). Per ogni fonte si prendono al massimo 5 elementi (`MAX`).
- `--temi FILE` (facoltativo): un JSON `{"lista":[{"nome","parole"}]}`; gli elementi che nominano un tema ricevono `"temi"`. Il file è temporaneo e non va nel repo (vedi `app/torre/CODA.md`).
- Per aggiungere una fonte basta una voce in `fonti.json`, con un tipo già noto (rss, openalex, doaj, zenodo, usgs, ingv, osf, biorxiv, gbif, europepmc, trials, deu, ckan, gh). Il suo indirizzo va aperto nell'ambiente cloud «nexus-0-01». Negli indirizzi si possono usare `{DA}`, `{DA7}`, `{OGGI}` e `{ANNO}`.
- Il Direttore preme «Approfondisci» su una scheda: la richiesta va in `richieste/<id>`, e la sessione successiva la propone come ciclo di ricerca.

## Provate e lasciate fuori (16/12/2026)
Giro v22, aggiunte 4 fonti: EPO, EIC, JRC ed ESA. Lasciate fuori: ENISA e Banca d'Italia (il feed RSS risponde 404), ISS (chiude la connessione), NIST (fuori dall'ambito UE e Italia). Per i brevetti non c'è un archivio gratuito senza chiave: le anteriorità le cerca Zephyr su Espacenet e Google Patents, a mano.
FMI (403), OCSE e OHCHR news (protezione anti-bot), ReliefWeb (serve un nome app approvato), Banca Mondiale (indice fermo a marzo 2025), OMS (feed fermo al 2020), EarthArXiv (non è più su OSF), atti del Parlamento europeo (senza titoli né date), EEA, ESA, ENISA, UNESCO, Camera (feed non trovato), Senato (risposta vuota), ISS (non risponde), NASA Earth Observatory (spostato su un altro indirizzo), Banca d'Italia e OECD.AI (indirizzi non aperti).
