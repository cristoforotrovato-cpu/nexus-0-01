// Video di 15 secondi della Watchtower per Instagram (1080x1920, 30 fps), girato sull'app vera con un orologio finto:
// ogni fotogramma avanza il tempo di 1/30 s, così il video è fluido anche se il computer è lento.
// Uso: node app/torre/test/video.js  -> out/watchtower-15s.mp4 (serve ffmpeg). Dati: il Radar di esempio e 2 proposte dimostrative.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');

const APP = path.join(__dirname, '..', 'prova');
const OUT = path.join(__dirname, 'out'), FR = path.join(OUT, 'video-frames');
const DOC = JSON.parse(fs.readFileSync(path.join(__dirname, 'radar-esempio.json')));
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
const FPS = 30, SEC = 15;

const server = http.createServer((q, r) => {
  const f = path.join(APP, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(APP) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});

(async () => {
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}`;
  fs.rmSync(FR, { recursive: true, force: true }); fs.mkdirSync(FR, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 405, height: 720 }, deviceScaleFactor: 8 / 3, isMobile: true, hasTouch: true })).newPage();
  p.on('pageerror', e => console.log('errore:', e.message));

  await p.addInitScript(d => {
    // Orologio finto: performance.now, Date.now, requestAnimationFrame e le animazioni CSS seguono window.__step.
    let now = 0; const rafs = [], starts = new Map(), base = Date.now();
    performance.now = () => now; Date.now = () => base + now;
    window.requestAnimationFrame = cb => { rafs.push(cb); return rafs.length; };
    window.cancelAnimationFrame = () => {};
    window.__step = dt => {
      now += dt; for (const cb of rafs.splice(0)) { try { cb(now); } catch (e) { console.error(e); } }
      for (const a of document.getAnimations()) { if (!starts.has(a)) starts.set(a, now); a.pause(); a.currentTime = now - starts.get(a); }
    };
    // Database finto: il Radar di esempio, un tema, 2 proposte dimostrative.
    const M = new Map([['torre/radar', d], ['torre/temi', { lista: [{ id: 'aiact', nome: 'AI Act', parole: ['AI Act', 'intelligenza artificiale', 'artificial intelligence'] }] }],
      ['decisioni/d1', { tipo: 'ciclo', agente: 'zephyr', titolo: 'Ciclo Standard: «L\'IA corre più delle regole»', testo: 'Dal briefing di oggi: cosa dice l\'AI Act e dove resta il vuoto. Con la verifica di Cassius.', si: 'Avvia', no: 'Scarta', quando: '2026-12-16T08:00:00Z', stato: 'attesa' }],
      ['decisioni/d2', { tipo: 'decisione', agente: 'pascal', titolo: 'Briefing ogni giorno o a giorni alterni?', testo: 'A giorni alterni i token si dimezzano.', si: 'Ogni giorno', no: 'Alterni', quando: '2026-12-16T07:00:00Z', stato: 'attesa' }]]);
    const snap = (k, v) => ({ id: k.split('/').pop(), exists: v !== undefined, data: () => JSON.parse(JSON.stringify(v)) });
    window.claude = { use: async n => n === 'db' ? {
      doc: x => ({ get: async () => snap(x, M.get(x)), set: async v => { M.set(x, JSON.parse(JSON.stringify(v))); } }),
      collection: c => ({ get: async () => ({ docs: [...M].filter(([k]) => k.startsWith(c + '/')).map(([k, v]) => snap(k, v)) }) }) } : null };
  }, DOC);
  await p.route(u => !u.href.startsWith(base) && !/^(data|blob):/.test(u.href), r => r.abort());

  await p.goto(base + '/index.html');
  // Riscaldamento: la sala carica le immagini e parte; il Radar si apre da solo al primo avvio, lo chiudo.
  for (let i = 0; i < 400 && !(await p.evaluate(() => window.__ok === 1)); i++) { await p.evaluate(() => window.__step(33)); await p.waitForTimeout(50); }
  for (let i = 0; i < 60; i++) { await p.evaluate(() => window.__step(33)); await p.waitForTimeout(20); }
  const clic = sel => p.evaluate(s => { const e = document.querySelector(s); if (e) e.click(); return !!e; }, sel);
  await clic('#rdone'); await p.evaluate(() => { document.querySelector('#giro').click(); });
  for (let i = 0; i < 30; i++) await p.evaluate(() => window.__step(33));

  // Le scene, per fotogramma.
  const azioni = {
    84: () => clic('[data-a=cassius]'), 126: () => clic('#cvolto'),
    180: () => clic('#cend'), 186: () => clic('#rbtn'),
    270: () => clic('#rdone'), 274: () => clic('#dbtn'), 318: () => clic('#dlist .card .si'),
    360: () => clic('#ddone'), 364: () => p.evaluate(() => {
      const d = document.createElement('div'); d.id = 'fine';
      d.style.cssText = 'position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;justify-content:center;padding:0 34px;gap:14px;background:linear-gradient(180deg,rgba(11,30,47,.94),rgba(0,9,16,.97));opacity:0;transition:opacity .6s ease';
      d.innerHTML = '<div style="font:600 15px/1 var(--mono);letter-spacing:.14em;color:#00bfff">WATCHTOWER</div><div style="width:56px;height:5px;border-radius:3px;background:#00bfff"></div>'
        + '<div style="font:700 34px/1.12 var(--sans);color:#f2f8fc;margin-top:10px">La sala di comando<br>di Nexus 0.01</div>'
        + '<div style="font:400 17px/1.4 var(--sans);color:rgba(235,245,255,.72)">42 fonti ufficiali · 7 agenti AI<br>1 Direttore umano</div>'
        + '<div style="font:600 15px/1 var(--mono);color:#00bfff;margin-top:22px">&gt; @nexus_0.01<span style="display:inline-block;width:8px;height:16px;background:#00bfff;margin-left:6px;vertical-align:-2px"></span></div>'
        + '<div style="position:absolute;left:34px;right:34px;bottom:40px;font:400 11px/1.4 var(--mono);color:rgba(235,245,255,.5)">REGISTRAZIONE DELL\'APP · AGENTI AI, DIRETTORE UMANO</div>';
      document.body.append(d); requestAnimationFrame(() => { d.style.opacity = '1'; });
    }),
  };
  const rlistScroll = f => p.evaluate(y => { const l = document.querySelector('#rlist'); const s = l && (l.closest('section') || l); if (s) s.scrollTop = y; }, f);
  for (let f = 0; f < FPS * SEC; f++) {
    if (azioni[f]) await azioni[f]();
    if (f >= 222 && f < 266) await rlistScroll((f - 222) * 9);
    await p.evaluate(dt => window.__step(dt), 1000 / FPS);
    await p.screenshot({ path: path.join(FR, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    if (f % 50 === 0) console.log('fotogramma', f);
  }
  await b.close(); server.close();
  const mp4 = path.join(OUT, 'watchtower-15s.mp4');
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(FR, '%04d.jpg'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '18', '-r', String(FPS), '-movflags', '+faststart', mp4]);
  console.log('scritto', mp4);
})();
