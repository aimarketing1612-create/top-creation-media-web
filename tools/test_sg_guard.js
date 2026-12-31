// Singapore price guard tests (tools/sg_guard.py). Run after `python3 tools/build_site.py`:
//   TEST_PORT=8796 node tools/test_sg_guard.js
// (d) static: both vercel.json files have a 307 SG redirect for every guarded page, to a page that exists, no loops.
// (e) static: no Singapore page contains RM or MYR.
// (a) browser, /api/geo says SG: every guarded page (en, zh, ms) ends on its Singapore page, query and hash kept,
//     no RM in the final page, and the prices stay hidden while the answer is on its way.
// (b) /api/geo says MY: no redirect, RM prices visible.
// (c) /api/geo fails or is slow: no redirect, prices visible at once (failure) or after at most 1.5 s (slow).
// The server layer itself (Vercel's x-vercel-ip-country) cannot run here: it is checked statically in (d).
const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'deploy');
const PORT = +(process.env.TEST_PORT || 8796);
const BASE = `http://127.0.0.1:${PORT}`;
const MAP = JSON.parse(execFileSync('python3', ['-c', 'import json, sg_guard; print(json.dumps(sg_guard.guard_map()))'], { cwd: __dirname }).toString());
const url = s => '/' + s;
const fileOf = s => s === '' ? 'index.html' : s === 'zh' ? 'zh/index.html' : s + '.html';
const fails = [];
const check = (ok, msg) => { if (!ok) fails.push(msg); };

// ---- (d) static: vercel.json
for (const vf of [path.join(OUT, 'vercel.json'), path.join(ROOT, 'vercel.json')]) {
  let v;
  try { v = JSON.parse(fs.readFileSync(vf, 'utf8')); } catch (e) { check(false, `${vf} is not valid JSON`); continue; }
  const geo = (v.redirects || []).filter(r => (r.has || []).some(h => h.type === 'header' && h.key === 'x-vercel-ip-country'));
  const bySrc = new Map(geo.map(r => [r.source, r]));
  check(geo.every(r => r.has.length === 1 && r.has[0].value === 'SG' && r.permanent === false && !('statusCode' in r)), `${vf}: a geo rule is not a temporary SG-only redirect`);
  for (const [my, sg] of Object.entries(MAP)) {
    const srcs = my === '' ? ['/', '/index', '/index.html'] : my === 'zh' ? ['/zh', '/zh/', '/zh/index', '/zh/index.html'] : [url(my), url(my) + '/', url(my) + '.html'];
    for (const s of srcs) {
      const r = bySrc.get(s);
      check(r && r.destination === url(sg), `${path.basename(path.dirname(vf))}/vercel.json: no SG redirect ${s} -> ${url(sg)}`);
    }
    check(fs.existsSync(path.join(OUT, fileOf(sg))), `destination ${url(sg)} is not a built page`);
  }
  for (const r of geo) {
    check(!bySrc.has(r.destination) && !bySrc.has(r.destination + '/') && !/[:*(]/.test(r.destination), `${vf}: ${r.source} -> ${r.destination} can loop or is not a fixed page`);
    check(/^\/(zh\/)?sg(\/|$)/.test(r.destination), `${vf}: ${r.source} leads outside the Singapore edition (${r.destination})`);
    check(!/^\/(zh\/)?sg(\/|$)|^\/(api|assets)\//.test(r.source), `${vf}: geo rule on a Singapore page, the API or an asset (${r.source})`);
  }
  // nothing that sits before the geo rules may catch a guarded page first (only host redirects and renamed pages do)
  const before = (v.redirects || []).slice(0, v.redirects.indexOf(geo[0]));
  for (const r of before) check((r.has || []).some(h => h.type === 'host') || !bySrc.has(r.source), `${vf}: ${r.source} is redirected before its geo rule`);
}

// ---- (e) static: Singapore pages are clean
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
const sgFiles = walk(OUT).filter(f => /^(zh\/)?sg(\.html|\/)/.test(path.relative(OUT, f)) && f.endsWith('.html'));
check(sgFiles.length >= 10, `only ${sgFiles.length} Singapore pages found`);
for (const f of sgFiles) {
  const h = fs.readFileSync(f, 'utf8');
  const m = h.match(/.{0,30}(RM\s?\d|>RM<|MYR).{0,20}/);
  check(!m, `${path.relative(OUT, f)} contains ringgit: ${m && m[0]}`);
}

// ---- browser tests
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.json': 'application/json' };
const server = http.createServer((req, res) => {   // static files with Vercel's cleanUrls
  let u = decodeURIComponent(req.url.split('?')[0]);
  if (u.endsWith('.html')) { res.writeHead(308, { Location: u === '/index.html' ? '/' : u.slice(0, -5) }); return res.end(); }
  let f = u === '/' ? '/index.html' : u;
  if (f.endsWith('/')) f += 'index.html';
  if (!path.extname(f) && fs.existsSync(path.join(OUT, f + '.html'))) f += '.html';
  else if (!path.extname(f) && fs.existsSync(path.join(OUT, f, 'index.html'))) f += '/index.html';
  const fp = path.join(OUT, f);
  if (!fp.startsWith(OUT) || !fs.existsSync(fp) || fs.statSync(fp).isDirectory()) { res.writeHead(404); return res.end('404'); }
  res.writeHead(200, { 'Content-Type': types[path.extname(fp)] || 'application/octet-stream' });
  fs.createReadStream(fp).pipe(res);
}).listen(PORT, '127.0.0.1');

const RM = /RM\s?\d/;
async function ctx(browser, geo) {   // geo: 'SG' | 'MY' | 'fail' | {slow: ms, country}
  const c = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  await c.route('**/api/geo', async route => {
    if (geo === 'fail') return route.abort();
    if (typeof geo === 'object') { await new Promise(r => setTimeout(r, geo.slow)); return route.fulfill({ json: { country: geo.country } }).catch(() => {}); }
    return route.fulfill({ json: { country: geo } });
  });
  await c.route(/^(?!http:\/\/127\.0\.0\.1)/, route => route.abort());   // no tracking or fonts from the network
  return c;
}
const visibleRM = page => page.evaluate(() => {
  const hold = document.documentElement.hasAttribute('data-geo-hold');
  const shown = [...document.querySelectorAll('.rmp, .plan-price, .nc-price')].filter(e => getComputedStyle(e).visibility !== 'hidden' && (e.classList.contains('rmp') || e.getClientRects().length)).length;   // .rmp is display:contents (no box of its own)
  return { hold, shown, total: document.querySelectorAll('.rmp, .plan-price, .nc-price').length };
});

(async () => {
  const browser = await chromium.launch();
  try {
    // (a) Singapore: every guarded page, query and hash kept, no RM in the final page
    const sg = await ctx(browser, 'SG');
    const p = await sg.newPage();
    for (const [my, to] of Object.entries(MAP)) {
      await sg.clearCookies();
      await p.goto(BASE + '/blank-not-found').catch(() => {});
      await p.evaluate(() => { try { sessionStorage.clear(); } catch (e) {} });
      await p.goto(BASE + url(my) + '?src=fb_ad_7#top', { waitUntil: 'load' }).catch(() => {});
      await p.waitForURL(u => new URL(u).pathname === url(to), { timeout: 5000 }).catch(() => {});
      const u = new URL(p.url());
      check(u.pathname === url(to), `SG ${url(my)} ended on ${u.pathname}, not ${url(to)}`);
      check(u.search === '?src=fb_ad_7' && u.hash === '#top', `SG ${url(my)} lost the query or hash (${u.search}${u.hash})`);
      const text = await p.evaluate(() => document.documentElement.outerHTML).catch(() => '');
      check(!RM.test(text) && !text.includes('MYR'), `SG ${url(my)} -> ${u.pathname} still contains ringgit`);
    }
    // a second guarded page in the same session redirects from the cached answer, before /api/geo is asked again
    {
      let asked = 0;
      await p.route('**/api/geo', r => { asked++; r.fulfill({ json: { country: 'SG' } }); });
      await p.goto(BASE + '/membership');
      await p.waitForURL(u => new URL(u).pathname === '/sg/membership', { timeout: 5000 }).catch(() => {});
      check(new URL(p.url()).pathname === '/sg/membership' && asked === 0, `SG cached answer: ${p.url()}, /api/geo asked ${asked} times`);
    }
    await sg.close();
    // (a') Singapore, slow answer: the RM prices are hidden while waiting, then the page is replaced
    {
      const c = await ctx(browser, { slow: 900, country: 'SG' });
      const q = await c.newPage();
      await q.goto(BASE + '/scan-buddy', { waitUntil: 'domcontentloaded' });
      await q.waitForTimeout(300);
      const st = await visibleRM(q).catch(() => ({ hold: false, shown: -1 }));
      check(st.hold && st.shown === 0, `SG slow: prices visible while waiting (${JSON.stringify(st)})`);
      for (let i = 0; i < 50 && new URL(q.url()).pathname !== '/sg/scan-buddy'; i++) await q.waitForTimeout(100);
      check(new URL(q.url()).pathname === '/sg/scan-buddy', `SG slow: ended on ${q.url()}`);
      await c.close();
    }
    // (b) Malaysia: no redirect, prices visible
    {
      const c = await ctx(browser, 'MY');
      const q = await c.newPage();
      for (const my of Object.keys(MAP)) {
        await q.goto(BASE + url(my) + '?src=x');
        await q.waitForTimeout(150);
        const st = await visibleRM(q);
        check(new URL(q.url()).pathname === url(my), `MY ${url(my)} was redirected to ${q.url()}`);
        check(!st.hold && st.shown > 0, `MY ${url(my)}: RM prices not visible (${JSON.stringify(st)})`);
        check(RM.test(await q.evaluate(() => document.body.textContent)), `MY ${url(my)}: no RM text`);
      }
      await c.close();
    }
    // (c) /api/geo fails, or answers late (not SG): no redirect; prices at once on failure, after <= 1.5 s when slow
    for (const geo of ['fail', { slow: 4000, country: 'MY' }, '']) {
      const c = await ctx(browser, geo);
      const q = await c.newPage();
      for (const my of ['membership', 'zh/scan-buddy', 'ms/scan-buddy', '']) {
        await q.goto(BASE + url(my), { waitUntil: 'domcontentloaded' });
        await q.waitForTimeout(typeof geo === 'object' ? 1800 : 300);
        const st = await visibleRM(q);
        const tag = `geo ${JSON.stringify(geo)} ${url(my)}`;
        check(new URL(q.url()).pathname === url(my), `${tag}: redirected to ${q.url()}`);
        check(!st.hold && st.shown > 0, `${tag}: prices still hidden (${JSON.stringify(st)})`);
        await q.evaluate(() => { try { sessionStorage.clear(); } catch (e) {} });
      }
      await c.close();
    }
    // an error answer (500) is not cached for the session: the next guarded page asks again and still redirects
    {
      const c = await ctx(browser, 'SG');
      const q = await c.newPage();
      let n = 0;
      await q.route('**/api/geo', r => (++n === 1 ? r.fulfill({ status: 500, body: 'x' }) : r.fulfill({ json: { country: 'SG' } })));
      await q.goto(BASE + '/membership');
      await q.waitForTimeout(400);
      check(new URL(q.url()).pathname === '/membership', `geo 500: redirected on a failed answer (${q.url()})`);
      await q.goto(BASE + '/ai-classes');
      for (let i = 0; i < 50 && new URL(q.url()).pathname !== '/sg/ai-classes'; i++) await q.waitForTimeout(100);
      check(new URL(q.url()).pathname === '/sg/ai-classes', `geo 500 then SG: ended on ${q.url()}, not /sg/ai-classes`);
      await c.close();
    }
    // JavaScript off (the server layer's job): the static page, nothing hidden
    {
      const c = await browser.newContext({ javaScriptEnabled: false });
      const q = await c.newPage();
      await q.goto(BASE + '/membership');
      check(RM.test(await q.innerText('body')), 'JS off: /membership lost its prices');
      await c.close();
    }
  } finally {
    await browser.close();
    server.close();
  }
  console.log(`${Object.keys(MAP).length} guarded pages, ${sgFiles.length} Singapore pages checked`);
  if (fails.length) { console.log(`FAILED (${fails.length}):\n  ` + fails.join('\n  ')); process.exit(1); }
  console.log('sg guard tests: all passed');
})().catch(e => { console.error(e); server.close(); process.exit(1); });
