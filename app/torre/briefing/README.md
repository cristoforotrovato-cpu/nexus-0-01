# Briefing del mattino

Ogni mattina, verso le 6:45 (ora di Roma), un'attività programmata:
1. esegue `python3 strumenti/ronda/ronda.py --giorni 2 --out /tmp/oggi.json`, cioè le novità ufficiali degli ultimi 2 giorni, senza segnarle come viste;
2. sceglie 3 schede di campi diversi e scrive `oggi.json`;
3. fa commit e push, e manda una notifica al telefono con le 3 righe.

Il widget iPhone «Watchtower Briefing» legge `oggi.json` da raw.githubusercontent.com ogni ora circa. Il file è pubblico come il repository, e contiene solo titoli di fonti istituzionali: niente dati personali.

Formato: `{"at": ISO UTC, "giorno": "aaaa-mm-gg", "lette": N, "campi": {campo: N}, "schede": [{"id", "campo", "agente", "fonte", "titolo", "link" (https), "perche" (italiano, max 60 caratteri)}] }` (3 schede).
