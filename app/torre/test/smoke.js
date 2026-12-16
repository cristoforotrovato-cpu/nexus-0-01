// Prova automatica della Watchtower (nessuna rete esterna, nessun dato reale).
// Uso: node app/torre/test/smoke.js   -> esce con codice 1 se qualcosa non va.
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const APP = path.join(__dirname, '..', 'prova');
const OUT = path.join(__dirname, 'out');
const DOC = JSON.parse(fs.readFileSync(path.join(__dirname, 'radar-esempio.json')));
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png' };

const server = http.createServer((q, r) => {
  const f = path.join(APP, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(APP) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});

const esiti = [];
const prova = (nome, ok, info = '') => { esiti.push({ nome, ok }); console.log(`${ok ? 'OK  ' : 'NO  '} ${nome}${info ? ' · ' + info : ''}`); };

(async () => {
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}`;
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  const errori = [], esterne = [];
  p.on('pageerror', e => errori.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errori.push(m.text()); });
  // Database finto: il Radar di esempio, nessuna scrittura reale.
  await p.addInitScript(d => { window.claude = { use: async n => n === 'db' ? { doc: x => ({ get: async () => ({ exists: x === 'torre/radar', data: () => d }), set: async () => {} }), collection: () => ({ get: async () => ({ docs: [] }) }) } : null }; }, DOC);
  // Ogni richiesta fuori dall'app viene bloccata e contata.
  await p.route(u => !u.href.startsWith(base) && !/^(data|blob):/.test(u.href), r => { esterne.push(r.request().url()); r.abort(); });

  try {
    await p.goto(base + '/index.html');
    await p.waitForFunction(() => window.__ok === 1, null, { timeout: 30000 }).catch(() => {});
    prova('la scena 3D parte', await p.evaluate(() => window.__ok === 1));
    await p.waitForTimeout(3000);
    await p.screenshot({ path: path.join(OUT, '1-sala.png') });

    await p.click('#rbtn'); await p.waitForTimeout(1000);
    const schede = await p.locator('#rlist .card').count();
    prova('il Radar mostra tutte le schede', schede === DOC.schede.length, `${schede}/${DOC.schede.length}`);
    const chip = p.locator('#rseg button').nth(1);
    const atteso = Number(await chip.locator('small').textContent());
    await chip.click(); await p.waitForTimeout(400);
    const filtrate = await p.locator('#rlist .card').count();
    prova('il filtro per campo funziona', filtrate === atteso && filtrate < schede, `${filtrate} schede`);
    const link = await p.$$eval('#rlist a', a => a.map(x => x.href));
    prova('i link del Radar sono tutti https', link.every(h => h.startsWith('https://')));
    await p.screenshot({ path: path.join(OUT, '2-radar.png') });
    await p.click('#rdone'); await p.waitForTimeout(800);

    for (const id of ['cassius', 'lucien']) {
      await p.click(`[data-a=${id}]`); await p.waitForTimeout(3000);
      prova(`la chiamata a ${id} si apre`, await p.evaluate(() => document.body.classList.contains('incall')));
      await p.click('#cvolto'); await p.waitForTimeout(2500);
      await p.screenshot({ path: path.join(OUT, `3-volto-${id}.png`) });
      await p.click('#cend'); await p.waitForTimeout(1500);
      prova(`la chiamata a ${id} si chiude`, await p.evaluate(() => !document.body.classList.contains('incall')));
    }
  } catch (e) { errori.push('prova interrotta: ' + e.message); }

  prova('nessun errore nella pagina', errori.length === 0, errori.slice(0, 5).join(' | '));
  prova('nessuna richiesta esterna', esterne.length === 0, esterne.slice(0, 5).join(' | '));
  await b.close(); server.close();
  const ko = esiti.filter(x => !x.ok).length;
  console.log(ko ? `\n${ko} prove fallite su ${esiti.length}` : `\nTutte le ${esiti.length} prove superate`);
  process.exit(ko ? 1 : 0);
})();
