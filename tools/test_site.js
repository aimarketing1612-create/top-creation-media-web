// Site checks with Playwright. Run from the repo root:
//   node tools/test_site.js
// It serves deploy/ locally (Vercel-style clean URLs) and checks every page at
// desktop and phone width: no JS errors, no sideways scroll, every internal link
// answers 200, nav dropdowns open, platform tabs switch and deep links work.
// The Singapore edition (/sg, /zh/sg) is also checked for: no RM price anywhere, SGD in JSON-LD, reciprocal
// hreflang, the region switch, plan buttons (payment link or WhatsApp fallback) and the geo banner.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');

const root = path.join(__dirname, '..', 'deploy');
const PORT = +process.env.TEST_PORT || 8790, BASE = 'http://127.0.0.1:' + PORT;
const SG = ['/sg', '/sg/ai-classes', '/sg/membership', '/sg/scan-buddy'];   // Singapore edition: S$ prices only
const EN = ['/', '/ai-tools', '/marketing-services', '/marketing-classes', '/ai-classes', '/portfolio', '/scan-buddy', '/ai-video', '/membership', '/insights', '/insights/ai-course-singapore', '/insights/get-more-google-reviews-malaysia', '/insights/google-review-qr-code', '/insights/digital-stamp-card-malaysia', '/insights/what-is-heygen', '/insights/chatgpt-vs-gemini-vs-claude', '/insights/what-is-aeo-geo', '/insights/kling-ai-veo-3-product-video', '/insights/what-is-claude-ai', '/insights/meta-ads-manager-guide', '/insights/marketing-cost-malaysia', '/webinar', '/terms', '/privacy'].concat(SG);
const PAGES = EN.concat(EN.map(p => '/zh' + (p === '/' ? '/' : p)), ['/ms/scan-buddy']);   // Scan Buddy also has a Bahasa Melayu page
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.xml': 'application/xml', '.txt': 'text/plain' };

let GEO = '';   // country the mock /api/geo answers with (Vercel answers from x-vercel-ip-country)
function serve() {
  return http.createServer((req, res) => {
    let u = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
    if (u === '/api/geo') { res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ country: GEO })); }
    if (u.endsWith('.html')) { res.writeHead(308, { Location: u === '/index.html' ? '/' : u.slice(0, -5) }); return res.end(); }
    let f = u === '/' ? '/index.html' : u;
    if (f.endsWith('/')) f += 'index.html';
    if (!path.extname(f) && fs.existsSync(path.join(root, f + '.html'))) f += '.html';
    const fp = path.join(root, f);
    if (!fp.startsWith(root) || !fs.existsSync(fp) || fs.statSync(fp).isDirectory()) { res.writeHead(404); return res.end('404'); }
    res.writeHead(200, { 'Content-Type': types[path.extname(fp)] || 'application/octet-stream' });
    fs.createReadStream(fp).pipe(res);
  }).listen(PORT, '127.0.0.1');
}

const fails = [];
const check = (ok, msg) => { if (!ok) fails.push(msg); };

(async () => {
  const srv = serve();
  const browser = await chromium.launch();
  const links = new Set();

  for (const [label, opts] of [['desktop', { viewport: { width: 1440, height: 900 } }], ['laptop', { viewport: { width: 1024, height: 768 } }], ['tablet', { viewport: { width: 820, height: 1180 } }], ['phone', devices['iPhone 13']]]) {
    const ctx = await browser.newContext(opts);
    for (const p of PAGES) {
      const page = await ctx.newPage();
      const errs = [];
      page.on('pageerror', e => errs.push(e.message));
      const res = await page.goto(BASE + p, { waitUntil: 'load' });
      check(res.status() === 200, `${p} [${label}] status ${res.status()}`);
      check(errs.length === 0, `${p} [${label}] JS errors: ${errs.join(' | ')}`);
      const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      check(over <= 0, `${p} [${label}] sideways scroll ${over}px`);
      // A phone silently zooms out when something is too wide; the layout viewport then grows past the device width.
      const vw = await page.evaluate(() => innerWidth);
      check(label !== 'phone' || vw === opts.viewport.width, `${p} [${label}] page wider than the phone (${vw}px)`);
      check(await page.locator('h1').count() === 1, `${p} [${label}] needs exactly one h1`);
      // A heading can be clipped by a parent with hidden overflow, which the scroll check cannot see.
      const h1 = await page.evaluate(() => { const h = document.querySelector('h1'); return h ? [h.scrollWidth - h.clientWidth, Math.round(h.getBoundingClientRect().right) - innerWidth] : [0, 0]; });
      check(h1[0] <= 2 && h1[1] <= 0, `${p} [${label}] h1 is cut off (${h1})`);
      if (label === 'desktop') {   // share preview: a 1200 x 630 image that exists, and no image without a size
        const og = await page.evaluate(() => [document.querySelector('meta[property="og:image"]'), document.querySelector('meta[name="twitter:image"]'), document.querySelector('meta[name="twitter:card"]')].map(m => m && m.content));
        const file = og[0] && path.join(root, new URL(og[0]).pathname);
        check(file && fs.existsSync(file) && og[1] === og[0] && og[2] === 'summary_large_image', `${p} share image is missing or not a large card (${og[0]})`);
        const noSize = await page.locator('img[src^="/assets/"]:not([width]), img[src^="/assets/"]:not([height])').count();
        check(noSize === 0, `${p} ${noSize} images without width and height`);
      }
      const noAlt = await page.locator('img:not([alt])').count();
      check(noAlt === 0, `${p} [${label}] ${noAlt} images without alt`);
      (await page.$$eval('a[href^="/"]', as => as.map(a => a.getAttribute('href')))).forEach(h => links.add(h.split('#')[0] || '/'));
      await page.close();
    }
    await ctx.close();
  }

  // Internal links
  for (const h of links) {
    const code = await new Promise(r => http.get(BASE + h, x => { x.resume(); r(x.statusCode); }).on('error', () => r(0)));
    check(code === 200, `link ${h} answers ${code}`);
  }

  // Interactions (desktop)
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.goto(BASE + '/');
  await page.locator('.dd').first().hover();
  check(await page.locator('.dd-menu').first().isVisible(), 'nav dropdown does not open on hover');

  await page.goto(BASE + '/marketing-classes');
  const tabs = page.getByRole('tab');
  const n = await tabs.count();
  check(n >= 4, `academy has ${n} platform tabs, expected 4`);
  await tabs.nth(1).click();
  check(await tabs.nth(1).getAttribute('aria-selected') === 'true', 'clicking a tab does not select it');
  check(await page.locator('[role=tabpanel]:visible').count() === 1, 'more than one tab panel visible');

  await page.goto(BASE + '/marketing-services#tiktok');
  const sel = await page.locator('[role=tab][aria-selected=true]').getAttribute('aria-controls');
  check(sel === 'tiktok', `deep link #tiktok opened "${sel}"`);

  await page.goto(BASE + '/zh/');
  check(await page.getAttribute('html', 'lang') === 'zh-Hans', 'Chinese home is not lang=zh-Hans');
  check((await page.locator('h1').innerText()).includes('变简单'), 'Chinese home h1 is not translated');
  await page.locator('a.lang').click();
  check(new URL(page.url()).pathname === '/', 'language switch on /zh/ does not lead to /');

  // Scan Buddy in three languages: lang attribute, hreflang alternates and the visible EN · 中文 · BM row
  for (const [p, lang] of [['/scan-buddy', 'en'], ['/zh/scan-buddy', 'zh-Hans'], ['/ms/scan-buddy', 'ms']]) {
    await page.goto(BASE + p);
    check(await page.getAttribute('html', 'lang') === lang, `${p} is not lang=${lang}`);
    const alts = await page.$$eval('link[rel=alternate]', ls => ls.map(l => l.hreflang).sort().join(','));
    check(alts === 'en,en-SG,ms,x-default,zh-Hans,zh-SG', `${p} hreflang alternates are "${alts}"`);
    check(await page.locator('.sbx-langs a').count() === 3, `${p} has no EN · 中文 · BM links`);
    for (const t of await page.$$eval('script[type="application/ld+json"]', s => s.map(x => x.textContent))) {
      let ok = true; try { JSON.parse(t); } catch (e) { ok = false; }
      check(ok, `${p} JSON-LD does not parse`);
    }
  }
  check(await page.locator('a[href*="wa.me/60127816121"][href*="Scan%20Buddy"]').count() > 0, '/ms/scan-buddy has no WhatsApp link');

  // ---- Singapore edition (/sg and /zh/sg)
  const SITE = 'https://www.topcreationmedia.com';
  const v2 = fs.readFileSync(path.join(__dirname, 'blocks_v2.py'), 'utf8');
  const PAY_SG = {};   // payment-link slots; an empty slot must fall back to WhatsApp
  for (const m of v2.slice(v2.indexOf('PAY_SG = {'), v2.indexOf('}', v2.indexOf('PAY_SG = {'))).matchAll(/'(\w+)':\s*'([^']*)'/g)) PAY_SG[m[1]] = m[2];
  check(Object.keys(PAY_SG).join() === 'mem_m,mem_y,live,sb_m,sb_y', `PAY_SG slots are "${Object.keys(PAY_SG).join()}"`);
  const myLinks = [...v2.slice(v2.indexOf('PAY = {'), v2.indexOf('}', v2.indexOf('PAY = {'))).matchAll(/'(https:[^']+)'/g)].map(m => m[1]);
  const RM = /(^|[^A-Za-z])RM(?![A-Za-z])|MYR|ringgit|Ringgit|马币|令吉|Launch price|launch price|开业价/;
  const alts = {};
  for (const pre of ['', '/zh']) for (const p0 of SG) {
    const p = pre + p0;
    await page.goto(BASE + p);
    // every text a visitor, a search engine or a share preview can read
    const seen = await page.evaluate(() => [document.title, document.body.innerText]
      .concat([...document.querySelectorAll('meta[content]')].map(m => m.content))
      .concat([...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent))
      .concat([...document.querySelectorAll('*')].flatMap(e => [...e.attributes].filter(a => /^(alt|title|aria-label|data-l-.*)$/.test(a.name)).map(a => a.value)))
      .concat([...document.querySelectorAll('a[href*="wa.me"]')].map(a => decodeURIComponent(a.href))).join('\n'));
    const hit = seen.match(new RegExp('.{0,40}(' + RM.source + ').{0,20}'));
    check(!hit, `${p} shows a Malaysian price or offer: "${hit && hit[0].replace(/\s+/g, ' ')}"`);
    check(seen.includes('S$'), `${p} shows no S$ price`);
    // the learning promise (free retake / one-to-one coaching) is for the Malaysian Live Class only
    const promise = seen.match(/.{0,40}(retake|one-to-one|1-to-1|learning promise|learn it,? guaranteed|免费重上|一对一|学会保证|保证学会).{0,20}/i);
    check(!promise, `${p} mentions the learning promise: "${promise && promise[0].replace(/\s+/g, ' ')}"`);
    // Singapore shops join Scan Buddy with just their business name
    const reg = seen.match(/.{0,40}(business registration|registration (number|document)|\bUEN\b|licen[cs]e|营业执照|注册号|商业注册).{0,20}/i);
    check(!reg, `${p} asks for a business registration: "${reg && reg[0].replace(/\s+/g, ' ')}"`);
    if (pre) check(!/(^|[^＋线上])线下实战班/.test(seen.replace(/线下＋线上实战班/g, '')), `${p} still calls the Singapore class 线下实战班`);
    check(await page.getAttribute('html', 'lang') === (pre ? 'zh-Hans' : 'en-SG'), `${p} has the wrong lang`);
    const canon = await page.getAttribute('link[rel=canonical]', 'href');
    check(canon === SITE + p, `${p} canonical is ${canon}`);
    alts[p] = await page.$$eval('link[rel=alternate]', ls => ls.map(l => l.hreflang + ' ' + l.href));
    const want = pre ? 'zh-SG ' : 'en-SG ';
    check(alts[p].includes(want + SITE + p), `${p} hreflang does not list itself as ${want.trim()}`);
    for (const t of await page.$$eval('script[type="application/ld+json"]', x => x.map(y => y.textContent))) {
      let ok = true; try { JSON.parse(t); } catch (e) { ok = false; }
      check(ok, `${p} JSON-LD does not parse`);
      const cur = [...t.matchAll(/"priceCurrency":\s*"(\w+)"/g)].map(m => m[1]);
      check(cur.length > 0 && cur.every(c => c === 'SGD'), `${p} JSON-LD offers are not all in SGD (${cur.join()})`);
      check(/BreadcrumbList/.test(t) && /FAQPage/.test(t), `${p} JSON-LD has no breadcrumb or FAQ`);
    }
    // pricing paths stay inside the edition, and no Malaysian payment link is reused
    const hrefs = await page.$$eval('a[href]', as => as.map(a => a.getAttribute('href')));
    for (const bad of ['/membership', '/ai-classes', '/scan-buddy', '/ai-tools', '/ai-video'].flatMap(h => [h, '/zh' + h]))
      check(!hrefs.some(h => h.split('#')[0] === bad && !/\/sg\//.test(h)) || bad === pre + MYOF(p0), `${p} links to the Malaysian page ${bad}`);
    check(!hrefs.some(h => myLinks.includes(h)), `${p} reuses a Malaysian (MYR) payment link`);
    // region switch: this edition is marked, the other one leads to the twin page
    const here = await page.getAttribute('.region a[aria-current]', 'data-edition');
    const there = await page.getAttribute('.region a[data-edition=my]', 'href');
    check(here === 'sg' && there === pre + MYOF(p0) || (there === '/zh/' && pre + MYOF(p0) === '/zh/'), `${p} region switch: current=${here}, Malaysia -> ${there}`);
    check(await page.locator('.edbar a[href="' + there + '"]').count() === 1, `${p} has no edition line at the top`);
  }
  function MYOF(p0) { return p0 === '/sg' ? '/' : p0.slice(3); }
  // hreflang is reciprocal: every page a cluster names carries the same cluster
  for (const p0 of SG) for (const pre of ['', '/zh']) {
    const mine = alts[pre + p0].slice().sort().join('|');
    for (const line of alts[pre + p0]) {
      const target = new URL(line.split(' ')[1]).pathname;
      await page.goto(BASE + target);
      const theirs = (await page.$$eval('link[rel=alternate]', ls => ls.map(l => l.hreflang + ' ' + l.href))).sort().join('|');
      check(theirs === mine, `hreflang not reciprocal: ${pre + p0} and ${target}`);
    }
    check(alts[pre + p0].some(l => l.startsWith('x-default ')), `${pre + p0} has no x-default`);
  }
  // Malaysian pages lead to their Singapore twin (or the Singapore front page)
  for (const [p, to] of [['/membership', '/sg/membership'], ['/ai-classes', '/sg/ai-classes'], ['/scan-buddy', '/sg/scan-buddy'], ['/zh/membership', '/zh/sg/membership'], ['/ms/scan-buddy', '/sg/scan-buddy'], ['/', '/sg'], ['/zh/insights', '/zh/sg']]) {
    await page.goto(BASE + p);
    check(await page.getAttribute('.region a[data-edition=sg]', 'href') === to, `${p} region switch does not lead to ${to}`);
    check(await page.getAttribute('.region a[aria-current]', 'data-edition') === 'my', `${p} region switch does not mark Malaysia`);
  }
  // plan buttons: Stripe link when the slot is filled, otherwise a WhatsApp message that names the S$ plan
  for (const [p, sel, keys] of [['/sg/membership', '.plans .plan .btn', ['mem_m', 'mem_y', 'live']], ['/sg/scan-buddy', '#plans .plan .btn', ['sb_m', 'sb_y']], ['/sg/ai-classes', '.sgx-live-pay .btn', ['live']], ['/zh/sg/membership', '.plans .plan .btn', ['mem_m', 'mem_y', 'live']]]) {
    await page.goto(BASE + p);
    const btns = await page.$$eval(sel, as => as.map(a => a.href));
    check(btns.length === keys.length, `${p} has ${btns.length} plan buttons, expected ${keys.length}`);
    keys.forEach((k, i) => {
      const h = btns[i] || '';
      if (PAY_SG[k]) check(h === PAY_SG[k], `${p} plan ${k} does not use its payment link`);
      else check(/^https:\/\/wa\.me\/60127816121\?text=/.test(h) && decodeURIComponent(h).includes('S$'), `${p} plan ${k} has no payment link and no WhatsApp fallback (${h})`);
    });
  }
  // geo banner: offered once, never a redirect, and a dismissal is remembered
  GEO = 'SG';
  const gctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const g = await gctx.newPage();
  await g.goto(BASE + '/membership');
  await g.locator('.geo').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check(new URL(g.url()).pathname === '/membership', 'geo: a Singapore visitor was redirected');
  check(await g.locator('.geo a').getAttribute('href').catch(() => '') === '/sg/membership', 'geo: no banner to /sg/membership for a Singapore visitor');
  await g.locator('.geo-x').click().catch(() => {});
  await g.reload();
  await g.waitForTimeout(600);
  check(await g.locator('.geo').count() === 0, 'geo: the dismissed banner came back');
  await g.goto(BASE + '/sg/membership');
  await g.waitForTimeout(600);
  check(await g.locator('.geo').count() === 0, 'geo: banner shown to a Singapore visitor on a Singapore page');
  await gctx.close();
  GEO = 'MY';
  const gctx2 = await browser.newContext({ ...devices['iPhone 13'] });
  const g2 = await gctx2.newPage();
  await g2.goto(BASE + '/sg/scan-buddy');
  await g2.locator('.geo').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check(await g2.locator('.geo a').getAttribute('href').catch(() => '') === '/scan-buddy', 'geo: no banner to /scan-buddy for a Malaysian visitor on /sg/scan-buddy');
  check(await g2.evaluate(() => document.documentElement.scrollWidth - innerWidth) <= 0, 'geo: banner causes sideways scroll on a phone');
  await gctx2.close();
  GEO = '';

  await page.goto(BASE + '/');
  const wa = await page.locator('a[href*="wa.me/60127816121"]').count();
  check(wa > 0, 'no WhatsApp link on the home page');

  // Thank-you page: the Scan Buddy invitation code from scan.topcreationmedia.com/stripe/claim (mocked here).
  const CLAIM = 'https://scan.topcreationmedia.com/stripe/claim**';
  const SID = '/thank-you?session_id=cs_test_a1B2c3D4e5F6g7';
  const phone = await browser.newContext({ ...devices['iPhone 13'], viewport: { width: 375, height: 812 } });
  const ty = await phone.newPage();
  let calls = 0;
  await ty.route(CLAIM, r => r.fulfill({ json: ++calls < 2 ? { status: 'waiting' } : { status: 'ready', code: 'AB12CD', plan: 'sb_monthly', plan_label: 'Scan Buddy 月付', register_url: 'https://scan.topcreationmedia.com/merchant/register?code=AB12CD' } }));
  await ty.goto(BASE + SID);
  check(await ty.locator('.ty-wait').isVisible(), 'thank-you: no spinner while Scan Buddy is waiting');
  await ty.locator('#ty-code').waitFor({ state: 'visible', timeout: 8000 }).catch(() => {});
  check((await ty.locator('#ty-code').innerText()) === 'AB12CD', 'thank-you: invite code not shown');
  check((await ty.locator('#ty-go').getAttribute('href')) === 'https://scan.topcreationmedia.com/merchant/register?code=AB12CD', 'thank-you: set-up button does not go to the register page');
  check(decodeURIComponent(await ty.locator('#ty-wa2').getAttribute('href')).includes('My Scan Buddy code is AB12CD'), 'thank-you: WhatsApp message has no code');
  check(!(await ty.locator('#ty-wa').isVisible()), 'thank-you: manual WhatsApp step still shown next to the code');
  check(await ty.evaluate(() => document.documentElement.scrollWidth - innerWidth) <= 0, 'thank-you: sideways scroll with the code');
  if (fs.existsSync(path.join(__dirname, '..', 'preview'))) {
    fs.mkdirSync(path.join(__dirname, '..', 'preview', 'tplint'), { recursive: true });
    await ty.setViewportSize({ width: 375, height: 1180 });
    await ty.waitForTimeout(1200);
    await ty.screenshot({ path: path.join(__dirname, '..', 'preview', 'tplint', 'thankyou-code.png') });
    await ty.setViewportSize({ width: 375, height: 812 });
  }
  await ty.unroute(CLAIM);
  await ty.route(CLAIM, r => r.fulfill({ json: { status: 'extended', login_url: 'https://scan.topcreationmedia.com/merchant/login' } }));
  await ty.goto(BASE + SID);
  await ty.locator('#ty-login').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check((await ty.locator('#ty-login').getAttribute('href')) === 'https://scan.topcreationmedia.com/merchant/login', 'thank-you: no login button for an active shop');
  await ty.unroute(CLAIM);
  await ty.route(CLAIM, r => r.fulfill({ status: 404, json: { status: 'error', error: 'not_found' } }));
  await ty.goto(BASE + SID);
  await ty.locator('#ty-later').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check(await ty.locator('#ty-wa').isVisible() && await ty.locator('#ty-later').isVisible(), 'thank-you: no WhatsApp fallback when the code cannot be read');
  await phone.close();
  const nojs = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 375, height: 812 } });
  const ty2 = await nojs.newPage();
  await ty2.goto(BASE + SID);
  check(await ty2.locator('#ty-wa').isVisible() && !(await ty2.locator('#ty-claim').isVisible()), 'thank-you: without JS the WhatsApp step is not shown');
  await nojs.close();

  await browser.close();
  srv.close();
  if (fails.length) { console.log('FAIL\n- ' + fails.join('\n- ')); process.exit(1); }
  console.log(`PASS: ${PAGES.length} pages x 4 widths, ${links.size} internal links, nav, tabs, deep link, WhatsApp, thank-you code, Singapore edition (no RM, hreflang, region switch, payment fallback, geo banner)`);
})();
