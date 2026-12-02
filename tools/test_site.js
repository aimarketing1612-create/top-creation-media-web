// Site checks with Playwright. Run from the repo root:
//   node tools/test_site.js
// It serves deploy/ locally (Vercel-style clean URLs) and checks every page at
// desktop and phone width: no JS errors, no sideways scroll, every internal link
// answers 200, nav dropdowns open, platform tabs switch and deep links work.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');

const root = path.join(__dirname, '..', 'deploy');
const PORT = +process.env.TEST_PORT || 8790, BASE = 'http://127.0.0.1:' + PORT;
const EN = ['/', '/ai-tools', '/marketing-services', '/marketing-classes', '/ai-classes', '/portfolio', '/scan-buddy', '/ai-video', '/membership', '/insights', '/insights/get-more-google-reviews-malaysia', '/insights/google-review-qr-code', '/insights/digital-stamp-card-malaysia', '/insights/what-is-heygen', '/insights/chatgpt-vs-gemini-vs-claude', '/insights/what-is-aeo-geo', '/insights/kling-ai-veo-3-product-video', '/insights/what-is-claude-ai', '/insights/meta-ads-manager-guide', '/insights/marketing-cost-malaysia', '/webinar', '/terms', '/privacy'];
const PAGES = EN.concat(EN.map(p => '/zh' + (p === '/' ? '/' : p)), ['/ms/scan-buddy']);   // Scan Buddy also has a Bahasa Melayu page
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.xml': 'application/xml', '.txt': 'text/plain' };

function serve() {
  return http.createServer((req, res) => {
    let u = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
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
    check(alts === 'en,ms,x-default,zh-Hans', `${p} hreflang alternates are "${alts}"`);
    check(await page.locator('.sbx-langs a').count() === 3, `${p} has no EN · 中文 · BM links`);
    for (const t of await page.$$eval('script[type="application/ld+json"]', s => s.map(x => x.textContent))) {
      let ok = true; try { JSON.parse(t); } catch (e) { ok = false; }
      check(ok, `${p} JSON-LD does not parse`);
    }
  }
  check(await page.locator('a[href*="wa.me/60127816121"][href*="Scan%20Buddy"]').count() > 0, '/ms/scan-buddy has no WhatsApp link');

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
  console.log(`PASS: ${PAGES.length} pages x 4 widths, ${links.size} internal links, nav, tabs, deep link, WhatsApp, thank-you code`);
})();
