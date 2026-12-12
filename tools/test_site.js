// Site checks with Playwright. Run from the repo root:
//   node tools/test_site.js
// It serves deploy/ locally (Vercel-style clean URLs) and checks every page at
// desktop and phone width: no JS errors, no sideways scroll, every internal link
// answers 200, nav dropdowns open, platform tabs switch and deep links work.
// Navigation: Scan Buddy and AI Video are direct links (desktop row, phone tab strip, footer); the current phone tab
// is scrolled into view. Text overflow: tools/overflow_scan.js runs on every page at 360, 390 and 430 px.
// The Singapore edition (/sg, /zh/sg) is also checked for: no RM price anywhere, SGD in JSON-LD, reciprocal
// hreflang, the region switch, plan buttons (payment link or WhatsApp fallback) and the geo banner.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');
const overflowScan = require('./overflow_scan.js');

const root = path.join(__dirname, '..', 'deploy');
const PORT = +process.env.TEST_PORT || 8790, BASE = 'http://127.0.0.1:' + PORT;
const SG = ['/sg', '/sg/ai-classes', '/sg/membership', '/sg/scan-buddy'];   // Singapore edition: S$ prices only
const EN = ['/', '/ai-tools', '/marketing-services', '/marketing-classes', '/ai-classes', '/portfolio', '/scan-buddy', '/ai-video', '/membership', '/insights', '/insights/what-is-perplexity-ai', '/insights/ai-course-singapore', '/insights/get-more-google-reviews-malaysia', '/insights/google-review-qr-code', '/insights/digital-stamp-card-malaysia', '/insights/what-is-heygen', '/insights/chatgpt-vs-gemini-vs-claude', '/insights/what-is-aeo-geo', '/insights/kling-ai-veo-3-product-video', '/insights/what-is-claude-ai', '/insights/meta-ads-manager-guide', '/insights/marketing-cost-malaysia', '/webinar', '/terms', '/privacy', '/scan-buddy/reseller'].concat(SG);   // the reseller pages are unlisted (noindex)
const PAGES = EN.concat(EN.map(p => '/zh' + (p === '/' ? '/' : p)), ['/ms/scan-buddy', '/ms/scan-buddy/reseller']);   // Scan Buddy also has a Bahasa Melayu page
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
  // Keyboard: a dropdown opens while focus is inside it and closes when focus leaves
  await page.mouse.move(0, 500);
  await page.locator('.dd > a').first().focus();
  check(await page.locator('.dd-menu').first().isVisible(), 'nav dropdown does not open on keyboard focus');
  await page.keyboard.press('Tab');
  check(await page.evaluate(() => !!document.activeElement.closest('.dd-menu')), 'Tab from a dropdown link does not move into its menu');
  await page.locator('.nav-links > a[href="/scan-buddy"]').focus();
  check(!(await page.locator('.dd-menu').first().isVisible()), 'nav dropdown stays open after focus leaves it');

  // Scan Buddy and AI Video are direct links in every header (no "AI Tools" stop in between); the hub stays in the footer
  for (const [w, h] of [[1440, 900], [1280, 800], [1024, 768], [820, 1180], [769, 900], [390, 844]]) {
    await page.setViewportSize({ width: w, height: h });
    for (const p of ['/', '/zh/', '/ms/scan-buddy', '/ai-video', '/zh/scan-buddy', '/sg', '/zh/sg/scan-buddy']) {
      await page.goto(BASE + p);
      await page.evaluate(() => document.fonts.ready);
      const sg = p.includes('/sg'), zh = p.startsWith('/zh'), pre = zh ? '/zh' : '';
      const bar = w > 768 ? '.nav-links' : '.subnav';
      const hrefs = await page.$$eval(bar + ' a:visible', as => as.map(a => a.getAttribute('href')));
      const want = sg ? [pre + '/sg/scan-buddy'] : [pre + '/scan-buddy', pre + '/ai-video'];
      for (const h2 of want) check(hrefs.includes(h2), `${p} [${w}] ${bar} has no direct link to ${h2}`);
      check(!hrefs.some(x => /\/ai-tools$/.test(x)), `${p} [${w}] ${bar} still has an AI Tools stop`);
      if (!sg) check(await page.locator(`.foot a[href="${pre}/ai-tools"]`).count() === 1, `${p} footer does not link to the AI Tools hub`);
      if (w > 768) {   // the row fits: the logo and the links do not touch, nothing leaves the header
        const fit = await page.evaluate(() => { const r = s => document.querySelector(s).getBoundingClientRect(); const b = r('.brand'), l = r('.nav-links'), n = r('.nav-in'); return [Math.round(l.left - b.right), Math.round(n.right - l.right), Math.round(b.left - n.left)]; });
        check(fit[0] >= 8 && fit[1] >= 0 && fit[2] >= 0, `${p} [${w}] header row does not fit (gap ${fit[0]}, right ${fit[1]}, left ${fit[2]})`);
      } else {         // phone: the current tab is fully inside the strip, and the strip (not the page) scrolls
        const tab = await page.evaluate(() => { const s = document.querySelector('.subnav'), c = s.querySelector('[aria-current="page"]'); if (!c) return null; const a = c.getBoundingClientRect(), b = s.getBoundingClientRect(); return [Math.round(a.left - b.left), Math.round(b.right - a.right), s.scrollWidth > s.clientWidth, getComputedStyle(s).overflowX]; });
        check(tab && tab[0] >= 0 && tab[1] >= 0, `${p} [${w}] the current tab is not fully visible in the tab strip (${tab})`);
        check(tab && tab[2] && /auto|scroll/.test(tab[3]), `${p} [${w}] the tab strip does not scroll`);
        check(await page.locator('.subnav [aria-current="page"]').count() === 1, `${p} [${w}] tab strip needs exactly one current tab`);
      }
    }
  }
  await page.setViewportSize({ width: 1440, height: 900 });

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

  // ---- Scan Buddy reseller programme: unlisted pages (noindex, not in the sitemap, the nav or any page's links)
  const RSL = ['/scan-buddy/reseller', '/zh/scan-buddy/reseller', '/ms/scan-buddy/reseller'];
  const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8') + fs.readFileSync(path.join(root, 'llms.txt'), 'utf8');
  check(/scan-buddy\/reseller/.test(sitemap) && /zh\/sg\/scan-buddy\/reseller|zh\/scan-buddy\/reseller/.test(sitemap), 'the reseller pages are missing from sitemap.xml');
  for (const p of RSL) {
    await page.goto(BASE + p);
    check(!/noindex/.test(await page.getAttribute('meta[name=robots]', 'content').catch(() => '') || ''), `${p} is still noindex`);
    check(await page.locator('link[rel=alternate]').count() === 0, `${p} has hreflang alternates (it is unlisted)`);
    check(await page.locator('#terms .terms-sec').count() === 17, `${p} does not have the 17 numbered terms`);
    const text = await page.evaluate(() => document.body.innerText);
    for (const want of ['20%', '25%', '30%', '15%']) check(text.includes(want), `${p} does not show ${want}`);
    const sg = p.includes('/sg/');
    for (const want of sg ? ['S$4,880', 'S$976', 'S$732'] : ['RM8,880', 'RM1,776', 'RM1,332']) check(text.includes(want), `${p} worked example has no ${want}`);
    check(!/bonus|奖金|bonus100/i.test(text), `${p} mentions a bonus`);
    check(!/30[- ]day hold|hold period|holding period of|冻结 30 天/i.test(text), `${p} mentions a holding period`);
    check(await page.locator('a[href*="wa.me/60127816121"][href*="reseller"], a[href*="wa.me/60127816121"][href*="%E4%BB%A3%E7%90%86"], a[href*="wa.me/60127816121"][href*="penjual%20semula"]').count() >= 2, `${p} has no "apply" WhatsApp button`);
  }
  for (const p of ['/scan-buddy', '/zh/scan-buddy', '/ms/scan-buddy']) {
    await page.goto(BASE + p);
    check(await page.locator('footer a[href*="/reseller"]').count() >= 1, `${p} footer has no reseller link`);
  }
  // Reseller link: /p/RCODE on Scan Buddy opens /scan-buddy?rs=RCODE. The code is kept 60 days (first touch), added to the
  // Scan Buddy payment links as client_reference_id=rs_RCODE (never to other payment links) and named above the plans.
  {
    const rctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const rp = await rctx.newPage();
    const sbLinks = () => rp.$$eval('a[data-sb-pay]', as => as.map(a => a.href));
    await rp.goto(BASE + '/scan-buddy');
    check((await sbLinks()).length >= 2 && (await sbLinks()).every(h => !h.includes('client_reference_id')), '/scan-buddy: Scan Buddy links carry a reference without a reseller');
    check(await rp.locator('.rs-note').count() === 0, '/scan-buddy shows a reseller note without a reseller');
    await rp.goto(BASE + '/scan-buddy?rs=r7k2qh');
    let hs = await sbLinks();
    check(hs.length >= 2 && hs.every(h => /^https:\/\/buy\.stripe\.com\/[^?]+\?client_reference_id=rs_R7K2QH$/.test(h)), `/scan-buddy?rs: Scan Buddy links do not carry rs_R7K2QH (${hs})`);
    check((await rp.locator('#plans .rs-note').innerText().catch(() => '')).includes('R7K2QH'), '/scan-buddy?rs: no "referred by reseller" note above the plans');
    check(await rp.locator('a[href^="https://buy.stripe.com/"]:not([data-sb-pay])[href*="client_reference_id"]').count() === 0, '/scan-buddy?rs: a non-Scan Buddy payment link got the reseller reference');
    await rp.goto(BASE + '/zh/scan-buddy');
    check((await sbLinks()).every(h => h.endsWith('client_reference_id=rs_R7K2QH')), '/zh/scan-buddy: the reseller code was not remembered');
    check((await rp.locator('#plans .rs-note').innerText().catch(() => '')).includes('推荐人：代理 R7K2QH'), '/zh/scan-buddy: the note is not 推荐人：代理 R7K2QH');
    await rp.goto(BASE + '/ms/scan-buddy?rs=RABCDE');
    check((await sbLinks()).every(h => h.endsWith('client_reference_id=rs_R7K2QH')), '/ms/scan-buddy: a second reseller code replaced the first (first touch)');
    await rp.goto(BASE + '/sg/scan-buddy');
    hs = await sbLinks();
    check(hs.length >= 2 && hs.every(h => h.endsWith('client_reference_id=rs_R7K2QH')), '/sg/scan-buddy: the Singapore Scan Buddy links do not carry the reseller');
    await rp.evaluate(() => localStorage.setItem('tcm-rs', JSON.stringify({ c: 'R7K2QH', t: Date.now() - 61 * 864e5 })));
    await rp.goto(BASE + '/scan-buddy');
    check((await sbLinks()).every(h => !h.includes('client_reference_id')), '/scan-buddy: a reseller code older than 60 days is still used');
    await rp.goto(BASE + '/scan-buddy?rs=BADCODE');
    check((await sbLinks()).every(h => !h.includes('client_reference_id')) && await rp.locator('.rs-note').count() === 0, '/scan-buddy?rs=BADCODE: an invalid code was used');
    await rctx.close();
  }

  // ---- Singapore edition (/sg and /zh/sg)
  const SITE = 'https://www.topcreationmedia.com';
  const v2 = fs.readFileSync(path.join(__dirname, 'blocks_v2.py'), 'utf8');
  const PAY_SG = {};   // payment-link slots; an empty slot must fall back to WhatsApp
  for (const m of v2.slice(v2.indexOf('PAY_SG = {'), v2.indexOf('}', v2.indexOf('PAY_SG = {'))).matchAll(/'(\w+)':\s*'([^']*)'/g)) PAY_SG[m[1]] = m[2];
  check(Object.keys(PAY_SG).join() === 'mem_m,mem_y,live,sb_m,sb_y,course_m,course_y', `PAY_SG slots are "${Object.keys(PAY_SG).join()}"`);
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
    // Singapore has no reseller programme (for now): no reseller box, link or wording on any Singapore page
    const rsl = seen.match(/.{0,40}(reseller|代理|penjual semula).{0,20}/i);
    check(!rsl, `${p} mentions the reseller programme: "${rsl && rsl[0].replace(/\s+/g, ' ')}"`);
    check(await page.locator('a[href*="/reseller"]').count() === 0, `${p} links to the reseller programme`);
    if (/scan-buddy$/.test(p0)) check(await page.locator('#offers .sbo-grid-2 > .sbo-card').count() === 2 && await page.locator('#offers .sbo-neon').count() === 0, `${p} Offers is not the two-box Singapore version`);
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
  for (const [p, sel, keys] of [['/sg/membership', '.plans .plan .btn', ['course_m', 'course_y', 'mem_m', 'mem_y', 'live']], ['/sg/scan-buddy', '#plans .plan .btn', ['sb_m', 'sb_y']], ['/sg/ai-classes', '.sgx-live-pay .btn', ['live']], ['/zh/sg/membership', '.plans .plan .btn', ['course_m', 'course_y', 'mem_m', 'mem_y', 'live']]]) {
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
  // Scan Buddy for a visitor in Singapore: the Malaysian pages (EN, /zh, /ms) always swap in S$ prices and S$ payment
  // links, with no way back to ringgit (a "Show Malaysia prices" flag left by the old version changes nothing), and
  // the Singapore copy is English or Chinese, never Malay (the /ms page swaps in the English one, lang="en").
  GEO = 'SG';
  for (const [p, lang] of [['/scan-buddy', 'en'], ['/zh/scan-buddy', 'zh'], ['/ms/scan-buddy', 'en']]) {
    for (const stale of [false, true]) {
      const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
      if (stale) await c.addInitScript(() => { try { localStorage.setItem('tcm-sb-my', '1'); } catch (e) {} });
      const sp = await c.newPage();
      await sp.goto(BASE + p + (p === '/ms/scan-buddy' ? '?rs=R7K2QH' : ''));
      const tag = `${p} (SG${stale ? ', old tcm-sb-my flag' : ''})`;
      const ok = await sp.locator('#sb-plans-in.sbp-in-sg').waitFor({ state: 'attached', timeout: 5000 }).then(() => true, () => false);
      check(ok, `${tag}: the S$ plans were not swapped in`);
      if (!ok) { await c.close(); continue; }
      const st = await sp.evaluate(() => ({
        cur: document.documentElement.getAttribute('data-sb-cur'),
        pay: [...document.querySelectorAll('a[data-sb-pay]')].map(a => [a.href, a.getAttribute('data-cur')]),
        note: (document.querySelector('.sbp-sg') || {}).textContent || '',
        go: [...document.querySelectorAll('.sbp-sg a')].map(a => a.getAttribute('href')),
        btns: document.querySelectorAll('.sbp-sg button, [data-sb-my]').length,
        lang: ['sb-cta', 'sb-launch', 'sb-plans-in'].map(id => { const e = document.getElementById(id); return e ? (e.closest('[lang]') || document.documentElement).lang : ''; }),
        swapped: ['sb-cta', 'sb-launch', 'sb-plans-in'].map(id => (document.getElementById(id) || {}).textContent || '').join(' '),
        rs: (document.querySelector('#plans .rs-note') || {}).textContent || '',
        geo: document.querySelectorAll('.geo').length,
        bm: document.querySelectorAll('.sbx-langs a[hreflang="ms"]:not([aria-current])').length,
        flag: localStorage.getItem('tcm-sb-my'),
        offers: (document.getElementById('offers') || {}).innerText || '',
        cards: document.querySelectorAll('#offers .sbo-grid-2 > .sbo-card').length,
        rslLinks: document.querySelectorAll('a[href*="/reseller"]').length,
      }));
      check(st.cur === 'sgd', `${tag}: page not marked as S$`);
      check(st.pay.length >= 3 && st.pay.every(([h, cu]) => cu === 'SGD' && h.startsWith('https://buy.stripe.com/')), `${tag}: a Scan Buddy payment link is not an S$ Stripe link (${st.pay.map(x => x[1])})`);
      check(!/RM\s?\d/.test(st.swapped), `${tag}: the swapped hero or plans still show RM`);
      const sgPage = lang === 'zh' ? '/zh/sg/scan-buddy' : '/sg/scan-buddy';
      check(st.go.length === 1 && st.go[0] === sgPage, `${tag}: the Singapore note does not offer exactly one link, to ${sgPage} (${st.go})`);
      check(st.btns === 0 && !/Malaysia prices|马来西亚价格|harga Malaysia/i.test(st.note), `${tag}: the Singapore note still offers Malaysia prices`);
      check(st.geo === 0, `${tag}: the geo banner is shown on top of the swapped prices`);
      check(st.flag === null, `${tag}: the old tcm-sb-my flag was not cleared`);
      check(st.bm === 0, `${tag}: the language row still offers the Malay page to a visitor in Singapore`);
      check(st.cards === 2 && !/reseller|代理|penjual semula/i.test(st.offers), `${tag}: the Offers still show the reseller programme (${st.cards} boxes)`);
      check(st.rslLinks === 0, `${tag}: a link to the reseller programme is still shown (${st.rslLinks})`);
      if (lang === 'zh') check(st.note.includes('你在新加坡') && st.lang.every(l => /^zh/.test(l)), `${tag}: the Singapore note or prices are not in Chinese`);
      else check(st.note.includes('You are in Singapore') && st.lang.every(l => l === 'en'), `${tag}: the Singapore note or prices are not in English (lang ${st.lang})`);
      check(!/Anda di Singapura|Harga Singapura|Bulanan|Tahunan|sebulan|Buka halaman|Tunjuk harga/.test(st.note + st.swapped), `${tag}: Malay text in the Singapore note or prices`);
      if (p === '/ms/scan-buddy') {
        check(st.pay.every(([h]) => h.endsWith('client_reference_id=rs_R7K2QH')), `${tag}: the S$ links lost the reseller reference (${st.pay.map(x => x[0])})`);
        check(st.rs.startsWith('Referred by reseller R7K2QH'), `${tag}: the reseller note is not in English (${st.rs})`);
        check(await sp.evaluate(() => document.documentElement.lang) === 'ms' && new URL(sp.url()).pathname === '/ms/scan-buddy', `${tag}: the Malay page was redirected or lost its language`);
      }
      await c.close();
    }
  }
  {   // JavaScript off: the static page, in ringgit, even for a visitor in Singapore
    const c = await browser.newContext({ javaScriptEnabled: false });
    const sp = await c.newPage();
    await sp.goto(BASE + '/ms/scan-buddy');
    check(await sp.locator('#sb-plans-in.sbp-in-sg').count() === 0 && await sp.locator('#sb-cta[data-cur="MYR"]').count() === 1, '/ms/scan-buddy without JS is not the static ringgit page');
    await c.close();
  }
  for (const country of ['MY', '']) {   // Malaysia, or no answer from /api/geo: ringgit, untouched
    GEO = country;
    for (const p of ['/scan-buddy', '/zh/scan-buddy', '/ms/scan-buddy']) {
      const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
      const sp = await c.newPage();
      await sp.goto(BASE + p);
      await sp.waitForTimeout(700);
      const st = await sp.evaluate(() => ({
        sg: document.querySelectorAll('.sbp-in-sg, .sbp-sg').length,
        cur: document.documentElement.getAttribute('data-sb-cur'),
        pay: [...document.querySelectorAll('a[data-sb-pay]')].map(a => a.getAttribute('data-cur')),
        geo: document.querySelectorAll('.geo').length,
        bm: document.querySelectorAll('.sbx-langs a[hreflang="ms"]').length,
        rsl: document.querySelectorAll('#offers .sbo-card').length === 3 && !!document.querySelector('#offers .sbo-neon a[href*="/scan-buddy/reseller"]') && !!document.querySelector('footer a[href*="/scan-buddy/reseller"]'),
      }));
      check(st.rsl, `${p} (${country || 'no geo'}): the Malaysian Offers lost the reseller box or the footer lost its reseller link`);
      check(st.sg === 0 && st.cur !== 'sgd' && st.bm === 1 && st.pay.length >= 3 && st.pay.every(cu => cu === 'MYR') && st.geo === 0, `${p} (${country || 'no geo'}): not the plain ringgit page (${JSON.stringify(st)})`);
      await c.close();
    }
  }
  GEO = '';


  // ---- TCM Course + Live: the cheaper courses-only plan, next to the Membership (which adds the AI tools)
  const COURSE = { my: ['https://buy.stripe.com/5kQ6oI3j20r8fIncfmabK0c', 'https://buy.stripe.com/fZueVe3j2fm2dAf93aabK0d'],
                   sg: ['https://buy.stripe.com/9B628sg5Oc9QfIn6V2abK0e', PAY_SG.course_y] };   // Singapore yearly (S$988): WhatsApp until its link exists
  const OLD_SG_YEARLY = '28E3cwg5O3Dkao36V2abK0f';   // the withdrawn S$1,188 link
  check(PAY_SG.course_m === COURSE.sg[0] && !PAY_SG.course_y.includes(OLD_SG_YEARLY), 'PAY_SG: Course + Live slots are wrong');
  const isWa = (h, amount) => /^https:\/\/wa\.me\/60127816121\?text=/.test(h) && decodeURIComponent(h).includes(amount);
  const NAME = /Course \+ Live|课程＋直播/;
  // everything a visitor or a crawler reads, without the blocks that are marked as the Course + Live plan itself
  const readPage = () => page.evaluate(() => {
    const b = document.body.cloneNode(true);
    b.querySelectorAll('[data-plan="course"], script, style').forEach(e => e.remove());
    return [document.title, b.textContent]
      .concat([...document.querySelectorAll('meta[content]')].map(m => m.content))
      .concat([...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent))
      .concat([...document.querySelectorAll('a[href*="wa.me"]')].map(a => decodeURIComponent(a.href))).join('\n').replace(/[ \t]+/g, ' ');
  });
  // RM250 and S$100 are Course + Live prices: wherever they are written, the plan is named right beside them
  const onlyCourse = (p, text, re) => {
    for (const m of text.matchAll(re)) {
      const near = text.slice(Math.max(0, m.index - 130), m.index + 90);
      check(NAME.test(near), `${p} shows ${m[0]} away from the Course + Live plan: "${text.slice(Math.max(0, m.index - 60), m.index + 30).replace(/\s+/g, ' ')}"`);
    }
  };
  for (const p of PAGES) {
    await page.goto(BASE + p);
    const sg = /^(\/zh)?\/sg(\/|$)/.test(p), text = await readPage();
    onlyCourse(p, text, sg ? /S\$100(?![\d,])/g : /RM250(?![\d,])/g);
    const html = await page.content();
    if (sg) {   // Singapore Scan Buddy yearly is S$488 (S$600 - S$488 = S$112 saved, about S$41 a month); the earlier S$449 is gone
      const flat = html.replace(/<svg[\s\S]*?<\/svg>/g, '');
      const old = flat.match(/.{0,30}(S\$\s*449|"449"|S\$\s*37(?!\d)).{0,20}/);
      check(!old, `${p} still shows the old Singapore Scan Buddy price: "${old && old[0]}"`);
      if (/\/sg(\/scan-buddy)?$/.test(p)) check(text.includes('S$488'), `${p} does not show Scan Buddy at S$488 a year`);
      if (p.endsWith('/sg/scan-buddy')) {
        check(/S\$112/.test(text) && /S\$41/.test(text), `${p} Scan Buddy yearly saving is not S$112 (about S$41 a month)`);
        check(/"price":\s*"488",\s*"priceCurrency":\s*"SGD"/.test(html), `${p} JSON-LD has no S$488 yearly offer`);
      }
    }
    check(!html.includes(OLD_SG_YEARLY) && !/S\$\s*1,188|1188/.test(sg ? html.replace(/<svg[\s\S]*?<\/svg>/g, '') : ''), `${p} still carries the withdrawn S$1,188 plan or its payment link`);
    check(!/RM250[–-]350|from RM250|RM250 起|S\$125\b/.test(text), `${p} still uses a per-month shorthand for the yearly Membership`);
    // the plan card and the JSON-LD product of the Membership never carry the Course + Live price
    const memCards = (await page.$$eval('[data-plan="mem"]', es => es.map(e => e.textContent))).join(' ');
    check(!/RM\s*250(?![\d,])|S\$\s*100(?![\d,])/.test(memCards), `${p} Membership card shows the Course + Live price`);
    // Malaysian price pages are in ringgit only (Terms, the Singapore article and the edition switch name S$ on purpose)
    if (!sg && /^(\/zh)?\/(membership|ai-classes|marketing-classes|ai-tools|ai-video|scan-buddy)?$/.test(p)) {
      const vis = await page.evaluate(() => { const b = document.body.cloneNode(true); b.querySelectorAll('.region, .geo, script, style').forEach(e => e.remove()); return b.textContent + [...document.querySelectorAll('meta[content], script[type="application/ld+json"]')].map(e => e.content || e.textContent).join(' '); });
      const s$ = vis.match(/.{0,40}S\$.{0,20}/);
      check(!s$, `${p} shows a Singapore price: "${s$ && s$[0].replace(/\s+/g, ' ')}"`);
    }
  }
  for (const f of ['llms.txt']) onlyCourse(f, fs.readFileSync(path.join(root, f), 'utf8'), /RM250(?![\d,])|S\$100(?![\d,])/g);
  for (const [p, rg, iso, cur] of [['/membership', 'my', 'MYR', 'RM'], ['/zh/membership', 'my', 'MYR', 'RM'], ['/sg/membership', 'sg', 'SGD', 'S$'], ['/zh/sg/membership', 'sg', 'SGD', 'S$']]) {
    await page.goto(BASE + p);
    const btns = await page.$$eval('.pc-course a.btn', as => as.map(a => [a.href, a.getAttribute('onclick'), a.target]));
    check(btns.length === 2 && btns[0][0] === COURSE[rg][0] && (COURSE[rg][1] ? btns[1][0] === COURSE[rg][1] : isWa(btns[1][0], 'S$988')), `${p} Course + Live buttons do not link to the ${iso} payment links (${btns.map(b => b[0])})`);
    check(btns.every(b => !b[0].startsWith('https://buy.stripe.com/') || (/begin_checkout/.test(b[1]) && b[1].includes("'" + iso + "'") && /InitiateCheckout/.test(b[1]) && b[2] === '_blank')), `${p} Course + Live buttons have no ${iso} checkout tracking`);
    check((await page.$$eval('.cx-cta a', as => as.map(a => a.href)))[0] === COURSE[rg][0], `${p} comparison table does not link Course + Live to its monthly payment link`);
    // Monthly / Yearly switch: one price and one button per card at a time
    const vis = async () => page.$$eval('.pc-course a.btn', as => as.map(a => a.offsetParent !== null));
    check((await vis()).join() === 'true,false', `${p} monthly view does not show only the monthly button`);
    check((await page.locator('.pc-course .plan-price:visible').innerText()).replace(/\s+/g, '') === (rg === 'my' ? 'RM250/' : 'S$100/') + (p.startsWith('/zh') ? '月' : 'month'), `${p} Course + Live monthly price is wrong`);
    await page.locator('label[for="bill-y"]').click();
    check((await vis()).join() === 'false,true', `${p} yearly view does not show only the yearly button`);
    const course = await page.locator('.pc-course').innerText(), mem = await page.locator('.pc-mem').innerText();
    check(course.replace(/\s+/g, '').includes(rg === 'my' ? 'RM2,288' : 'S$988'), `${p} Course + Live yearly price is wrong`);
    // savings come from the prices: RM3,000 - RM2,288 = RM712, RM4,200 - RM3,000 = RM1,200, S$1,200 - S$988 = S$212, S$1,800 - S$1,500 = S$300
    if (rg === 'my') check(/(Save|省) ?RM712/.test(course) && /(Save|省) ?RM1,200/.test(mem), `${p} yearly savings are not RM712 and RM1,200`);
    else check(/(Save|省) ?S\$212/.test(course) && /S\$82/.test(course) && /S\$1,200/.test(course) && /(Save|省) ?S\$300/.test(mem), `${p} Singapore yearly savings are not S$212 (about S$82 a month) and S$300`);
    check(await page.locator('.pc s').count() === 0, `${p} a plan card has a struck-through price`);
    check(/Scan Buddy/.test(mem) && !(await page.$$eval('.pc-course .ticks li', ls => ls.map(l => l.textContent).join(' '))).includes('Scan Buddy'), `${p} AI tools are not exclusive to the Membership`);
    const ld = (await page.$$eval('script[type="application/ld+json"]', x => x.map(y => y.textContent))).join('');
    const prod = JSON.parse(ld)['@graph'].find(g => g['@type'] === 'Product' && NAME.test(g.name));
    const offers = prod ? prod.offers : [{}, {}];
    check(offers[0].price + offers[0].priceCurrency + offers[0].url === (rg === 'my' ? '250MYR' : '100SGD') + COURSE[rg][0], `${p} JSON-LD has no monthly Course + Live offer in ${iso}`);
    check(offers[1].price + offers[1].priceCurrency === (rg === 'my' ? '2288MYR' : '988SGD') && (COURSE[rg][1] ? offers[1].url === COURSE[rg][1] : /^https:\/\/www\.topcreationmedia\.com\/(zh\/)?sg\/membership/.test(offers[1].url)), `${p} JSON-LD has no yearly Course + Live offer in ${iso}`);
  }
  // the academy pages offer Course + Live as the entry plan, next to the Live Class and the Membership
  for (const [p, rg] of [['/ai-classes', 'my'], ['/marketing-classes', 'my'], ['/zh/ai-classes', 'my'], ['/sg/ai-classes', 'sg'], ['/zh/sg/ai-classes', 'sg']]) {
    await page.goto(BASE + p);
    check(await page.locator('#ways .plan').count() === 3, `${p} does not show the three ways to learn`);
    check(await page.locator('#ways [data-plan="course"] a.btn').getAttribute('href') === COURSE[rg][0], `${p} Course + Live does not link to its monthly payment link`);
    const more = await page.locator('#ways [data-plan="mem"] a.btn').getAttribute('href');
    check(more === (p.startsWith('/zh') ? '/zh' : '') + (rg === 'sg' ? '/sg' : '') + '/membership#plans', `${p} Membership card leads to ${more}`);
    const promise = await page.locator('#ways [data-plan="course"]').innerText();
    check(!/retake|one-to-one|免费重上|一对一/.test(promise), `${p} attaches the learning promise to Course + Live`);
  }
  // thank-you for Course + Live (?plan=course): no Scan Buddy lookup, the WhatsApp step stays
  let claimed = 0;
  await page.route('https://scan.topcreationmedia.com/stripe/claim**', r => { claimed++; r.fulfill({ json: { status: 'waiting' } }); });
  await page.goto(BASE + '/thank-you?plan=course&session_id=cs_test_a1B2c3D4e5F6g7');
  await page.waitForTimeout(500);
  check(claimed === 0 && await page.locator('#ty-wa').isVisible() && !(await page.locator('#ty-claim').isVisible()), 'thank-you: Course + Live looks for a Scan Buddy account');
  check(!(await page.locator('#ty-get-sb').isVisible()), 'thank-you: Course + Live still lists the Scan Buddy tool');
  await page.unroute('https://scan.topcreationmedia.com/stripe/claim**');

  await page.goto(BASE + '/');
  const wa = await page.locator('a[href*="wa.me/60127816121"]').count();
  check(wa > 0, 'no WhatsApp link on the home page');

  // a merge must never leave conflict markers in the hand-edited CSS / JS (one did once and dropped the rules after it)
  for (const f of ['site.css', 'site.js']) check(!/^(<{7}|={7}|>{7})( |$)/m.test(fs.readFileSync(path.join(root, f), 'utf8')), `deploy/${f}: leftover merge conflict marker`);

  // WhatsApp pill: the round button grows into a pill with a short line in the page language (~3 s after load,
  // never before), is the same link, as tall as the button, folds back after ~4 s; reduced motion: no automatic opening
  for (const [p, txt, aria, y] of [['/zh/', '有疑问？联系我们！', '在 WhatsApp 和我们聊天', 0], ['/ms/scan-buddy', 'Ada soalan? Hubungi kami!', 'Chat dengan kami di WhatsApp', 400]]) {
    const bc = await browser.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 } }), bp = await bc.newPage();
    await bp.goto(BASE + p, { waitUntil: 'load' });
    if (y) await bp.evaluate(y => scrollTo(0, y), y);
    const href0 = await bp.evaluate(() => document.querySelector('.wa-float').href);
    await bp.waitForTimeout(2000);
    check(await bp.locator('.wa-float.is-open').count() === 0, `${p}: WhatsApp pill opened before ~3 s`);
    check(await bp.locator('.wa-tip').count() === 0, `${p}: the old WhatsApp speech bubble is back`);
    await bp.waitForFunction(() => document.querySelector('.wa-float.is-open'), null, { timeout: 4000 }).catch(() => {});
    await bp.waitForTimeout(700);
    const pb = await bp.evaluate(() => { const w = document.querySelector('.wa-float'), r = w.getBoundingClientRect();
      const sv = w.querySelector('svg').getBoundingClientRect(), tx = w.querySelector('.wa-pill span').getBoundingClientRect(); return { logoRight: Math.round(r.right - sv.right), textLeftOfLogo: tx.right <= sv.left + 1, open: w.classList.contains('is-open'), txt: w.querySelector('.wa-pill') && w.querySelector('.wa-pill').textContent, hidden: w.querySelector('.wa-pill') && w.querySelector('.wa-pill').getAttribute('aria-hidden'), aria: w.getAttribute('aria-label'), href: w.href, w: r.width, h: r.height, l: r.left, sx: document.documentElement.scrollWidth }; });
    check(pb.open && pb.txt === txt && pb.hidden === 'true' && pb.aria === aria && pb.href === href0 && pb.h === 52 && pb.w > 150 && pb.logoRight >= 8 && pb.logoRight <= 16 && pb.textLeftOfLogo && pb.l >= 8 && pb.sx <= 390, `${p}: WhatsApp pill wrong (${JSON.stringify(pb)})`);
    await bp.waitForTimeout(4200);
    check(await bp.locator('.wa-float.is-open').count() === 0, `${p}: WhatsApp pill did not fold back after ~4 s`);
    await bc.close();
  }
  {
    const rc = await browser.newContext({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' }), rp = await rc.newPage();
    await rp.goto(BASE + '/', { waitUntil: 'load' });
    await rp.waitForTimeout(4000);
    check(await rp.locator('.wa-float.is-open').count() === 0, 'reduced motion: WhatsApp pill opened by itself');
    await rp.hover('.wa-float');
    check(await rp.locator('.wa-float.is-open').count() === 1, 'desktop: WhatsApp pill does not open on hover');
    await rc.close();
  }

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
  check(decodeURIComponent(await ty.locator('#ty-wa2').getAttribute('href')).includes('/merchant/register?code=AB12CD'), 'thank-you: WhatsApp message has no set-up link');
  check(await ty.locator('#ty-steps-sb').isVisible() && !(await ty.locator('#ty-steps').isVisible()), 'thank-you: steps still say WhatsApp us next to the code');
  check((await ty.locator('#ty-go').innerText()).includes('Set up my shop'), 'thank-you: no Set up my shop button');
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
  check((await ty.locator('#ty-login').innerText()).includes('Log in to my shop') && (await ty.locator('#ty-step2').innerText()) === 'Log in to your shop', 'thank-you: active shop not told to log in');
  await ty.unroute(CLAIM);
  await ty.route(CLAIM, r => r.fulfill({ status: 404, json: { status: 'error', error: 'not_found' } }));
  await ty.goto(BASE + SID);
  await ty.locator('#ty-later').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check(await ty.locator('#ty-wa').isVisible() && await ty.locator('#ty-later').isVisible(), 'thank-you: no WhatsApp fallback when the code cannot be read');
  check((await ty.locator('#ty-setup').getAttribute('href')) === 'https://scan.topcreationmedia.com/merchant/register' && await ty.locator('#ty-setup').isVisible(), 'thank-you: fallback has no Set up your shop link');
  await phone.close();
  const nojs = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 375, height: 812 } });
  const ty2 = await nojs.newPage();
  await ty2.goto(BASE + SID);
  check(await ty2.locator('#ty-wa').isVisible() && !(await ty2.locator('#ty-claim').isVisible()), 'thank-you: without JS the WhatsApp step is not shown');
  await nojs.close();

  // Text overflow on phones: no text may spill out of, or be cut off by, its box on any page (tools/overflow_scan.js)
  for (const w of [360, 390, 430]) {
    const octx = await browser.newContext({ viewport: { width: w, height: 800 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    for (const p of PAGES.concat(['/thank-you', '/404'])) {
      const op = await octx.newPage();
      await op.goto(BASE + p, { waitUntil: 'load' });
      await op.evaluate(() => document.fonts.ready);
      for (const x of await op.evaluate(overflowScan)) check(false, `${p} [${w}px] text overflow (${x.kind}, ${x.px}px): ${x.el} "${x.text}"`);
      await op.close();
    }
    await octx.close();
  }

  // Client logo strip: compact tiles (never the image's file size), and the loop covers very wide screens
  for (const [w, lo, hi] of [[390, 32, 48], [1440, 40, 62], [1920, 40, 68], [2560, 40, 68]]) {
    const lctx = await browser.newContext({ viewport: { width: w, height: 900 } });
    const lp = await lctx.newPage();
    await lp.goto(BASE + '/');
    const m = await lp.evaluate(() => { const t = [...document.querySelectorAll('.marquee .logo-tile')].map(e => e.getBoundingClientRect()); const i = [...document.querySelectorAll('.marquee .logo-tile:not(.logo-cover):not(.logo-fill) img')].map(e => e.getBoundingClientRect()); const g = document.querySelector('.marquee-group').getBoundingClientRect().width, tr = document.querySelector('.marquee-track').getBoundingClientRect().width; return { h: [Math.min(...t.map(r => r.height)), Math.max(...t.map(r => r.height))], iw: Math.max(...i.map(r => r.width)), tw: Math.max(...t.map(r => r.width)), half: tr / 2, n: t.length, g, band: document.querySelector('.marquee').getBoundingClientRect().height, sx: document.documentElement.scrollWidth - innerWidth }; });
    check(m.n >= 26 && m.h[0] >= lo && m.h[1] <= hi, `home [${w}] logo tiles are ${m.h[0]}-${m.h[1]}px tall, expected ${lo}-${hi}px`);
    check(m.iw <= m.tw && m.band <= hi + 24, `home [${w}] logo strip is too big (logo ${Math.round(m.iw)}px in a ${Math.round(m.tw)}px tile, band ${Math.round(m.band)}px)`);
    check(m.half >= w, `home [${w}] logo loop is shorter than the screen (${Math.round(m.half)}px): it would show a gap`);
    check(m.sx <= 0, `home [${w}] logo strip makes the page scroll sideways`);
    await lctx.close();
  }
  const rctx = await browser.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' });
  const rp = await rctx.newPage();
  await rp.goto(BASE + '/');
  const still = await rp.evaluate(() => { const t = [...document.querySelectorAll('.marquee .logo-tile')].filter(e => e.getBoundingClientRect().width > 0).map(e => e.getBoundingClientRect()); return [getComputedStyle(document.querySelector('.marquee-track')).animationName, t.length, Math.max(...t.map(r => r.right)) <= innerWidth, Math.min(...t.map(r => r.left)) >= 0]; });
  check(still[0] === 'none' && still[1] === 13 && still[2] && still[3], `home: with reduced motion the logo strip must be a still, wrapped set of 13 logos (${still})`);
  await rctx.close();

  await browser.close();
  srv.close();
  if (fails.length) { console.log('FAIL\n- ' + fails.join('\n- ')); process.exit(1); }
  console.log(`PASS: ${PAGES.length} pages x 4 widths, ${links.size} internal links, nav (direct tool links, tab strip), text overflow at 360/390/430, logo strip, tabs, deep link, WhatsApp (and its pill), reseller pages (noindex, unlisted) and reseller link attribution, thank-you code, Singapore edition (no RM, hreflang, region switch, payment fallback, geo banner), Scan Buddy S$ swap for Singapore (always S$, never Malay, stale flag, reseller, MY and no-geo unchanged), Course + Live (payment links, switch, savings, RM250 and S$100 only on that plan)`);
})();
