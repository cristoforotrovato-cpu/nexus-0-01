// Watchtower · Briefing, in the Nexus house style: night-blue ground, 1 cyan accent, mono labels, a terminal prompt.
// Data: a public JSON in the Nexus repo, written each morning by a scheduled task (3 picks, the count read, the queue count, a daily question).
const URL_DATI = "https://raw.githubusercontent.com/cristoforotrovato-cpu/nexus-0-01/main/briefing/oggi.json";
const APP = "https://claude.ai/artifact/TMFtEqr5JAXMf6RD9xU9bj";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const CYAN = "#00BFFF", INK = "#E8F4FA", GRAY = "#9FB4C2", NIGHT = "#0B1E2F", DEEP = "#000910";
const DAY = 86400000, LEFT = { textAlign: "leading", maxWidth: "infinity", frameAlign: "leading" };
const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: INK, lineLimit: 1, ...o });
const second = (s, font = 15, o = {}) => t(s, font, "regular", { color: GRAY, ...o });
// A mono label in capitals, as in the header of a Nexus slide.
const lab = (s, font = 13, color = GRAY, o = {}) => Text(String(s).toUpperCase(), { font, weight: "semibold", design: "monospaced", color, lineLimit: 1, ...o });
const prompt = (font = 15) => Text(">", { font, weight: "bold", design: "monospaced", color: CYAN, width: font * 0.8, frameAlign: "leading" });
const cursor = font => Rectangle({ fill: CYAN, width: font * 0.5, height: font * 0.95, cornerRadius: 1 });
const rule = (w = 40) => Capsule({ fill: CYAN, width: w, height: 4 });
const root = { containerBackground: { linear: [NIGHT, DEEP], from: "top", to: "bottom" }, tint: CYAN, color: INK, lineGap: 3, padding: 4, ...FULL };
const refreshBtn = (align = "topTrailing") => Button({ action: "refresh", frameAlign: "topTrailing" }, Icon("arrow-clockwise", { label: "Aggiorna", font: 17, color: GRAY, width: 32, height: 32, frameAlign: align }));
// The 11 fields of the Radar: short names for the mono labels.
const CAMPI = { digitale: "Digitale", dati: "Dati", scienza: "Scienza", terra: "Terra", vita: "Vita", salute: "Salute", sviluppo: "Economia", pace: "Pace", diritti: "Diritti", istituzioni: "Istituzioni", cultura: "Cultura" };
const campo = k => CAMPI[k] || "Radar";
const text = v => (typeof v === "string" ? v.trim() : "");
const corta = f => f.split(" · ")[0];
const segnali = n => n === 1 ? "1 segnale" : n + " segnali";
const coda = n => n === 1 ? "1 da decidere" : n + " da decidere";

widget = {
  layout: 2,
  initialState: { at: 0, lette: 0, schede: [], campi: {}, attesa: 0, domanda: "", filo: "" },
  refreshMinutes: 60,
  async load(ctx) {
    const r = await fetch(URL_DATI);
    if (r.status === 404) { ctx.state.at = 0; ctx.state.schede = []; return; }
    if (!r.ok) throw new Error("status " + r.status);
    const d = await r.json(), at = d && typeof d.at === "string" ? Date.parse(d.at) : NaN;
    if (!d || isNaN(at)) throw new Error("bad shape");
    ctx.state.at = at;
    ctx.state.lette = typeof d.lette === "number" ? d.lette : 0;
    ctx.state.attesa = typeof d.attesa === "number" && d.attesa > 0 ? Math.round(d.attesa) : 0;
    ctx.state.domanda = text(d.domanda).slice(0, 90);
    ctx.state.schede = (Array.isArray(d.schede) ? d.schede : []).filter(p => p && text(p.perche) && /^https:\/\//.test(text(p.link))).slice(0, 3)
      .map(p => ({ campo: text(p.campo), fonte: text(p.fonte), perche: text(p.perche), link: text(p.link) }));
    // The Fili: the same cross-source engine as the app (topic names only, no private data).
    ctx.state.filo = (Array.isArray(d.fili) ? d.fili : []).filter(x => x && text(x.nome)).slice(0, 3).map(x => text(x.nome).slice(0, 28)).join(" · ");
    const c = d.campi && typeof d.campi === "object" ? d.campi : {};
    ctx.state.campi = Object.fromEntries(Object.keys(CAMPI).map(k => [k, typeof c[k] === "number" ? c[k] : 0]));
  },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  leftOut: { small: ["refresh"] },
  render(ctx) {
    const f = ctx.family, s = ctx.state, list = s.schede, H = ctx.height;
    const small = f === "small", xl = f === "extraLarge", wide = f === "extraWide";
    const base = { ...root, spacing: 0, align: "leading" };
    const old = s.at > 0 && ctx.now - s.at > 2 * DAY;
    const day = s.at ? new Intl.DateTimeFormat(ctx.locale, { weekday: "short", day: "numeric", month: "short", timeZone: ctx.timeZone }).format(new Date(s.at)) : "";
    const when = z => old ? HStack({ spacing: 4 }, lab("Di", z), Text({ date: s.at, style: "relative", font: z, color: GRAY, lineLimit: 1, fixedSize: true })) : lab(day || "Ogni mattina", z, GRAY);

    // A pick: the cyan prompt, the why, then FIELD · SOURCE in mono. It opens the source.
    const row = (p, h, z, meta) => Link(p.link, HStack({ spacing: 6, height: h, ...LEFT, align: "top" },
      prompt(z),
      VStack({ align: "leading", spacing: 8, ...LEFT },
        t(p.perche, z, "semibold", { lineLimit: 2, ...LEFT }),
        meta ? lab(campo(p.campo) + " · " + corta(p.fonte), 13, GRAY, LEFT) : null)));

    // The top of large and up: the mono strip, the count with the block cursor, the queue, the rule. The strip opens the app.
    const top = (w) => VStack({ align: "leading", spacing: 4, ...LEFT },
      HStack({ spacing: 0, height: 32, ...LEFT }, Link(APP, HStack({ spacing: 0, height: 32 }, lab("Watchtower", 15, CYAN), lab(" · ", 15), s.attesa ? lab("coda " + s.attesa, 15, INK) : when(15))), Spacer({ minLength: 36 })),
      HStack({ spacing: 6, align: "center", height: 41 }, t(list.length ? segnali(list.length) : (s.at ? "Radar calmo" : "In arrivo"), 34, "bold", { accentable: true, contentTransition: "numericText" }), cursor(34)),
      rule(w));

    // The strip of Fili: the threads that cross several sources. It opens the app, where each thread becomes ideas and orders.
    const fili = text(s.filo);
    const filiRow = () => fili ? Link(APP, HStack({ spacing: 8, height: 32, ...LEFT }, lab("Fili", 13, CYAN), t(fili, 13, "semibold", { minScale: 0.8, ...LEFT }))) : null;
    // The new blocks of extra large: new items by field (cyan bars on 1 base line) and the open channel.
    const keys = Object.keys(CAMPI), mx = Math.max(1, ...keys.map(k => s.campi[k] || 0));
    const bars = (w, bh) => VStack({ align: "leading", spacing: 6, ...LEFT },
      lab("Novità per campo", 13, GRAY, LEFT),
      HStack({ spacing: 0, align: "bottom", height: bh, ...LEFT }, keys.map(k => VStack({ spacing: 4, width: w / keys.length },
        Spacer({ minLength: 0 }), t(String(s.campi[k] || 0), 13, "regular", { color: GRAY, monospacedDigit: true }),
        Capsule({ fill: (s.campi[k] || 0) > 0 ? CYAN : { color: INK, opacity: 0.18 }, width: 10, height: Math.max(10, (s.campi[k] || 0) / mx * (bh - 22)), label: campo(k) + " " + (s.campi[k] || 0) })))),
      HStack({ spacing: 0, ...LEFT }, keys.map(k => lab(campo(k).slice(0, 3), 13, GRAY, { width: w / keys.length, textAlign: "center" }))));
    const canale = () => VStack({ align: "leading", spacing: 6, ...LEFT },
      lab("Canale aperto", 13, CYAN, LEFT),
      HStack({ spacing: 6, align: "top", ...LEFT }, prompt(15), t(s.domanda || "La domanda del giorno arriva con il briefing", 15, "regular", { lineLimit: 3, ...LEFT })));

    // No picks: no briefing yet, or a calm morning.
    if (!list.length) {
      const [big, note] = s.at ? ["Radar calmo", "Niente di nuovo oggi"] : ["In arrivo", "Il briefing esce ogni mattina"];
      if (small) return VStack({ ...base, padding: { horizontal: 4, bottom: 4 }, spacing: 6 }, lab("Watchtower", 13, CYAN), rule(32), Spacer(),
        HStack({ spacing: 6 }, t(big, 17, "semibold"), cursor(17)), second(note, 13, { lineLimit: 2, ...LEFT }));
      if (f === "medium") return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 6, ...FULL },
        HStack({ spacing: 0, height: 32, ...LEFT }, lab("Watchtower", 13, CYAN), lab(" · ", 13), when(13)), rule(40), Spacer(),
        HStack({ spacing: 6 }, t(big, 28, "bold", { accentable: true }), cursor(28)), second(note, 15, LEFT)), refreshBtn());
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 16, ...FULL },
        top(56), canale(), Spacer({ minLength: 0 }), xl ? bars(ctx.width - 48, 70) : null), refreshBtn());
    }

    if (small) {
      const h = H - 68;
      const one = p => VStack({ spacing: 4, height: h, ...LEFT },
        Spacer({ minLength: 0 }), t(p.perche, 13, "semibold", { lineLimit: 5, ...LEFT }));
      return VStack({ ...base, padding: { horizontal: 4, bottom: 4 } }, List({ id: "picks", spacing: 0 },
        Header({ height: 32 }, lab("Briefing", 13, CYAN, { weight: "regular", ...LEFT })), list.map(one)));
    }

    if (f === "medium") {
      const rh = (H - 72) / 2;
      const head = Header({ height: 32, padding: { trailing: 32 } }, HStack({ spacing: 0, ...LEFT },
        lab(segnali(list.length), 13, CYAN), lab(s.attesa ? " · coda " + s.attesa : "", 13, GRAY, LEFT)));
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" },
        List({ id: "picks", spacing: 0 }, head, list.map(p => row(p, rh, 13, false))), refreshBtn("trailing"));
    }

    // Large and up: the top, then the 3 picks.
    const rh = xl || wide ? 64 : Math.floor((H - 32 - 88 - 12) / 3);
    const rows = VStack({ align: "leading", spacing: 0, ...LEFT }, list.map(p => row(p, rh, 15, true)));
    if (wide) {
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, HStack({ spacing: 32, align: "top", ...FULL },
        VStack({ align: "leading", spacing: 16, maxWidth: "infinity", maxHeight: "infinity" }, top(56), filiRow(), canale(), Spacer({ minLength: 0 }), fili ? null : bars((ctx.width - 80) / 2, 60)),
        VStack({ align: "leading", spacing: 8, maxWidth: "infinity", maxHeight: "infinity" }, lab("I tre da leggere", 13, GRAY, { height: 32, ...LEFT }), rows, Spacer({ minLength: 0 }))), refreshBtn());
    }
    return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 12, ...FULL },
      top(56), xl ? filiRow() : null, rows, xl && !fili ? bars(ctx.width - 48, 70) : null, xl ? canale() : null, xl ? Spacer({ minLength: 0 }) : null), refreshBtn());
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => VStack({ spacing: 0 }, Icon("broadcast", { font: 15, label: "Briefing" }), Text(String(ctx.state.schede.length), { font: 20, weight: "bold", lineLimit: 1, minScale: 0.6 })),
    rectangular: ctx => VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text("WATCHTOWER", { font: 15, weight: "semibold", design: "monospaced", lineLimit: 1 }),
      Text(ctx.state.schede.length ? segnali(ctx.state.schede.length) : (ctx.state.at ? "Radar calmo" : "Arriva domattina"), { font: 15, lineLimit: 1, minScale: 0.6 }),
      Text(ctx.state.attesa ? coda(ctx.state.attesa) : (ctx.state.filo ? "Filo: " + ctx.state.filo.split(" · ")[0] : ctx.state.schede.length ? campo(ctx.state.schede[0].campo) : "Nexus 0.01"), { font: 15, lineLimit: 1, minScale: 0.6, color: "secondary" })),
    inline: ctx => Text(ctx.state.schede.length ? (ctx.state.attesa ? segnali(ctx.state.schede.length) + " · " + ctx.state.attesa + " in coda" : "Nexus: " + segnali(ctx.state.schede.length)) : "Watchtower Nexus"),
  },
};
