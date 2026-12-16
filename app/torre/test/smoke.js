// Prova automatica della Watchtower (nessuna rete esterna, nessun dato reale).
// Uso: node app/torre/test/smoke.js   -> esce con codice 1 se qualcosa non va.
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const APP = path.join(__dirname, '..', 'prova');
const OUT = path.join(__dirname, 'out');
const DOC = JSON.parse(fs.readFileSync(path.join(__dirname, 'radar-esempio.json')));
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };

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
  // Database finto in memoria: il Radar di esempio, 2 decisioni in attesa, nessun tema. Ricorda le scritture.
  await p.addInitScript(d => {
    const M = window.__db = new Map([['torre/radar', d], ['torre/fili-settimana', { generato: '2026-12-11T18:20Z', letti: 640, fili: [{ nome: 'IA × Regole' }], proposte: [{ tipo: 'paper', titolo: 'Le regole arrivano prima dei dati', filo: 'IA × Regole', perche: 'Prova', passo: 'Mappa delle fonti', agente: 'filo' }, { tipo: 'app', titolo: 'Tracciatore AI Act', filo: 'IA × Regole', perche: 'Prova', passo: 'Prototipo', opportunita: 'Servizio per PMI', confronti: [{ nome: 'Progetto simile', link: 'https://example.org', cosa_prendere: 'metodo (MIT)', cosa_no: 'interfaccia brevettata' }], brevetto: { potenziale: 'basso', perche: 'software in quanto tale', anteriorita: ['https://worldwide.espacenet.com/x'] }, etica: 'nessun dato personale' }] }], ['torre/storia', { giorni: { '2026-12-10': { ia: 3, regole: 2, 'ia+regole': 2 }, '2026-12-11': { ia: 4, regole: 1, 'ia+regole': 1 } } }],
      ['decisioni/prova1', { tipo: 'decisione', agente: 'filo', titolo: 'Prima decisione di prova', testo: 'Testo', quando: '2026-12-16T08:00:00Z', stato: 'attesa' }],
      ['decisioni/prova2', { tipo: 'ciclo', agente: 'zephyr', titolo: 'Seconda proposta di prova', testo: 'Testo', quando: '2026-12-16T07:00:00Z', stato: 'attesa' }]]);
    const snap = (k, v) => ({ id: k.split('/').pop(), exists: v !== undefined, data: () => JSON.parse(JSON.stringify(v)) });
    window.__detto = [];
    const TTS = { speak: async t => { window.__detto.push(Array.isArray(t) ? t.map(x => x.text).join(' ') : String(t)); }, onState() {}, stop() {} };
    delete window.webkitSpeechRecognition; delete window.SpeechRecognition; // come su iPhone: nessun riconoscimento vocale nella pagina
    window.__fired = [];
    const MCP = { listTools: async () => ({ servers: [{ server: 'Claude Code Remote', authStatus: 'connected', tools: [{ name: 'fire_trigger', description: '' }, { name: 'list_triggers', description: '' }] }] }), callTool: async (sv, t, i) => { if (t === 'list_triggers') return { payload: { content: [{ type: 'text', text: JSON.stringify({ triggers: [{ id: 'trig_012jmUicyYeG71Tpp4bpGRwS', enabled: true, last_run: { status: 'SUCCEEDED', fired_at: new Date(Date.now() - 36e5).toISOString() } }, { id: 'trig_01UfgjKZQci4F9tJqq4CYx2S', enabled: true, last_run: { status: 'FAILED', fired_at: new Date(Date.now() - 864e5).toISOString() } }] }) }] } }; window.__fired.push({ sv, t, i }); return { content: [], payload: {} }; } };
    window.claude = { use: async n => n === 'tts' ? TTS : n === 'mcp' ? MCP : n === 'downloads' ? { save: async f => { window.__saved = f; } } : n === 'db' ? {
      doc: x => ({ get: async () => snap(x, M.get(x)), set: async v => { M.set(x, JSON.parse(JSON.stringify(v))); }, delete: async () => { M.delete(x); } }),
      collection: c => ({ get: async () => ({ docs: [...M].filter(([k]) => k.startsWith(c + '/')).map(([k, v]) => snap(k, v)) }) }) } : null };
  }, DOC);
  // Ogni richiesta fuori dall'app viene bloccata e contata.
  await p.route(u => !u.href.startsWith(base) && !/^(data|blob):/.test(u.href), r => { esterne.push(r.request().url()); r.abort(); });

  try {
    await p.goto(base + '/index.html');
    await p.waitForFunction(() => window.__ok === 1, null, { timeout: 30000 }).catch(() => {});
    prova('la scena 3D parte', await p.evaluate(() => window.__ok === 1));
    await p.waitForTimeout(3000);
    // Guida della prima apertura (A4)
    const gv = await p.locator('#guida').isVisible();
    await p.screenshot({ path: path.join(OUT, '13-guida.png') });
    for (let i = 0; i < 5; i++) await p.click('#gn');
    prova('la guida si apre la prima volta e si chiude con «Inizia»', gv && await p.locator('#guida').isHidden() && await p.evaluate(() => localStorage.getItem('nx-guida') === '1'));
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
    // Temi da seguire: aggiungo un tema, le schede che lo citano vengono prima e hanno il loro filtro.
    await p.fill('#temi input', 'Garante, privacy'); await p.click('#temi form button'); await p.waitForTimeout(500);
    const atteseTema = DOC.schede.filter(x => /garante|privacy/i.test(x.titolo + ' ' + x.perche + ' ' + x.fonte)).length;
    const chipTema = p.locator('#rseg button', { hasText: 'I miei temi' });
    prova('un tema nuovo crea il suo filtro', await chipTema.count() === 1 && Number(await chipTema.locator('small').textContent()) === atteseTema, `${atteseTema} schede`);
    await chipTema.click(); await p.waitForTimeout(300);
    prova('il filtro del tema mostra solo le sue schede', await p.locator('#rlist .card').count() === atteseTema && await p.locator('#rlist .card .tt').count() === atteseTema);
    prova('il tema è salvato nel database', await p.evaluate(() => (window.__db.get('torre/temi') || {}).lista?.[0]?.nome === 'Garante'));
    await p.screenshot({ path: path.join(OUT, '2b-temi.png') });
    await p.click('#temi .tm button'); await p.waitForTimeout(300);
    prova('un tema si toglie', await p.evaluate(() => window.__db.get('torre/temi').lista.length === 0) && await chipTema.count() === 0);
    await p.click('#rdone'); await p.waitForTimeout(800);

    // Da decidere: 2 in attesa, un sì viene salvato e si può annullare.
    prova('il badge conta le decisioni in attesa', (await p.textContent('#dbtn b')) === '2');
    await p.click('#dbtn'); await p.waitForTimeout(900);
    await p.screenshot({ path: path.join(OUT, '2c-decidere.png') });
    await p.locator('#dlist .card').first().locator('button.si').click(); await p.waitForTimeout(400);
    prova('il sì è salvato nel database', await p.evaluate(() => window.__db.get('decisioni/prova1').stato === 'si' && !!window.__db.get('decisioni/prova1').deciso));
    prova('dopo il sì ne resta 1 in attesa', (await p.textContent('#dbtn b')) === '1');
    await p.locator('#dlist .card.fatta button').first().click(); await p.waitForTimeout(400);
    prova('una decisione si può annullare', await p.evaluate(() => window.__db.get('decisioni/prova1').stato === 'attesa') && (await p.textContent('#dbtn b')) === '2');
    await p.click('#ddone'); await p.waitForTimeout(800);

    // Ordini: dal pannello e a voce, con «Esegui ora» che avvia la Redazione.
    await p.click('#obtn'); await p.waitForTimeout(600);
    await p.click('#oseg button:first-child'); await p.waitForTimeout(300);
    await p.fill('#olist textarea', 'Ordine di prova dal pannello');
    await p.check('#olist input[type=checkbox]'); await p.click('#olist .of .si');
    await p.waitForFunction(() => [...window.__db.keys()].some(k => k.startsWith('ordini/')) && window.__fired.length > 0, null, { timeout: 10000 }).catch(() => {});
    const o1 = await p.evaluate(() => [...window.__db].filter(([k]) => k.startsWith('ordini/')).map(([, v]) => v));
    prova('il pannello crea un ordine in coda', o1.length === 1 && o1[0].stato === 'coda' && o1[0].agente === 'lucien' && o1[0].tipo === 'ricerca');
    prova('«Esegui ora» avvia la Redazione con l’ordine', await p.evaluate(() => window.__fired.length === 1 && window.__fired[0].t === 'fire_trigger' && /^ORDINE NEXUS \{/.test(window.__fired[0].i.text)));
    await p.screenshot({ path: path.join(OUT, '2d-ordini.png') });
    await p.click('#odone'); await p.waitForTimeout(600);
    // Cassaforte: il backup esce cifrato e si riapre solo con la frase giusta.
    await p.evaluate(() => document.getElementById('vsalva').click());
    await p.fill('#vpw', 'frase di prova lunga'); await p.evaluate(() => document.getElementById('vgo').click()); await p.waitForTimeout(2500);
    const cas = await p.evaluate(async () => { const f = JSON.parse(window.__saved.data); const ub = x => Uint8Array.from(atob(x), c => c.charCodeAt(0));
      const k = async pw => crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: ub(f.salt), iterations: f.giri }, await crypto.subtle.importKey('raw', new TextEncoder().encode(pw), 'PBKDF2', false, ['deriveKey']), { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
      const ok = JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: ub(f.iv) }, await k('frase di prova lunga'), ub(f.dati))));
      let sbagliata = false; try { await crypto.subtle.decrypt({ name: 'AES-GCM', iv: ub(f.iv) }, await k('frase sbagliata!!'), ub(f.dati)); } catch (e) { sbagliata = true; }
      return { chiaro: /ordini|Ordine di prova/.test(window.__saved.data), n: Object.keys(ok.dati).filter(x => x.startsWith('ordini/')).length, sbagliata }; });
    prova('cassaforte: backup cifrato, leggibile solo con la frase', !cas.chiaro && cas.n === 1 && cas.sbagliata, JSON.stringify(cas));
    // Modalità voce: i comandi li capisce l'app, senza AI. Il testo è quello che detterebbe il Direttore.
    const di = async frase => { await p.fill('#t', frase); await p.press('#t', 'Enter'); await p.waitForTimeout(500); return p.evaluate(() => window.__detto.at(-1) || ''); };
    prova('«aiuto» elenca i comandi', /briefing/.test(await di('aiuto')));
    prova('«briefing» legge 3 segnali', /^3 segnali dal Radar/.test(await di('Briefing')));
    prova('«cosa c\'è da decidere» legge la prima voce', /2 voci in attesa\. Prima: Decisione da Filo: Prima decisione di prova/.test(await di("Cosa c'è da decidere?")));
    prova('«sì» a voce registra la decisione', /Registrato sì/.test(await di('Sì.')) && await p.evaluate(() => window.__db.get('decisioni/prova1').stato === 'si'));
    prova('«annulla» a voce la rimette in attesa', /Annullato/.test(await di('annulla')) && await p.evaluate(() => window.__db.get('decisioni/prova1').stato === 'attesa'));
    prova('«ordina a Pascal…» a voce crea l’ordine', /Ordine per Pascal registrato/.test(await di('Ordina a Pascal ricalcola le quote del paper 001')) && await p.evaluate(() => [...window.__db].some(([k, v]) => k.startsWith('ordini/') && v.agente === 'pascal' && v.tipo === 'numeri' && v.via === 'voce')));
    await p.click('#odone').catch(() => {}); await p.waitForTimeout(300);
    // Microfono su iPhone: apre la tastiera, riconosce il testo dettato (parole intere) e invia da solo dopo la pausa.
    await p.click('#mic'); await p.waitForTimeout(300);
    const tast = await p.evaluate(() => document.getElementById('mic').classList.contains('tastiera'));
    await p.evaluate(() => { const t = document.getElementById('t'); t.value = 'briefing'; t.dispatchEvent(new InputEvent('input', { inputType: 'insertText', data: 'briefing' })); });
    await p.waitForTimeout(2600);
    prova('microfono: tastiera e invio automatico dopo la dettatura', tast && /^3 segnali dal Radar/.test(await p.evaluate(() => window.__detto.at(-1) || '')) && await p.evaluate(() => !document.getElementById('mic').classList.contains('tastiera')));
    prova('«passami Cassius» cambia agente', /Cassius/.test(await di('Passami Cassius')) && /Cassius/.test(await p.getAttribute('#t', 'placeholder') || ''));
    await p.evaluate(() => { document.body.classList.remove('open'); }); await p.click('#cend').catch(() => {}); await p.waitForTimeout(1500);

    // Plancia: Oggi, Paper, Studio, Salute
    await p.evaluate(() => document.body.classList.remove('open', 'incall')); await p.waitForTimeout(600);
    await p.click('#pbtn'); await p.waitForTimeout(800);
    await p.waitForFunction(() => { const b = document.querySelector('#plist .tile b'); return b && b.textContent === '2'; }, null, { timeout: 8000 }).catch(() => {});
    const dd = await p.locator('#plist .tile').first().locator('b').textContent();
    prova('la plancia «Oggi» mostra cosa ti aspetta', await p.evaluate(() => document.body.classList.contains('pla')) && dd === '2', `da decidere ${dd}`);
    await p.screenshot({ path: path.join(OUT, '5-plancia-oggi.png') });
    // Gesti (A2): scorro a sinistra sulla Plancia e passo a «Fili»
    const asc = await p.locator('#ascb').count();
    const bx = await p.locator('#plist').boundingBox();
    // Gli eventi del dito sono generati nella pagina: un vero scorrimento dura ~0,2 s, la CI simulerebbe un dito lento.
    await p.evaluate(b => { const t = document.elementFromPoint(b.x + b.width * .85, b.y + 150), o = { bubbles: true, pointerType: 'touch', isPrimary: true, pointerId: 7 };
      t.dispatchEvent(new PointerEvent('pointerdown', { ...o, clientX: b.x + b.width * .85, clientY: b.y + 150 }));
      t.dispatchEvent(new PointerEvent('pointerup', { ...o, clientX: b.x + b.width * .15, clientY: b.y + 155 })); }, bx);
    await p.waitForTimeout(400);
    const selT = await p.locator('#pseg [aria-selected=true]').textContent();
    prova('Gesti: scorrere a sinistra passa alla scheda dopo; «Ascolta il briefing» in Oggi', selT === 'Fili' && asc === 1, `${selT} · asc ${asc}`);
    await p.click('#pseg button:nth-child(2)'); await p.waitForTimeout(400);
    const fili = await p.evaluate(() => window.__fili().map(o => `${o.nome} [${o.fonti.length}f ${o.s.length}s ${o.trend}]`));
    console.log('     fili: ' + fili.join(' · '));
    const nf = await p.locator('#plist .filo').count();
    await p.locator('#plist .filo').first().locator('button', { hasText: 'Approfondisci' }).click(); await p.waitForTimeout(500);
    const fo = await p.evaluate(() => [...window.__db].map(([, v]) => v).find(v => v.agente === 'lucien' && v.via === 'plancia'));
    const st = await p.evaluate(() => Object.keys((window.__db.get('torre/storia') || {}).giorni || {}).length);
    prova('Fili: incroci tra fonti, idee e ordine a Lucien con i link', nf >= 3 && fo && /https:\/\//.test(fo.testo) && st === 3, `${nf} fili, storia ${st} giorni`);
    await p.screenshot({ path: path.join(OUT, '9-plancia-fili.png') });
    const ns = await p.locator('#plist .sett .prop').count();
    await p.locator('#plist .sett details.an summary').first().click(); await p.waitForTimeout(300);
    const an = await p.locator('#plist .sett details.an').first().textContent();
    await p.locator('#plist .sett .prop').nth(1).locator('button').first().click(); await p.waitForTimeout(500);
    const zs = await p.evaluate(() => [...window.__db].map(([, v]) => v).find(v => v.via === 'zephyr-settimana'));
    prova('Fili della settimana: le proposte di Zephyr diventano ordini', ns === 2 && zs && zs.agente === 'zephyr' && zs.tipo === 'idee' && /brevetto basso/.test(an) && /Non si prende/.test(an), `${ns} proposte`);
    // Mappa dei fili (C2): un tema si tocca e mostra i suoi segnali
    const nn = await p.locator('#plist .mp .nd').count();
    // Mappa nel tempo: il cursore porta indietro nei giorni, «Ripercorri la settimana» torna fino a oggi
    const g0 = await p.locator('#plist .mpg').textContent();
    await p.$eval('#plist .mpt input', e => { e.value = 0; e.dispatchEvent(new Event('input', { bubbles: true })); }); await p.waitForTimeout(200);
    const g1 = await p.locator('#plist .mpg').textContent(), ng = await p.$eval('#plist .mpt input', e => +e.max + 1);
    await p.locator('#plist .mpt button').click(); await p.waitForTimeout(900 * ng + 600);
    const g2 = await p.locator('#plist .mpg').textContent();
    prova('Mappa nel tempo: cursore sui giorni e «Ripercorri la settimana»', g0 === 'oggi' && g1 !== 'oggi' && g2 === 'oggi' && ng >= 2, `${ng} giorni · ${g1} → ${g2}`);
    await p.locator('#plist .mp').screenshot({ path: path.join(OUT, '14-mappa.png') });
    await p.locator('#plist .mp .nd').first().click(); await p.waitForTimeout(400);
    const pqv = await p.inputValue('#pq'), rr = await p.locator('#plist .cr').count();
    await p.fill('#pq', ''); await p.waitForTimeout(400);
    prova('Mappa dei fili: i temi del radar e i loro segnali con un tocco', nn >= 3 && /^#/.test(pqv) && rr >= 1, `${nn} temi, ${pqv}: ${rr}`);
    // Banco delle opportunità: dalla proposta di Zephyr al banco, avanza di stadio, ordine a Cassius
    await p.locator('#plist .sett .prop').first().locator('button', { hasText: 'Nel banco' }).click(); await p.waitForTimeout(400);
    await p.click('#pseg button:nth-child(3)'); await p.waitForTimeout(400);
    await p.fill('#plist .bnf input', 'Atlante delle regole IA'); await p.locator('#plist .bnf button').click(); await p.waitForTimeout(500);
    const nb = await p.locator('#plist .bn').count();
    const card = p.locator('#plist .bn', { hasText: 'Atlante delle regole IA' });
    await card.locator('button', { hasText: 'Ordine a' }).click(); await p.waitForTimeout(400);
    await card.locator('button', { hasText: 'Avanza a Verifica' }).click(); await p.waitForTimeout(500);
    const bk = await p.evaluate(() => [...window.__db].filter(([k]) => k.startsWith('banco/')).map(([, v]) => v));
    const bo = await p.evaluate(() => [...window.__db].map(([, v]) => v).find(v => v.via === 'plancia' && v.agente === 'cassius' && /Banco/.test(v.testo || '')));
    prova('Banco: le idee entrano, avanzano di stadio e partono gli ordini', nb === 2 && bk.length === 2 && bk.some(x => x.stadio === 'verifica') && bo, `${nb} idee`);
    await p.screenshot({ path: path.join(OUT, '12-plancia-banco.png') });
    // Cerca ovunque
    await p.fill('#pq', 'regole atlante'); await p.waitForTimeout(500);
    const rc = await p.locator('#plist .cr').allTextContents();
    await p.fill('#pq', 'zzqx'); await p.waitForTimeout(500);
    const vu = await p.locator('#plist .vuoto').count();
    await p.fill('#pq', ''); await p.waitForTimeout(400);
    prova('Cerca ovunque: trova nel banco e negli ordini, «niente» quando non c’è', rc.length >= 2 && rc.some(t => /^Banco/.test(t)) && rc.some(t => /^Ordine/.test(t)) && vu === 1, `${rc.length} risultati`);
    await p.click('#pseg button:nth-child(4)'); await p.waitForTimeout(400);
    const np = await p.locator('#plist article').count();
    const o0 = await p.evaluate(() => [...window.__db.keys()].filter(k => k.startsWith('ordini/')).length);
    await p.locator('#plist article').first().locator('button', { hasText: 'Fai verificare' }).click(); await p.waitForTimeout(500);
    const ov = await p.evaluate(() => [...window.__db].filter(([k]) => k.startsWith('ordini/')).map(([, v]) => v).find(v => v.via === 'plancia' && v.agente === 'cassius' && /paper\//.test(v.testo)));
    prova('Paper: le schede e «Fai verificare» manda l’ordine a Cassius', np >= 3 && ov && ov.agente === 'cassius' && /paper\//.test(ov.testo), `${np} schede`);
    await p.screenshot({ path: path.join(OUT, '6-plancia-paper.png') });
    await p.click('#pseg button:nth-child(5)'); await p.waitForTimeout(1200);
    const imgs = await p.evaluate(() => [...document.querySelectorAll('#plist .sv img')].length);
    await p.evaluate(() => { const v = document.querySelector('#plist .sv'); v.scrollLeft = v.clientWidth * 2; }); await p.waitForTimeout(500);
    const sn = await p.locator('#plist .sn').first().textContent();
    await p.locator('#plist .car button', { hasText: 'Nota su questa slide' }).click();
    await p.fill('#plist .car .nota input', 'numero più grande'); await p.locator('#plist .car .nota button').click(); await p.waitForTimeout(500);
    const nv = await p.evaluate(() => [...window.__db].map(([, v]) => v).find(v => v.agente === 'vesper' && v.via === 'plancia'));
    prova('Studio: le slide scorrono e la nota va a Vesper', imgs >= 7 && /^3\//.test(sn) && nv && /slide 3/.test(nv.testo), sn);
    await p.screenshot({ path: path.join(OUT, '7-plancia-studio.png') });
    await p.click('#pseg button:nth-child(7)'); await p.waitForTimeout(800);
    const sal = await p.locator('#plist').textContent();
    const rb = p.locator('#plist article').first().locator('.ac button').first();
    await rb.click(); const n1 = await p.evaluate(() => window.__fired.filter(f => f.t === 'fire_trigger').length); await rb.click(); await p.waitForTimeout(300);
    const n2 = await p.evaluate(() => window.__fired.filter(f => f.t === 'fire_trigger').length);
    prova('Salute: stato delle attività e rilancio con conferma', /non riuscito/.test(sal) && /Regolare/.test(sal) && n2 === n1 + 1, `fire ${n1}→${n2}`);
    await p.screenshot({ path: path.join(OUT, '8-plancia-attivita.png') });
    // Salute personale: import dal Comando rapido (righe JSON e CSV), grafici, nessun dato fuori dal database privato
    await p.click('#pseg button:nth-child(8)'); await p.waitForTimeout(600);
    const gg = k => { const d = new Date(Date.now() - k * 864e5); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
    const jl = [0, 1, 2].map(k => JSON.stringify({ data: gg(k), passi: 8000 + k * 500, riposo: 58 + k, hrv: 45, sonno: '7,2', kcal: 520, esercizio: 34 })).join('\n');
    await p.setInputFiles('#plist input[type=file]', { name: 'salute.jsonl', mimeType: 'text/plain', buffer: Buffer.from(jl) }); await p.waitForTimeout(800);
    await p.setInputFiles('#plist input[type=file]', { name: 'vecchi.csv', mimeType: 'text/csv', buffer: Buffer.from(`data;steps;resting_hr\n${gg(3).split('-').reverse().join('/')};12000;61\nnon-una-data;5;5\n${gg(4)};999999;60`) }); await p.waitForTimeout(800);
    const sk = await p.evaluate(() => [...window.__db.keys()].filter(k => k.startsWith('salute/')).sort());
    const tl = await p.locator('#plist .tile.met').count();
    const big = await p.evaluate(() => [...window.__db].filter(([k]) => k.startsWith('salute/')).some(([, v]) => v.passi > 100000));
    prova('Salute: importa righe JSON e CSV, scarta i valori impossibili, mostra le medie', sk.length === 5 && tl === 6 && !big, `${sk.length} giorni, ${tl} misure`);
    await p.screenshot({ path: path.join(OUT, '10-plancia-salute.png') });
    // Incroci: 30 giorni sintetici con sonno e variabilità legati
    const jl30 = Array.from({ length: 30 }, (_, k) => { const so = 6 + (k * 37 % 11) / 4; return JSON.stringify({ data: gg(k), sonno: so, hrv: Math.round(20 + so * 5), passi: 7000 + (k * 53 % 17) * 200 }); }).join('\n');
    await p.setInputFiles('#plist input[type=file]', { name: 'mese.jsonl', mimeType: 'text/plain', buffer: Buffer.from(jl30) }); await p.waitForTimeout(1200);
    await p.click('#pseg button:nth-child(6)'); await p.waitForTimeout(800);
    const xr = await p.locator('#plist .xr').textContent();
    const forti = await p.locator('#plist .xb2').count();
    prova('Incroci: grafico di due serie, legame e incroci più forti', /r = (0,9|1,00)/.test(xr) && forti >= 1 && await p.locator('#plist svg.x2 path').count() === 2, `${xr}, ${forti} incroci`);
    await p.screenshot({ path: path.join(OUT, '11-plancia-incroci.png') });
    const hb = await p.locator('#pla .hd h2').boundingBox();
    await p.mouse.move(hb.x + 20, hb.y + 10); await p.mouse.down(); await p.mouse.move(hb.x + 20, hb.y + 170, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(600);
    prova('Gesti: trascinare giù il titolo chiude la Plancia', !(await p.evaluate(() => document.body.classList.contains('pla'))));
    // Briefing in cuffia: legge fili e radar, mai la salute
    const br = await di('leggimi il briefing');
    prova('«leggimi il briefing»: la voce legge il briefing senza dati di salute', /Direttore/.test(br) && /fili di oggi/i.test(br) && !/passi|sonno|hrv|riposo|kcal/i.test(br));
    // Senza rete (D1): resta l'ultima copia, mai la salute
    await p.context().setOffline(true); await p.waitForTimeout(300); await p.click('#pbtn'); await p.waitForTimeout(500);
    const rete = await p.locator('#rete').textContent();
    const cache = await p.evaluate(() => localStorage.getItem('nx-cache') || '');
    // Ordini senza rete: restano in coda sul telefono e partono al ritorno della rete
    const nOrd = () => p.evaluate(() => [...window.__db.keys()].filter(k => k.startsWith('ordini/')).length);
    const q0 = await nOrd();
    await di('ordina a Lucien cerca i dati Istat sul lavoro dei giovani'); await p.waitForTimeout(300);
    const inCoda = await p.evaluate(() => JSON.parse(localStorage.getItem('nx-coda') || '[]').length), q1 = await nOrd(), rete2 = await p.locator('#rete').textContent();
    await p.context().setOffline(false); await p.waitForTimeout(1500);
    await p.evaluate(() => document.body.classList.remove('open', 'incall')); await p.waitForTimeout(400);
    const q2 = await nOrd(), dopo = await p.evaluate(() => JSON.parse(localStorage.getItem('nx-coda') || '[]').length);
    prova('Ordini senza rete: in coda sul telefono, partono da soli al ritorno della rete', inCoda === 1 && q1 === q0 && /1 in attesa/.test(rete2) && q2 === q0 + 1 && dopo === 0, `${q0}→${q1}→${q2}, coda ${inCoda}→${dopo}`);
    prova('Senza rete: avviso e copia locale, senza dati di salute', /Senza rete/.test(rete) && cache.length > 1000 && !/"(passi|hrv|sonno)"/.test(cache), `${Math.round(cache.length / 1024)} KB`);
    // Salute in Oggi: riga privata con la tendenza, si nasconde con l'occhio
    if (!(await p.evaluate(() => document.body.classList.contains('pla')))) { await p.click('#pbtn'); await p.waitForTimeout(400); }
    await p.click('#pseg button:nth-child(1)'); await p.waitForTimeout(800);
    const so = await p.locator('#plist .riga.sal').textContent();
    await p.screenshot({ path: path.join(OUT, '16-oggi-salute.png') });
    await p.locator('#plist .riga.sal .occhio').click(); await p.waitForTimeout(300);
    const sn2 = await p.locator('#plist .riga.sal').textContent();
    await p.locator('#plist .riga.sal .occhio').click(); await p.waitForTimeout(300);
    prova('Salute in Oggi: tendenza della settimana, nascondibile', /Sonno/.test(so) && /Passi/.test(so) && /Nascosta/.test(sn2), so.slice(0, 80));
    prova('«paper» a voce apre la plancia', /paper/i.test(await di('paper')) && await p.evaluate(() => document.body.classList.contains('pla')));
    await p.click('#pldone'); await p.waitForTimeout(400);
    // Risparmio energetico manuale
    await p.evaluate(() => document.body.classList.remove('open', 'incall')); await p.waitForTimeout(400);
    await p.click('#more'); await p.click('#eco');
    const eco = await p.waitForFunction(() => /risparmio/.test(document.getElementById('perf').textContent), null, { timeout: 15000 }).then(() => true, () => false);
    prova('risparmio energetico: si accende dal menu', eco && await p.getAttribute('#eco', 'aria-pressed') === 'true');
    await p.click('#eco'); await p.evaluate(() => document.body.classList.remove('menu', 'open')); await p.waitForTimeout(800);
    // Blocco con codice (D2)
    await p.click('#more'); await p.click('#lck'); await p.waitForTimeout(200);
    await p.keyboard.type('123456'); await p.waitForTimeout(200); await p.keyboard.type('123456'); await p.waitForTimeout(1500);
    const lk = await p.evaluate(() => !!localStorage.getItem('nx-lock'));
    await p.evaluate(() => { document.body.classList.remove('menu'); window.__blocca(); }); await p.waitForTimeout(300);
    const bv = await p.locator('#blocco').isVisible();
    await p.screenshot({ path: path.join(OUT, '15-blocco.png') });
    await p.keyboard.type('000000'); await p.waitForTimeout(1500);
    const er = await p.locator('#bm').textContent();
    await p.keyboard.type('123456'); await p.waitForTimeout(1500);
    const sb = await p.locator('#blocco').isHidden();
    await p.click('#more'); await p.click('#lck'); await p.waitForTimeout(200); await p.keyboard.type('123456'); await p.waitForTimeout(1500);
    const tolto = await p.evaluate(() => !localStorage.getItem('nx-lock'));
    await p.evaluate(() => document.body.classList.remove('menu', 'open')); await p.waitForTimeout(300);
    prova('Blocco con codice: si imposta, rifiuta il codice errato, si apre e si toglie', lk && bv && /errato/.test(er) && sb && tolto, er);

    for (const id of ['cassius', 'lucien', 'vesper']) {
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
