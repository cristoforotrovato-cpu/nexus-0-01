# Ronda della Watchtower

Lo script `ronda.py` legge ogni settimana i canali ufficiali e tiene solo le novità. Non usa l'AI, quindi non spende token. Poi un agente sceglie al massimo 15 schede e le carica nel Radar dell'app (documento `torre/radar`).

| Canale | Fonti |
|---|---|
| Notizie | Commissione UE (strategia digitale), EUR-Lex (filtrata sul digitale), Garante privacy, AgID, Istat, Eurostat |
| Ricerche | arXiv (computer e società), CORDIS (filtrata sul digitale) |
| Strumenti | data.europa.eu, dati.gov.it, GitHub (temi govtech, open data, beni pubblici digitali, trasformazione digitale) |

- `python3 strumenti/ronda/ronda.py` scrive `radar.json` con le novità. Con `--segna` le aggiunge anche a `visti.txt`, così la ronda dopo non le ripropone.
- Una novità è tale se ha meno di 45 giorni (`FRESCO`). Lo script prende al massimo 8 elementi per fonte (`MAX`).
- Per aggiungere una fonte basta una riga in `FONTI`. Il suo indirizzo va aperto nell'ambiente cloud «nexus-0-01».
- Si salvano solo titolo, link e data. I testi delle fonti non si copiano, e niente dati personali.
- Fuori per ora: OECD.AI (wp.oecd.ai) e Banca d'Italia (alert.bancaditalia.it), che stanno su indirizzi non ancora aperti.
- Il Direttore preme «Approfondisci» su una scheda: la richiesta va in `richieste/<id>`, e la sessione successiva la propone come ciclo di ricerca.
