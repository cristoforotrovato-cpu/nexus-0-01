# Strumenti da GitHub per la redazione

Ricognizione del 15/12/2026, fatta con la ricerca di GitHub (stelle e data dell'ultimo aggiornamento a quel giorno). Qui sono elencati, non installati: prima di adottarne uno si leggono README e licenza, e Cassius controlla che il suo uso rispetti la carta etica.

## Livello A · fonti ufficiali (Anthropic, MCP, GitHub)

| Repo | ★ | Licenza | A chi serve | Perché |
|---|---|---|---|---|
| `anthropics/skills` | 208k | da verificare | Filo, Pascal, Vesper | Skill ufficiali per PDF, Excel, Word e grafica, e lo strumento per crearne di nuove. Parte è già attiva in sessione. |
| `anthropics/claude-plugins-official` | 50k | Apache-2.0 | tutti | Elenco curato da Anthropic dei plugin per Claude Code |
| `anthropics/knowledge-work-plugins` | 38k | Apache-2.0 | Lucien, Filo | Plugin per il lavoro di ricerca e d'ufficio |
| `anthropics/claude-cookbooks` | 56k | MIT | Cassius, Pascal | Ricette su citazioni, recupero di fonti e valutazioni |
| `anthropics/claude-code-action` | 10k | MIT | Cassius | Revisione automatica di ogni pull request su GitHub. Richiede una chiave API, che ha un costo. |
| `anthropics/prompt-eng-interactive-tutorial` | 41k | da verificare | Direttore | Corso ufficiale di prompt engineering |
| `modelcontextprotocol/servers` | 93k | da verificare | Lucien, Ambrose | Server di riferimento per MCP: fetch, git, memoria |
| `github/github-mcp-server` | 35k | MIT | Ambrose | Server MCP ufficiale di GitHub per issue, PR e ricerca nel codice |

## Livello B · dati istituzionali e associazioni riconosciute

| Repo | ★ | Licenza | A chi serve | Perché |
|---|---|---|---|---|
| `bis-med-it/pysdmx` | 32 | da verificare | Pascal | Libreria SDMX della Banca dei Regolamenti Internazionali (BIS) |
| `ondata/opensdmx` | 59 | MIT | Pascal, Lucien | Un'unica interfaccia verso Istat, Eurostat, BCE, OCSE e Banca Mondiale |
| `ondata/istat_mcp_server` | 24 | MIT | Lucien | Interroga Istat direttamente dagli agenti |
| `ondata/guida-api-istat` | 40 | CC-BY-SA-4.0 | Pascal | Guida in italiano alle API di Istat |

onData è un'associazione italiana di open data. Il primo uso naturale è lo Standard di venerdì, «Il 16% o il 32%?» (Istat contro Banca d'Italia). Va verificato che la rete della sessione raggiunga gli host di Istat ed Eurostat.

## Livello C · raccolte della comunità (solo come idee)

`hesreallyhim/awesome-claude-code` (60k), `VoltAgent/awesome-claude-code-subagents` (27k) e `ComposioHQ/awesome-claude-skills` (82k) servono a Zephyr per trovare idee. Non si installa niente da qui senza leggerlo: prompt e hook di terzi possono fare cose non dichiarate.

## Da escludere

Gli strumenti di scraping che si vantano di aggirare i blocchi anti-bot (per esempio `browser-use`, che dichiara di superare i «bot walls»). Contraddicono la carta etica e le condizioni d'uso dei siti.
