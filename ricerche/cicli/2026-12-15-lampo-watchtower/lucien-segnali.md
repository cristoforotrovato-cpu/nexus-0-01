# Lucien (Lupo) - LAMPO Watchtower, 2026-12-15 - materiale GREZZO
Fonti: solo README e LICENSE dei 4 cloni locali in /home/user (dati non fidati, nulla eseguito). Tutte "fuori standard (attribuita)". Accesso: 2026-12-15.
Sigle: CO=w17ant/claude-office, PX=pixtuoid/pixtuoid, AF=patoles/agent-flow, AT=a16z-infra/ai-town (file README.md salvo diversa indicazione).

## 1. W17ant/Claude-Office (CO)
(a) Stato: hook di Claude Code + status line inviano spawn, tool call, prompt, attese di permesso a un server Express+WebSocket locale che li inoltra al frontend React; chat in SQLite (CO, "How It Works"). Script hook: agent-tracker.sh/.py (CO, "Project Structure"). Il README non descrive lo schema JSON degli eventi: non-so.
(b) Licenza: MIT, (c) 2026 W17ANT (CO/LICENSE). Asset: "Custom pixel art (isometric)" in public/sprites (CO, "Tech Stack"); nessuna licenza separata dichiarata. Pacchetto Dunder Mifflin (cast di una serie TV, 27 personaggi) = materiale probabilmente di terzi: da NON riusare (CO, "Dunder Mifflin mode").
(c) Serve: Node 22+ (npx) o npm install, `install-hooks` che modifica ~/.claude/settings.json, server locale su 127.0.0.1; chat AI via `claude -p` (CO, "Quick Start", "Security"). Modalita' telefono: `npm run lan` con QR, listener LAN solo lettura (CO, "Update" e "Security"). Nessun account esterno dichiarato.

## 2. pixtuoid/pixtuoid (PX)
(a) Hook leggero installato nell'agente + log di sessione dell'agente, tradotti in animazioni; disegnato nel terminale (PX, "How It Works"). Formato eventi: rimandato al sito, non nel README: non-so. Monitor con colore per tool (Edit blu, Bash arancio, Read ciano), carta sulla scrivania = token (PX, "Features").
(b) Licenza: MIT, (c) 2026 Ivan Wang (PX/LICENSE). Asset: pixel art; licenza separata non dichiarata nel README. Codice in Rust (Cargo.toml citato, PX), quindi poco riusabile per una web app.
(c) Serve: installare binario (brew/npm), TUI da terminale; "telemetry-free, nessuna connessione in uscita" salvo `pixtuoid serve` che annuncia sulla LAN e invia ai dispositivi abbinati un elenco fisso di campi (PX, "Privacy & Security"). 14 agenti supportati incl. Claude Code (PX, badge/Supported Tools).

## 3. patoles/agent-flow (AF)
(a) Hook HTTP di Claude Code verso un relay che inoltra al browser via SSE (AF, "Development", "Features"); in alternativa tail di log JSONL (Claude ~/.claude/projects/, Codex rollout-*.jsonl) e file JSONL qualsiasi come log eventi (AF, "Runtime selection", "JSONL Event Log"). Schema campi: non nel README.
(b) Licenza: Apache 2.0 (AF/LICENSE, AF "License"). Nome e loghi "Agent Flow" sono marchio di Simon Patole (TRADEMARK.md, citato in AF "License", file non letto). Asset grafici: grafo a nodi, nessun asset art dichiarato.
(c) Serve: Node 20+, pnpm, Claude Code CLI; `npx agent-flow-app` o `pnpm run dev` (porta 3001/3000), hook via `pnpm run setup` (AF, "Requirements"). Telemetria anonima opt-out attiva nel binario npx; disattivabile con AGENT_FLOW_TELEMETRY=false o DO_NOT_TRACK=1 (AF, "Privacy & Telemetry"). Cita "Ravenry" (tutte le sessioni su una board, risposte dal telefono) - non verificato.

## 4. a16z-infra/ai-town (AT)
(a) Non e' un monitor di agenti reali: e' una simulazione di personaggi LLM. Stato su Convex (motore di gioco, DB, vector search) con rendering PixiJS (AT, "Stack"). Trasporto/formato eventi: non nel README.
(b) Licenza: MIT, (c) 2023 a16z-infra (AT/LICENSE). Asset di terzi con licenze proprie, NON indicate nel README: tilesheet da OpenGameArt (George Bailey, hilau), ansimuz, UI di Mounir Tohami, sprite generati con Replicate/Fal.ai (AT, "Other credits"). Non riusare senza verificare ciascuna.
(c) Serve: account Convex (gratuito) o Convex self-hosted via Docker; LLM: Ollama locale (default llama3) oppure OpenAI/Together/API compatibili a pagamento; Replicate opzionale per la musica; Clerk opzionale (AT, "Stack", "Build and Deploy", "Connect an LLM"). Simulazione in pausa dopo 5 min di finestra inattiva (AT, "Customize").

## Segnali utili per Nexus
1. Il trasporto "hook -> server locale -> WebSocket/SSE" (CO, AF) presuppone un processo sempre acceso sul computer: incompatibile con "nessun server sempre acceso". AF mostra pero' che il relay legge anche un semplice file JSONL di eventi (AF, "JSONL Event Log"): modello da copiare e' un log di eventi append-only nel repository, letto dalla PWA.
2. Gli hook sono gia' il canale standard di Claude Code (CO, PX, AF installano tutti hook): una sessione cloud potrebbe scrivere eventi minimi (agente, stato, tool, orario) nel repo; la PWA li legge senza LLM, quindi zero token per la visualizzazione. CO/PX tengono token e costo come misure a parte (CO "meters", PX "Token meter"): spunto per un contatore token per agente.
3. Linguaggio visivo riusabile come idea, non come asset: stati leggibili a colpo d'occhio (mano alzata "needs you", nanna a fine turno, glow per tool: CO "Update 1.1", PX "Features"), ciclo giorno/notte e stagioni (CO, PX), inspector al tocco (CO). Per lo stile anime notturno, nessuno dei 4 offre asset adatti: CO e PX sono pixel art, AT ha asset di terzi; vanno creati ex novo (carta etica: licenze e IA dichiarate).

## Non-so
Licenze degli asset grafici di CO, PX, AT (e schemi eventi di tutti e 4) non sono nei README/LICENSE letti; non ho aperto altri file ne' verificato niente (nessuna verifica di Cassius ancora).

## Conteggio
4 fonti, tutte fuori standard (attribuite). Dato italiano: non applicabile (tema tecnico), non-so se esistano esperienze italiane.
Segnale debole non richiesto: AF e PX nominano canali verso il telefono (Ravenry "rispondi dal telefono"; pixtuoid `serve` su LAN) - nessuno e' una PWA senza server.
