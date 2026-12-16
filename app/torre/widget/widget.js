// Watchtower · Briefing: the 3 picks of the morning from the Nexus Radar. Data: a public JSON in the Nexus repo, written each morning by a scheduled task.
const URL_DATI = "https://raw.githubusercontent.com/cristoforotrovato-cpu/nexus-0-01/refs/heads/claude/ecstatic-thompson-uwb596/app/torre/briefing/oggi.json";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o = {}) => Button({ action, args }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o })),
    quiet: (label, action, args, o = {}) => Button({ action, args }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o })),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    tile: (name, o = {}) => Icon(name, { font: 20, color: accent, width: 36, height: 36, background: well, cornerRadius: 12, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    chip: (value, font = 15, o = {}) => t(value, font, "bold", { color: ground, background: accent, cornerRadius: 10, height: 36, padding: { horizontal: 8 }, ...o }),
    box: (o, ...kids) => VStack({ align: "leading", spacing: 6, padding: 12, background: well, cornerRadius: 16, ...o }, kids),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const CYAN = "#00BFFF", INK = "#E8F4FA";
const { t, second, round, well, root } = system({ ground: "#0B1520", well: "#16242F", ink: INK, gray: "#E8F4FAB3", accent: CYAN, muted: "#E8F4FA8C" });
const DAY = 86400000, LEFT = { textAlign: "leading", maxWidth: "infinity", frameAlign: "leading" };
// The 11 fields of the Radar, with their color (the same as in the app).
const CAMPI = { digitale: ["Digitale e IA", "#64D2FF"], dati: ["Dati", "#8E8CFF"], scienza: ["Scienza", "#BF5AF2"], terra: ["Terra", "#FF9F0A"], vita: ["Vita", "#30D158"], salute: ["Salute", "#FF375F"], sviluppo: ["Economia", "#FFD60A"], pace: ["Pace e guerra", "#FF453A"], diritti: ["Diritti", "#FF9FB2"], istituzioni: ["Istituzioni", "#C9A97E"], cultura: ["Cultura", "#66D4CF"] };
const campo = k => CAMPI[k] || CAMPI.digitale;
const text = v => (typeof v === "string" ? v.trim() : "");
const nPicks = n => n === 1 ? "1 da leggere" : n + " da leggere";
const corta = f => f.split(" · ")[0];   // "Parlamento europeo · Comunicati" -> "Parlamento europeo"

// The motif: a radar sweep. Rings and a cyan wedge, 1 dot per pick in its field color.
const sweep = (S, list) => ZStack({ width: S, height: S },
  Circle({ stroke: { color: INK, opacity: 0.16 }, lineWidth: 1.5, width: S, height: S }),
  Circle({ stroke: { color: INK, opacity: 0.16 }, lineWidth: 1.5, width: S * 0.56, height: S * 0.56 }),
  Path({ d: [["M", 0.5, 0.5], ["L", 0.75, 0.067], ["A", 0.5, 0.5, 0.5, 300, 360], ["Z"]], fill: { color: CYAN, opacity: 0.35 }, width: S, height: S }),
  Circle({ fill: CYAN, width: S * 0.08, height: S * 0.08 }),
  list.slice(0, 3).map((p, i) => { const a = [330, 200, 100][i] * Math.PI / 180, r = S * [0.38, 0.33, 0.4][i]; return Circle({ fill: campo(p.campo)[1], width: S * 0.13, height: S * 0.13, offset: { x: Math.cos(a) * r, y: Math.sin(a) * r }, label: campo(p.campo)[0] }); }));

widget = {
  layout: 2,
  initialState: { at: 0, lette: 0, schede: [], campi: {} },
  refreshMinutes: 60,
  async load(ctx) {
    const r = await fetch(URL_DATI);
    if (r.status === 404) { ctx.state.at = 0; ctx.state.schede = []; return; }
    if (!r.ok) throw new Error("status " + r.status);
    const d = await r.json(), at = d && typeof d.at === "string" ? Date.parse(d.at) : NaN;
    if (!d || isNaN(at)) throw new Error("bad shape");
    ctx.state.at = at;
    ctx.state.lette = typeof d.lette === "number" ? d.lette : 0;
    ctx.state.schede = (Array.isArray(d.schede) ? d.schede : []).filter(p => p && text(p.perche) && /^https:\/\//.test(text(p.link))).slice(0, 3)
      .map(p => ({ campo: text(p.campo), fonte: text(p.fonte), perche: text(p.perche), link: text(p.link) }));
    const c = d.campi && typeof d.campi === "object" ? d.campi : {};
    ctx.state.campi = Object.fromEntries(Object.keys(CAMPI).map(k => [k, typeof c[k] === "number" ? c[k] : 0]));
  },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  leftOut: { small: ["refresh"] },
  render(ctx) {
    const f = ctx.family, s = ctx.state, list = s.schede, H = ctx.height;
    const small = f === "small", tall = f === "large" || f === "extraLarge" || f === "extraWide", xl = f === "extraLarge", wide = f === "extraWide";
    const base = { ...root, spacing: 0, align: "leading" };
    const old = s.at > 0 && ctx.now - s.at > 2 * DAY;
    const day = s.at ? new Intl.DateTimeFormat(ctx.locale, { weekday: "short", day: "numeric", month: "short", timeZone: ctx.timeZone }).format(new Date(s.at)) : "";
    const meta = z => HStack({ spacing: 4, height: z * 1.2, maxWidth: "infinity" }, old ? [second("Di", z), Text({ date: s.at, style: "relative", font: z, color: "#E8F4FAB3", lineLimit: 1, ...LEFT })] : second(day || "Briefing", z, LEFT));
    const refresh = round("arrow-clockwise", "Aggiorna", "refresh", {}, { frameAlign: f === "medium" && s.schede.length ? "trailing" : "topTrailing" });

    // No picks: no briefing yet, or a morning with nothing new.
    if (!list.length) {
      const [big, note] = s.at ? ["Niente di nuovo", "Radar tranquillo"] : ["In arrivo", "Ogni mattina"];
      const words = VStack({ align: "leading", spacing: 4, ...LEFT }, small ? null : meta(15), t(big, small ? 17 : 20, "semibold", LEFT), second(note, small ? 13 : 15, LEFT));
      if (f === "medium") return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, HStack({ spacing: 16, ...FULL }, sweep(96, []), words), refresh);
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 0, ...FULL, padding: { top: small ? 4 : 0 } },
        sweep(small ? 52 : 140, []), Spacer(), words), small ? null : refresh);
    }

    // A pick: field dot and word, the why in Italian, the source. It opens the source.
    const row = (p, h, z, meta2) => Link(p.link, HStack({ spacing: 10, height: h, ...LEFT, align: "center" },
      Circle({ fill: campo(p.campo)[1], width: 10, height: 10, label: campo(p.campo)[0] }),
      VStack({ align: "leading", spacing: 6, ...LEFT },
        t(p.perche, z, "semibold", { lineLimit: 2, ...LEFT }),
        meta2 ? second(campo(p.campo)[0] + " · " + corta(p.fonte), 13, LEFT) : null)));
    const head = Header({ height: 32, padding: { trailing: small ? 0 : 32 } }, t(small ? "Briefing" : nPicks(list.length), small ? 15 : 17, "semibold", LEFT));

    if (small) {
      const h = H - 68;
      const one = p => VStack({ spacing: 0, height: h, ...LEFT },
        HStack({ spacing: 6 }, Circle({ fill: campo(p.campo)[1], width: 9, height: 9 }), second(campo(p.campo)[0], 13, LEFT)),
        t(p.perche, 13, "semibold", { lineLimit: 4, ...LEFT, padding: { top: 4 } }), Spacer({ minLength: 0 }));
      return VStack({ ...base, padding: { horizontal: 4, bottom: 4 } }, List({ id: "picks", spacing: 0 }, head, list.map(one)));
    }

    if (f === "medium") {
      const top = old, rh = (H - (top ? 98 : 72)) / 2;
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 6, ...FULL },
        top ? meta(13) : null, List({ id: "picks", spacing: 0 }, head, list.map(p => row(p, rh, 13, false)))), refresh);
    }

    // Large and up: the sweep and the count on top, then the 3 picks.
    const S = wide ? 112 : 92;
    const top = HStack({ spacing: 16, height: S, ...LEFT }, sweep(S, list), VStack({ align: "leading", spacing: 2, ...LEFT, padding: { trailing: 28 } },
      meta(15), t(list.length === 1 ? "1 scheda" : list.length + " schede", 34, "bold", { accentable: true, contentTransition: "numericText", ...LEFT }),
      second(s.lette ? "su " + s.lette + " novità" : "dal Radar", 15, LEFT)));
    const rh = xl ? 66 : 68;
    const rows = VStack({ align: "leading", spacing: 0, ...LEFT, padding: { top: 12 } }, list.map(p => row(p, rh, 15, true)));
    // The new block of extra large: today's new items by field, as bars on 1 base line.
    const keys = Object.keys(CAMPI), mx = Math.max(1, ...keys.map(k => s.campi[k] || 0));
    const bars = (w, bh) => VStack({ align: "leading", spacing: 8, ...LEFT },
      t("Novità di oggi per campo", 15, "semibold", LEFT),
      HStack({ spacing: 0, align: "bottom", height: bh, ...LEFT }, keys.map(k => VStack({ spacing: 4, width: w / keys.length },
        Spacer({ minLength: 0 }), t(String(s.campi[k] || 0), 13, "regular", { color: "#E8F4FAB3", monospacedDigit: true }),
        Capsule({ fill: (s.campi[k] || 0) > 0 ? campo(k)[1] : { color: INK, opacity: 0.2 }, width: 12, height: Math.max(12, (s.campi[k] || 0) / mx * (bh - 24)), label: campo(k)[0] + " " + (s.campi[k] || 0) })))),
      HStack({ spacing: 0, ...LEFT }, keys.map(k => second(campo(k)[0].slice(0, 3), 13, { width: w / keys.length, textAlign: "center", lineLimit: 1 }))));
    if (wide) {
      return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, HStack({ spacing: 32, align: "top", ...FULL },
        VStack({ align: "leading", spacing: 0, maxWidth: "infinity", maxHeight: "infinity" }, top, Spacer({ minLength: 0 }), bars((ctx.width - 80) / 2, 130)),
        VStack({ align: "leading", spacing: 0, maxWidth: "infinity", maxHeight: "infinity" }, t("I tre da leggere", 17, "semibold", { height: 32, ...LEFT }), rows, Spacer({ minLength: 0 }))), refresh);
    }
    return ZStack({ ...base, padding: { horizontal: 4, bottom: 4 }, align: "topTrailing" }, VStack({ align: "leading", spacing: 0, ...FULL },
      top, rows, xl ? Spacer({ minLength: 16 }) : Spacer({ minLength: 0 }), xl ? bars(ctx.width - 48, 120) : null), refresh);
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => VStack({ spacing: 0 }, Icon("broadcast", { font: 15, label: "Briefing" }), Text(String(ctx.state.schede.length), { font: 20, weight: "bold", lineLimit: 1, minScale: 0.6 })),
    rectangular: ctx => VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text("Briefing Nexus", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(ctx.state.schede.length ? nPicks(ctx.state.schede.length) : (ctx.state.at ? "Niente di nuovo" : "Arriva domattina"), { font: 15, lineLimit: 1, minScale: 0.6 }),
      Text(ctx.state.schede.length ? campo(ctx.state.schede[0].campo)[0] : "Radar", { font: 15, lineLimit: 1, minScale: 0.6, color: "secondary" })),
    inline: ctx => Text(ctx.state.schede.length ? "Briefing: " + nPicks(ctx.state.schede.length) : "Briefing Nexus"),
  },
};
