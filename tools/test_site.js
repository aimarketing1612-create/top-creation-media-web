// Site checks with Playwright. Run from the repo root:
//   node tools/test_site.js
// It serves deploy/ locally (Vercel-style clean URLs) and checks every page at
// desktop and phone width: no JS errors, no sideways scroll, every internal link
// answers 200, nav dropdowns open, platform tabs switch and deep links work.
// Navigation: one "AI Tools" item (desktop dropdown, phone sheet) holds Scan Buddy, Chat Buddy and Client Buddy; it is keyboard
// accessible (aria-expanded, Escape) and marked on the tool pages; the current phone tab is scrolled into view. Text overflow: tools/overflow_scan.js runs on every page at 360, 390 and 430 px.
// The Singapore edition (/sg, /zh/sg) is also checked for: no RM price anywhere, SGD in JSON-LD, reciprocal
// hreflang, the region switch, plan buttons (payment link or WhatsApp fallback) and the geo banner.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');
const overflowScan = require('./overflow_scan.js');

const root = path.join(__dirname, '..', 'deploy');
const PORT = +process.env.TEST_PORT || 8790, BASE = 'http://127.0.0.1:' + PORT;
const SG = ['/sg', '/sg/ai-classes', '/sg/membership', '/sg/scan-buddy'];   // Singapore edition: S$ prices only
const EN = ['/', '/ai-tools', '/marketing-services', '/ai-classes', '/portfolio', '/scan-buddy', '/ai-video', '/membership', '/tools/google-review-qr', '/scan-buddy/restaurant', '/scan-buddy/salon', '/scan-buddy/car-wash', '/scan-buddy/spa', '/scan-buddy/retail', '/insights', '/insights/what-is-notebooklm', '/insights/what-is-perplexity-ai', '/insights/ai-course-singapore', '/insights/get-more-google-reviews-malaysia', '/insights/google-review-qr-code', '/insights/digital-stamp-card-malaysia', '/insights/what-is-heygen', '/insights/chatgpt-vs-gemini-vs-claude', '/insights/what-is-aeo-geo', '/insights/kling-ai-veo-3-product-video', '/insights/what-is-claude-ai', '/insights/meta-ads-manager-guide', '/insights/facebook-ads-vs-google-ads-malaysia', '/insights/marketing-cost-malaysia', '/webinar', '/terms', '/privacy', '/scan-buddy/reseller'].concat(SG);   // the reseller pages are unlisted (noindex)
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
  await page.locator('.nav-links > a[href="/insights"]').focus();
  check(!(await page.locator('.dd-menu').first().isVisible()), 'nav dropdown stays open after focus leaves it');

  // One "AI Tools" item in every header (desktop row and phone tab strip) instead of separate Scan Buddy / Chat Buddy tabs.
  // It opens the three tools (Chat Buddy and Client Buddy marked early access), closes on Escape with focus back on the
  // trigger, and is marked as current on the tool pages. The footer groups the three tools under "AI Tools".
  // AI Video was taken out of the nav, footer and home page (its page stays reachable by URL). The Marketing Academy is gone.
  for (const [w, h] of [[1440, 900], [1280, 800], [1024, 768], [820, 1180], [769, 900], [390, 844]]) {
    await page.setViewportSize({ width: w, height: h });
    for (const p of ['/', '/zh/', '/ms/scan-buddy', '/zh/scan-buddy', '/sg', '/zh/sg/scan-buddy', '/ai-tools']) {
      await page.goto(BASE + p);
      await page.evaluate(() => document.fonts.ready);
      const sg = p.includes('/sg'), zh = p.startsWith('/zh'), pre = zh ? '/zh' : '';
      const bar = w > 768 ? '.nav-links' : '.subnav';
      const hrefs = await page.$$eval(bar + ' a:visible:not(.lang)', as => as.map(a => a.getAttribute('href')).filter(Boolean));
      check(!hrefs.some(x => /scan-buddy$|chat-buddy|client-buddy|marketing-classes|\/ai-video/.test(x)), `${p} [${w}] ${bar} still has a separate tool, Marketing Academy or AI Video tab (${hrefs})`);
      const btn = page.locator(bar + ' [data-tools-btn]');
      check(await btn.count() === 1 && /AI Tools|AI 工具/.test(await btn.textContent()), `${p} [${w}] ${bar} has no single "AI Tools" item`);
      if (await btn.count() !== 1) continue;
      const menuId = await btn.getAttribute('aria-controls');
      check(await btn.getAttribute('aria-expanded') === 'false' && await btn.getAttribute('aria-haspopup') === 'true', `${p} [${w}] AI Tools trigger has no aria-expanded/aria-haspopup`);
      const curTool = /scan-buddy|ai-tools/.test(p);
      check((await btn.getAttribute('data-cur')) !== null === curTool, `${p} [${w}] AI Tools is ${curTool ? 'not ' : ''}marked as the current item`);
      if (w > 768) {   // the row fits: the logo and the links do not touch, nothing leaves the header
        const fit = await page.evaluate(() => { const r = s => document.querySelector(s).getBoundingClientRect(); const b = r('.brand'), l = r('.nav-links'), n = r('.nav-in'); return [Math.round(l.left - b.right), Math.round(n.right - l.right), Math.round(b.left - n.left)]; });
        check(fit[0] >= 8 && fit[1] >= 0 && fit[2] >= 0, `${p} [${w}] header row does not fit (gap ${fit[0]}, right ${fit[1]}, left ${fit[2]})`);
      } else {         // phone: the current tab is fully inside the strip, and the strip (not the page) scrolls
        const tab = await page.evaluate(() => { const s = document.querySelector('.subnav'), c = s.querySelector('[aria-current="page"], [data-cur]'); if (!c) return null; const a = c.getBoundingClientRect(), b = s.getBoundingClientRect(); return [Math.round(a.left - b.left), Math.round(b.right - a.right), s.scrollWidth > s.clientWidth, getComputedStyle(s).overflowX]; });
        check(tab && tab[0] >= 0 && tab[1] >= 0, `${p} [${w}] the current tab is not fully visible in the tab strip (${tab})`);
        check(tab && /auto|scroll/.test(tab[3]), `${p} [${w}] the tab strip does not scroll`);   // it may now fit (the Singapore strip lost "Academy Plans")
        check(await page.locator('.subnav [aria-current="page"], .subnav [data-cur]').count() === 1, `${p} [${w}] tab strip needs exactly one current tab`);
      }
      if (w === 1440 || w === 390) {
        await btn.focus();
        await page.keyboard.press('Enter');
        const menu = page.locator('#' + menuId);
        check(await menu.isVisible() && await btn.getAttribute('aria-expanded') === 'true', `${p} [${w}] AI Tools does not open with Enter`);
        const want = sg ? [pre + '/sg/scan-buddy', pre + '/sg#chat-buddy', pre + '/sg#client-buddy'] : [pre + '/scan-buddy', pre + '/ai-tools#chat-buddy', pre + '/ai-tools#client-buddy'];
        const got = await menu.locator('a.tm-row').evaluateAll(as => as.map(a => [a.getAttribute('href'), a.innerText]));
        check(got.map(g => g[0]).join() === want.join(), `${p} [${w}] AI Tools menu links are ${got.map(g => g[0])}`);
        check(got.slice(1).every(g => /Early access|优先体验/.test(g[1])), `${p} [${w}] Chat Buddy / Client Buddy are not marked early access`);
        check(await page.evaluate(id => !!document.activeElement.closest('#' + id), menuId), `${p} [${w}] focus does not move into the AI Tools menu`);
        if (w === 390) {   // big touch targets on the phone sheet
          const hs = await menu.locator('a.tm-row').evaluateAll(as => as.map(a => a.getBoundingClientRect().height));
          check(hs.every(x => x >= 48), `${p} [${w}] AI Tools sheet rows are too small to tap (${hs})`);
        }
        await page.keyboard.press('Escape');
        check(!(await menu.isVisible()) && await btn.getAttribute('aria-expanded') === 'false' && await page.evaluate(() => document.activeElement.hasAttribute('data-tools-btn')), `${p} [${w}] Escape does not close the AI Tools menu and return focus`);
        if (w === 390) {   // a tap opens it, a tap outside closes it
          await btn.click();
          check(await menu.isVisible(), `${p} [${w}] a tap does not open the AI Tools sheet`);
          await page.mouse.click(5, 800);
          check(!(await menu.isVisible()), `${p} [${w}] a tap outside does not close the AI Tools sheet`);
        }
      }
      const fg = await page.$$eval('.foot .foot-grp a', as => as.map(a => a.getAttribute('href')));
      check(fg.filter(x => /scan-buddy|chat-buddy|client-buddy/.test(x)).length === 3, `${p} footer does not group the three AI tools (${fg})`);
    }
  }
  // Desktop: the mouse opens the AI Tools menu on hover and a click keeps it open
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(BASE + '/');
  await page.locator('.dd-tools').hover();
  check(await page.locator('#tools-menu').isVisible(), 'AI Tools menu does not open on hover');
  await page.locator('.dd-tools > a').click();
  check(await page.locator('#tools-menu').isVisible(), 'a click after hover closes the AI Tools menu');
  // /ai-tools has the Client Buddy early-access card next to Chat Buddy (gold rim, WhatsApp, no price)
  await page.goto(BASE + '/ai-tools');
  for (const id of ['chat-buddy', 'client-buddy']) {
    const t = await page.locator('#' + id).innerText().catch(() => '');
    check(/early access/i.test(t) && !/RM\s?\d/.test(t) && await page.locator(`#${id} a[href*="wa.me"]`).count() === 1, `/ai-tools #${id} is not an early-access card with a WhatsApp link and no price`);
  }
  // The Marketing Academy redirects (301) to the AI Academy, whose page now carries the marketing modules
  const vj = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'vercel.json'), 'utf8'));
  for (const [src, dst] of [['/marketing-classes', '/ai-classes'], ['/zh/marketing-classes', '/zh/ai-classes'], ['/sg/marketing-classes', '/sg/ai-classes'], ['/zh/sg/marketing-classes', '/zh/sg/ai-classes']])
    check(vj.redirects.some(r => r.source === src && r.destination === dst && r.permanent === true), `vercel.json has no 301 from ${src} to ${dst}`);
  check(!fs.existsSync(path.join(root, 'marketing-classes.html')) && !fs.existsSync(path.join(root, 'zh', 'marketing-classes.html')), 'the Marketing Academy page is still built');
  await page.setViewportSize({ width: 1440, height: 900 });

  await page.goto(BASE + '/ai-classes');
  const tabs = page.locator('#samples').getByRole('tab');
  const n = await tabs.count();
  check(n >= 4, `the AI Academy has ${n} sample-work tabs, expected 7`);
  await tabs.nth(1).click();
  check(await tabs.nth(1).getAttribute('aria-selected') === 'true', 'clicking a tab does not select it');
  check(await page.locator('#samples [role=tabpanel]:visible').count() === 1, 'more than one tab panel visible');

  await page.goto(BASE + '/marketing-services#tiktok');
  const sel = await page.locator('[role=tab][aria-selected=true]').getAttribute('aria-controls');
  check(sel === 'tiktok', `deep link #tiktok opened "${sel}"`);

  await page.goto(BASE + '/zh/');
  check(await page.getAttribute('html', 'lang') === 'zh-Hans', 'Chinese home is not lang=zh-Hans');
  check((await page.locator('.hero .h1').innerText()).includes('变简单') && (await page.locator('h1').innerText()).includes('数码营销公司'), 'Chinese home headline or h1 is not translated');
  await page.locator('a.lang').click();
  check(new URL(page.url()).pathname === '/', 'language switch on /zh/ does not lead to /');

  // Scan Buddy page layout (all five pages): the h1 names the product without "Google" and paints the country in its
  // flag colours, the results come first as a four-step loop with the one-row price under it, one features section holds
  // the ten features, and the FAQ is closed behind one button whose answers still match the FAQPage JSON-LD.
  const sbRound1 = async (pg, p) => {
    const s = await pg.evaluate(() => {
      const q = x => document.querySelectorAll(x).length, h1 = document.querySelector('h1');
      const ids = [...document.querySelectorAll('main section[id], section[id]')].map(e => e.id);
      const ld = [...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent).join('');
      const faq = (ld.match(/"@type":\s*"Question"/g) || []).length;
      const all = document.querySelector('.sbq-all');
      return { h1: h1.textContent, fl: (h1.querySelector('.fl') || {}).textContent || '', what: q('#what,#apa,.sbx-define'), steps: q('.sbc > .sbc-step'), logos: q('.sbc-step:first-child .sbc-logos img'),
        back: q('.sbc-back'), old: q('.sbr-fly,.sbr-loop,.sbr-price,.sbm,.sbs,.sbx-feats'), price: q('#sb-price-card.sbpb .sbpb-gift'), big: q('.sbf > .sbf-big'), small: q('.sbf > .sbf-s'),
        order: ids.findIndex(i => /^(why|hasil)$/.test(i)) < ids.findIndex(i => /^(how|cara)$/.test(i)), jump: [...document.querySelectorAll('.sbj a')].map(a => a.getAttribute('href')).join(','),
        open: all ? all.open : null, qs: q('.sbq-all .faq > details'), faq, tall: all ? all.getBoundingClientRect().height : 999,
        float: getComputedStyle(document.querySelector('.sbr-stack4 .sbr-card')).animationName };
    });
    check(!/google/i.test(s.h1) && /Social Media Review System|社交媒体好评系统|Sistem Ulasan Media Sosial/.test(s.h1), `${p} h1 is "${s.h1}"`);
    check(/^(Malaysian|Malaysia|马来西亚|Singapore|新加坡)$/.test(s.fl), `${p} h1 has no flag-coloured country word ("${s.fl}")`);
    check(s.what === 0 && s.old === 0, `${p} still has the "What is Scan Buddy?" section or an old results/feature block`);
    check(s.order && !/#(what|apa)\b/.test(s.jump) && s.jump.split(',').length === 6, `${p} order or jump row is wrong (${s.jump})`);
    check(s.steps === 4 && s.logos === 5 && s.back === 1, `${p} loop: ${s.steps} steps, ${s.logos} logos, ${s.back} way back`);
    check(s.price === 1, `${p} has no one-row price banner with the gold gift box`);
    check(s.big === 2 && s.small === 8, `${p} features: ${s.big} large and ${s.small} small tiles`);
    check(s.open === false && s.tall < 120 && s.qs > 10 && s.qs === s.faq, `${p} FAQ: open=${s.open}, ${Math.round(s.tall)}px tall, ${s.qs} questions shown for ${s.faq} in JSON-LD`);
    await pg.locator('.sbq-btn').click();
    check(await pg.locator('.sbq-all').evaluate(d => d.open) && await pg.locator('.sbq-all .faq > details').first().isVisible(), `${p} FAQ button does not open the list`);
    return s.float;
  };
  {
    const sgp = await browser.newPage();
    for (const p of ['/sg/scan-buddy', '/zh/sg/scan-buddy']) { await sgp.goto(BASE + p); check(await sbRound1(sgp, p) === 'sb-float', `${p} hero cards do not float`); }
    await sgp.close();
    const calm = await (await browser.newContext({ reducedMotion: 'reduce' })).newPage();
    await calm.goto(BASE + '/scan-buddy');
    check(await calm.evaluate(() => getComputedStyle(document.querySelector('.sbr-stack4 .sbr-card')).animationName) === 'none', '/scan-buddy hero cards still float with reduced motion');
    await calm.context().close();
  }
  // Scan Buddy in three languages: lang attribute, hreflang alternates and the visible EN · 中文 · BM row
  for (const [p, lang] of [['/scan-buddy', 'en'], ['/zh/scan-buddy', 'zh-Hans'], ['/ms/scan-buddy', 'ms']]) {
    await page.goto(BASE + p);
    check(await page.getAttribute('html', 'lang') === lang, `${p} is not lang=${lang}`);
    const alts = await page.$$eval('link[rel=alternate]', ls => ls.map(l => l.hreflang).sort().join(','));
    check(alts === 'en,en-SG,ms,x-default,zh-Hans,zh-SG', `${p} hreflang alternates are "${alts}"`);
    check(await page.locator('.sbx-langs a').count() === 3, `${p} has no EN · 中文 · BM links`);
    await sbRound1(page, p);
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
    for (const want of sg ? ['S$4,880', 'S$976', 'S$732'] : ['RM8,990', 'RM1,798', 'RM1,348.50']) check(text.includes(want), `${p} worked example has no ${want}`);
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
  // a slot still written as PENDING (no Stripe link yet) reads as empty: its button must open WhatsApp
  const slots = name => { const o = {}, at = v2.indexOf(name + ' = {'); for (const m of v2.slice(at, v2.indexOf('}', at)).matchAll(/'(\w+)':\s*(?:'([^']*)'|PENDING)/g)) o[m[1]] = m[2] || ''; return o; };
  Object.assign(PAY_SG, slots('PAY_SG'));
  const PAY_MY = slots('PAY');
  check(Object.keys(PAY_SG).join() === 'sb_m,sb_h,sb_y,acad_m,acad_y,mc,mc_duo' && Object.keys(PAY_MY).join() === 'sb_m,sb_h,sb_y,acad_m,acad_y,mc,mc_duo', `payment slots are "${Object.keys(PAY_MY).join()}" and "${Object.keys(PAY_SG).join()}"`);
  check(!/STRIPE_LINK_PENDING/.test(fs.readdirSync(root).filter(f => f.endsWith('.html')).map(f => fs.readFileSync(path.join(root, f), 'utf8')).join('')), 'a page carries the STRIPE_LINK_PENDING placeholder as a link');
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
    // the learning promise (free retake / one-to-one coaching) belongs to the Masterclass, in Singapore too: never on the Scan Buddy page
    const promise = seen.match(/.{0,40}(retake|one-to-one|1-to-1|learning promise|learn it,? guaranteed|免费重上|一对一|学会保证|保证学会).{0,20}/i);
    if (p.endsWith('/sg/scan-buddy')) check(!promise, `${p} mentions the learning promise: "${promise && promise[0].replace(/\s+/g, ' ')}"`);
    else if (!p.endsWith('/sg')) check(promise && /Masterclass|大师班/.test(seen), `${p} does not carry the Masterclass learning promise`);
    // Singapore shops join Scan Buddy with just their business name
    const reg = seen.match(/.{0,40}(business registration|registration (number|document)|\bUEN\b|licen[cs]e|营业执照|注册号|商业注册).{0,20}/i);
    check(!reg, `${p} asks for a business registration: "${reg && reg[0].replace(/\s+/g, ' ')}"`);
    // Singapore has no reseller programme (for now): no reseller box, link or wording on any Singapore page
    const rsl = seen.match(/.{0,40}(reseller|代理|penjual semula).{0,20}/i);
    check(!rsl, `${p} mentions the reseller programme: "${rsl && rsl[0].replace(/\s+/g, ' ')}"`);
    check(await page.locator('a[href*="/reseller"]').count() === 0, `${p} links to the reseller programme`);
    // Singapore has no shop video shoot service: no shoot, shop video or video promotion anywhere on a Singapore page
    const shoot = seen.match(/.{0,40}(video shoot|shop video|video promotion|by arrangement|店铺视频|推广视频|拍摄店铺|另行安排).{0,20}/i);
    check(!shoot, `${p} mentions the shop video shoot: "${shoot && shoot[0].replace(/\s+/g, ' ')}"`);
    if (/scan-buddy$/.test(p0)) {
      const yb = await page.$$eval('#plans .plan-y .ybonus-list li b', bs => bs.map(b => b.textContent));
      check(yb.length === 3 && /QR|立牌/.test(yb[0]) && /WhatsApp/.test(yb[1]) && /Live|直播/.test(yb[2]), `${p} yearly bonuses are not stands, WhatsApp Community and live training (${yb})`);
    }
    if (/scan-buddy$/.test(p0)) check(await page.locator('#offers .sbo-grid-1 > .sbo-card').count() === 1 && await page.locator('#offers .sbo-neon, #offers .sbo-red').count() === 0, `${p} Offers is not the one-box Singapore version (pay yearly; no referral, no reseller)`);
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
    // Singapore pages never lead to the Malaysia edition (no region switch, no link in the edition line): S$ only
    check(await page.locator('.region').count() === 0, `${p} still has the region switch`);
    check(await page.locator('.edbar').count() === 1 && await page.locator('.edbar a').count() === 0, `${p} edition line missing or links to Malaysia`);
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
  for (const [p, sel, keys] of [['/sg/membership', '.aps .plan > .btn', ['acad_m', 'acad_y', 'mc', 'mc_duo']], ['/sg/scan-buddy', '#plans .plans-3 > .plan > .btn', ['sb_m', 'sb_h', 'sb_y']], ['/zh/sg/scan-buddy', '#plans .plans-3 > .plan > .btn', ['sb_m', 'sb_h', 'sb_y']], ['/sg/ai-classes', '#ways .plan > .btn', ['acad_m', 'acad_y', 'mc', 'mc_duo']], ['/zh/sg/membership', '.aps .plan > .btn', ['acad_m', 'acad_y', 'mc', 'mc_duo']]]) {
    await page.goto(BASE + p);
    const btns = await page.$$eval(sel, as => as.map(a => a.href));
    check(btns.length === keys.length, `${p} has ${btns.length} plan buttons, expected ${keys.length}`);
    keys.forEach((k, i) => {
      const h = btns[i] || '';
      if (PAY_SG[k]) check(h === PAY_SG[k], `${p} plan ${k} does not use its payment link`);
      else check(/^https:\/\/wa\.me\/60127816121\?text=/.test(h) && decodeURIComponent(h).includes('S$'), `${p} plan ${k} has no payment link and no WhatsApp fallback (${h})`);
    });
  }
  // geo banner on a Malaysian page without prices: offered once, never a redirect, and a dismissal is remembered.
  // (Malaysian price pages send a visitor in Singapore to the Singapore page instead: tools/test_sg_guard.js)
  GEO = 'SG';
  const gctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const g = await gctx.newPage();
  await g.goto(BASE + '/portfolio');   // /marketing-services shows RM prices since the done-for-you packages: it is guarded now
  await g.locator('.geo').waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
  check(new URL(g.url()).pathname === '/portfolio', 'geo: a Singapore visitor was redirected from a page without prices');
  check(await g.locator('.geo a').getAttribute('href').catch(() => '') === '/sg', 'geo: no banner to /sg for a Singapore visitor');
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
  await g2.waitForTimeout(800);
  check(await g2.locator('.geo').count() === 0, 'geo: a Malaysian visitor on /sg/scan-buddy is offered the Malaysia edition (Singapore pages never link to it)');
  check(await g2.evaluate(() => document.documentElement.scrollWidth - innerWidth) <= 0, 'geo: banner causes sideways scroll on a phone');
  await gctx2.close();
  // Scan Buddy for a visitor in Singapore: the Malaysian pages (EN, /zh, /ms) are replaced by the Singapore page
  // (S$ only, English or Chinese, never Malay), keeping the query (a reseller code or an ad tag).
  GEO = 'SG';
  for (const [p, to] of [['/scan-buddy', '/sg/scan-buddy'], ['/zh/scan-buddy', '/zh/sg/scan-buddy'], ['/ms/scan-buddy', '/sg/scan-buddy']]) {
    const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const sp = await c.newPage();
    await sp.goto(BASE + p + '?rs=R7K2QH').catch(() => {});
    for (let i = 0; i < 50 && new URL(sp.url()).pathname !== to; i++) await sp.waitForTimeout(100);
    const u = new URL(sp.url());
    check(u.pathname === to && u.search === '?rs=R7K2QH', `${p} (SG): ended on ${u.pathname}${u.search}, not ${to}?rs=R7K2QH`);
    await sp.waitForLoadState('load').catch(() => {});
    const text = await sp.evaluate(() => document.documentElement.outerHTML).catch(() => '');
    check(!/RM\s?\d|MYR/.test(text), `${p} (SG): ringgit on the page the visitor ends on`);
    await c.close();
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
        rsl: document.querySelectorAll('#offers .sbo-card').length === 2 && !document.querySelector('#offers .sbo-red') && !!document.querySelector('#offers .sbo-neon a[href*="/scan-buddy/reseller"]') && !!document.querySelector('footer a[href*="/scan-buddy/reseller"]'),
      }));
      check(st.rsl, `${p} (${country || 'no geo'}): the Malaysian Offers lost the reseller box or the footer lost its reseller link`);
      check(st.sg === 0 && st.cur !== 'sgd' && st.bm === 1 && st.pay.length >= 3 && st.pay.every(cu => cu === 'MYR') && st.geo === 0, `${p} (${country || 'no geo'}): not the plain ringgit page (${JSON.stringify(st)})`);
      await c.close();
    }
  }
  GEO = '';


  // ---- SEO pages: the free Google review QR generator, the Scan Buddy industry pages and the article product boxes
  {
    const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const q = await c.newPage();
    for (const [p, okMsg, cap] of [['/tools/google-review-qr', 'Your QR code is ready', 'Scan to leave us a Google review'], ['/zh/tools/google-review-qr', '二维码做好了', '扫码为我们留下 Google 评价']]) {
      await q.goto(BASE + p);
      const ld = await q.$$eval('script[type="application/ld+json"]', xs => xs.map(x => x.textContent).join(''));
      check(/"WebApplication"/.test(ld) && /"FAQPage"/.test(ld) && /"BreadcrumbList"/.test(ld), `${p} JSON-LD has no WebApplication, FAQ or breadcrumb`);
      check(await q.getAttribute('#qrt', 'data-l-cap') === cap, `${p} poster line is not "${cap}"`);
      check(!/reward|gift|discount|free drink|奖励|礼物|折扣/i.test(await q.getAttribute('#qrt', 'data-l-cap')), `${p} poster line offers an incentive`);
      await q.fill('#qrt-link', 'https://not-google.example.com/review');
      await q.click('.qrt-go');
      check(await q.locator('#qrt-canvas').isHidden() && await q.locator('.qrt-msg-bad').count() === 1, `${p} accepted a link that is not Google's`);
      await q.fill('#qrt-link', 'ChIJN1t_tDeuEmsRUsoyG83frY4');
      await q.fill('#qrt-name', 'Kedai Kopi Test');
      await q.click('.qrt-go');
      await q.locator('#qrt-dl:not([aria-disabled])').waitFor({ timeout: 5000 }).catch(() => {});
      check((await q.getAttribute('#qrt', 'data-url')) === 'https://search.google.com/local/writereview?placeid=ChIJN1t_tDeuEmsRUsoyG83frY4', `${p} did not build the review link from a Place ID`);
      check((await q.innerText('#qrt-msg')).includes(okMsg), `${p} does not confirm the QR code`);
      const dark = await q.evaluate(() => { const cv = document.getElementById('qrt-canvas'), d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] < 60) n++; return n / (cv.width * cv.height); });
      check(await q.locator('#qrt-canvas').isVisible() && dark > .1 && dark < .5, `${p} drew no QR code (dark share ${dark})`);
      check(/^blob:|^data:image\/png/.test(await q.getAttribute('#qrt-dl', 'href')) && /^google-review-qr-kedai-kopi-test\.png$/.test(await q.getAttribute('#qrt-dl', 'download')), `${p} has no PNG download`);
      check(await q.locator('#scan-buddy .goldbox a[href$="/scan-buddy"]').count() === 1, `${p} has no gold Scan Buddy box`);
    }
    const sm = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
    for (const ind of ['restaurant', 'salon', 'car-wash', 'spa', 'retail']) for (const pre of ['', '/zh']) {
      const p = pre + '/scan-buddy/' + ind;
      await q.goto(BASE + p);
      check(sm.includes('<loc>' + SITE + p + '</loc>'), `${p} is not in sitemap.xml`);
      check(await q.getAttribute('link[rel=canonical]', 'href') === SITE + p, `${p} canonical is wrong`);
      const alts = await q.$$eval('link[rel=alternate][hreflang]', ls => ls.map(l => l.hreflang + ' ' + l.href).sort().join(','));
      check(alts === `en ${SITE}/scan-buddy/${ind},x-default ${SITE}/scan-buddy/${ind},zh-Hans ${SITE}/zh/scan-buddy/${ind}`, `${p} hreflang is "${alts}"`);
      const ld = await q.$$eval('script[type="application/ld+json"]', xs => xs.map(x => x.textContent).join(''));
      check(/"BreadcrumbList"/.test(ld) && /"FAQPage"/.test(ld), `${p} JSON-LD has no breadcrumb or FAQ`);
      check(await q.locator('.goldbox').count() === 1 && await q.locator('#where .card').count() === 4 && await q.locator('#stamps .col').count() === 3, `${p} lost its price box, placement cards or stamp ideas`);
      check(await q.locator(`.indc[href="${pre}/scan-buddy/${ind}"]`).count() === 0 && await q.locator('.indc').count() === 4, `${p} does not link to the four other industries`);
    }
    for (const pre of ['', '/zh']) {
      await q.goto(BASE + pre + '/scan-buddy');
      check(await q.locator('#industries .indc').count() === 5 && await q.locator(`#industries a[href="${pre}/tools/google-review-qr"]`).count() === 1, `${pre}/scan-buddy has no "By industry" row or free tool link`);
      for (const [a, to] of [['google-review-qr-code', '/scan-buddy'], ['digital-stamp-card-malaysia', '/scan-buddy'], ['get-more-google-reviews-malaysia', '/scan-buddy'], ['what-is-claude-ai', '/ai-classes'], ['chatgpt-vs-gemini-vs-claude', '/membership']]) {
        await q.goto(BASE + pre + '/insights/' + a);
        check(await q.locator(`.post aside.post-offer a[href="${pre + to}"]`).count() >= 1 && await q.locator('.post .post-next.post-offer').count() === 1, `${pre}/insights/${a} has no product box to ${to}`);
      }
    }
    for (const p of ['/sg/scan-buddy', '/zh/sg/scan-buddy']) {
      await q.goto(BASE + p);
      check(await q.locator('#industries, a[href*="/tools/google-review-qr"]:not(footer a)').count() === 0, `${p} shows the Malaysian industry pages`);
    }
    await c.close();
  }

  // ---- AI Academy offer. Malaysia: one yearly plan with everything included (2026-12-28). Singapore: two groups. Online: Monthly (every system while subscribed, courses unlock in stages) and
  // Yearly (everything from day one for 12 months). Offline: the Masterclass and the two-person pass. It replaces the
  // Membership, Course + Live and the Live Class everywhere. No referral reward, no student/alumni price anywhere.
  const OLD_SG_YEARLY = '28E3cwg5O3Dkao36V2abK0f';   // the withdrawn S$1,188 link
  const isWa = (h, amount) => /^https:\/\/wa\.me\/60127816121\?text=/.test(h) && decodeURIComponent(h).includes(amount);
  const OLD_NAME = /TCM Membership|the Membership|Course \+ Live|Live Class|TCM 会员|课程＋直播|线下实战班|Keahlian TCM|Kelas Live/;
  const OLD_PRICE = /RM\s?350(?![\d,])|RM\s?2,288|RM\s?4,200|S\$\s?150(?![\d,])|S\$\s?100(?![\d,])/;   // S$988 left this list: it is now the Singapore 二人同行 (two-person pass) price. S$800 and S$1,500 left it too: they are now the Singapore done-for-you prices (Meta / Instagram ads, SEO + Google Ads)
  const NEVER = /full course library|unlimited|完整课程库|无限/i;   // the monthly plan unlocks in stages: nothing may promise everything
  // The one allowed use: the Masterclass's own months (owner's wording), never the monthly plan.
  const MC_UNLIMITED = /所有录影、\s*直播、\s*更新\s*无限看/g;
  const readPage = () => page.evaluate(() => {
    const b = document.body.cloneNode(true);
    b.querySelectorAll('script, style').forEach(e => e.remove());
    return [document.title, b.textContent]
      .concat([...document.querySelectorAll('meta[content]')].map(m => m.content))
      .concat([...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent))
      .concat([...document.querySelectorAll('a[href*="wa.me"]')].map(a => decodeURIComponent(a.href))).join('\n').replace(/[ \t]+/g, ' ');
  });
  const NO_REWARD = /Student referral|学员推荐|referral code|推荐码|student price|学员价|alumni|旧生价|Refer a shop|推荐商家|1 month free|多 1 个月免费|Rujuk sebuah kedai|kod rujukan|RM\s?150\/|S\$\s?58(?!\d)/i;
  const quote = (text, m) => text.slice(Math.max(0, m.index - 60), m.index + 40).replace(/\s+/g, ' ');
  for (const p of PAGES.concat(['/terms', '/zh/terms', '/thank-you'])) {
    await page.goto(BASE + p);
    const sg = /^(\/zh)?\/sg(\/|$)/.test(p), text = await readPage();
    // Terms name the earlier plans once (they are no longer sold); the thank-you page keeps their labels for old buyers
    const legal = /terms|thank-you/.test(p) ? text.replace(/Earlier plans \(TCM Membership, TCM Course \+ Live and the Live Class\)|之前的配套（TCM 会员、TCM 课程＋直播、线下实战班）/g, '') : text;
    const on = legal.match(OLD_NAME), op = text.match(OLD_PRICE), nv = text.replace(MC_UNLIMITED, '').match(NEVER);
    check(!on, `${p} still names an earlier plan: "${on && quote(legal, on)}"`);
    check(!op || /insights\/(?!ai-course-singapore)/.test(p), `${p} still shows an earlier price: "${op && quote(text, op)}"`);
    check(!nv, `${p} promises the whole library: "${nv && quote(text, nv)}"`);
    const rw = /reseller/.test(p) ? null : text.match(NO_REWARD);   // the reseller programme stays (the app's "referral code" field takes the reseller code)
    check(!rw, `${p} still shows a referral reward or a student/alumni price: "${rw && quote(text, rw)}"`);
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
    // Malaysian price pages are in ringgit only (Terms, the Singapore article and the edition switch name S$ on purpose)
    if (!sg && /^(\/zh)?\/(membership|ai-classes|ai-tools|ai-video|scan-buddy)?$/.test(p)) {
      const vis = await page.evaluate(() => { const b = document.body.cloneNode(true); b.querySelectorAll('.region, .geo, script, style, template').forEach(e => e.remove()); return b.textContent + [...document.querySelectorAll('meta[content], script[type="application/ld+json"]')].map(e => e.content || e.textContent).join(' '); });
      const s$ = vis.match(/.{0,40}S\$.{0,20}/);
      check(!s$, `${p} shows a Singapore price: "${s$ && s$[0].replace(/\s+/g, ' ')}"`);
    }
  }
  const llms = fs.readFileSync(path.join(root, 'llms.txt'), 'utf8').replace(/replaces the earlier TCM Membership, Course \+ Live and Live Class/, '');
  check(!OLD_NAME.test(llms) && !OLD_PRICE.test(llms) && !NEVER.test(llms.replace(MC_UNLIMITED, '')), 'llms.txt still describes an earlier plan');
  check(!NO_REWARD.test(llms) && !/marketing-classes|Marketing Academy and AI Academy/.test(llms) && /Client Buddy/.test(llms), 'llms.txt still has a referral, a student price or the Marketing Academy, or misses Client Buddy');
  const WANT = { my: { cur: 'RM', iso: 'MYR', y: '2,500', renew: '1,500', later: '3,000', pay: PAY_MY },
                 sg: { cur: 'S$', iso: 'SGD', m: '98', y: '888', mc: '588', duo: '988', sb: 'S$488', save: 'S$288', pay: PAY_SG } };
  const planBtn = (p, k, h, onclick, target, w, amount) => {
    if (w.pay[k]) check(h === w.pay[k] && /begin_checkout/.test(onclick) && onclick.includes("'" + w.iso + "'") && target === '_blank', `${p} ${k} does not use its ${w.iso} payment link with checkout tracking (${h})`);
    else check(isWa(h, w.cur + amount) && !/begin_checkout/.test(onclick), `${p} ${k} has no payment link and no WhatsApp fallback naming ${w.cur}${amount} (${h})`);
  };
  for (const [p, rg] of [['/membership', 'my'], ['/zh/membership', 'my'], ['/sg/membership', 'sg'], ['/zh/sg/membership', 'sg'], ['/ai-classes', 'my'], ['/zh/ai-classes', 'my'], ['/sg/ai-classes', 'sg'], ['/zh/sg/ai-classes', 'sg']]) {
    await page.goto(BASE + p);
    const w = WANT[rg], zh = p.startsWith('/zh'), box = /membership$/.test(p) ? '#plans' : '#ways';
    if (rg === 'my') {   // one card: the first-year price, the renewal, the price from member 101, and everything included
      const one = await page.$$eval(box + ' .yr', es => es.map(e => ({ k: e.dataset.plan, t: e.innerText, price: e.querySelector('.plan-price').innerText.replace(/\s+/g, ''), b: [...e.querySelectorAll('a.btn')].map(a => [a.href, a.getAttribute('onclick') || '', a.target]) })));
      check(one.length === 1 && one[0].k === 'acad_y' && await page.locator(box + ' .plan, ' + box + ' .acx').count() === 0, `${p} does not show exactly one plan`);
      if (one.length !== 1) continue;
      const { t, price, b } = one[0];
      check(price === w.cur + w.y && t.includes(w.cur + w.renew) && t.includes(w.cur + w.later) && /RM208/.test(t) && /100/.test(t), `${p} yearly prices are wrong (${price})`);
      check(b.length === 1, `${p} acad_y has ${b.length} buttons`);
      if (b[0]) planBtn(p, 'acad_y', ...b[0], w, w.y);
      check(/Scan Buddy/.test(t) && !/Chat Buddy|Client Buddy/.test(t) && /(launching|陆续推出)/.test(t), `${p} card should name Scan Buddy and say more tools are coming`);
      check(/(up to 20|最多 20)/i.test(t) && /(livestream|直播)/.test(t) && /(admin)/i.test(t) && /(paid separately|另外付)/.test(t), `${p} card misses the 20 seats, the livestream, the admin or the separate costs`);
      const seen = await page.evaluate(() => document.body.innerText);
      check(!/Masterclass|大师班|RM250(?!\d)|RM1,888|two-person|二人同行|one-to-one|一对一/.test(seen), `${p} still shows a plan or a promise Malaysia no longer sells`);
      if (box === '#plans') {
        const g = JSON.parse(await page.$eval('script[type="application/ld+json"]', x => x.textContent))['@graph'].find(x => x['@type'] === 'Product' && /^TCM AI (Academy|学院)$/.test(x.name));
        check(g && g.offers.map(o => o.price + o.priceCurrency).join() === '2500MYR', `${p} JSON-LD should have the one yearly offer`);
      }
      continue;
    }
    // two groups: online (left / first) with Monthly and Yearly, offline (right / second) with the Masterclass and the two-person pass
    const groups = await page.$$eval(box + ' .apg > .apg-col', gs => gs.map(g => ({ id: g.id, head: g.querySelector('.apg-head').innerText, plans: [...g.querySelectorAll(':scope > .plan')].map(e => e.dataset.plan) })));
    check(groups.length === 2 && groups[0].plans.join() === 'acad_m,acad_y' && groups[1].plans.join() === 'mc,mc_duo' && /Online|线上/.test(groups[0].head) && /Offline|线下/.test(groups[1].head),
      `${p} does not show Online (Monthly, Yearly) and Offline (Masterclass, two-person pass) groups (${JSON.stringify(groups)})`);
    check(!zh || (/线上：自己的时间学/.test(groups[0] && groups[0].head) && /线下：面对面上课/.test(groups[1] && groups[1].head)), `${p} group lines are not 线上：自己的时间学 / 线下：面对面上课`);
    const cards = await page.$$eval(box + ' .apg .plan', es => es.map(e => ({ k: e.dataset.plan, t: e.innerText, price: e.querySelector('.plan-price').innerText.replace(/\s+/g, ''),
      lists: e.querySelectorAll(':scope > .apl').length, need: e.querySelector('.apl-need') ? e.querySelector('.apl-need').innerText : '', fine: (e.querySelector(':scope > .ap-fine') || {}).innerText || '',
      rib: !!e.querySelector('.plan-rib'), border: getComputedStyle(e).borderTopColor,
      b: [...e.querySelectorAll(':scope > a.btn')].map(a => [a.href, a.getAttribute('onclick') || '', a.target]) })));
    if (cards.length !== 4) { check(false, `${p} has ${cards.length} plan cards, expected 4`); continue; }
    const [m, y, c, d] = cards;
    check(m.price === w.cur + w.m + (zh ? '/月' : '/month') && y.price === w.cur + w.y + (zh ? '/年' : '/year') && c.price.startsWith(w.cur + w.mc) && d.price.startsWith(w.cur + w.duo), `${p} plan prices are wrong (${cards.map(x => x.price)})`);
    [[m, 'acad_m', w.m], [y, 'acad_y', w.y], [c, 'mc', w.mc], [d, 'mc_duo', w.duo]].forEach(([card, k, amount]) => { check(card.b.length === 1, `${p} ${k} has ${card.b.length} buttons`); if (card.b[0]) planBtn(p, k, ...card.b[0], w, amount); });
    // the same structure on every card: ONE list "What you get", the button, one small grey footnote; no "What you need"
    check(cards.every(x => x.lists === 1 && x.need === '' && x.fine), `${p} not every card has one list and one footnote (or a "What you need" list is back)`);
    check([m, y, c].every(x => /Scan Buddy/.test(x.t) && /Chat Buddy/.test(x.t) && /Client Buddy/.test(x.t)), `${p} a card does not list the three systems`);
    check(!cards.some(x => /Twilio|for life|终身|What you need|你需要什么/.test(x.t)), `${p} a card still has the Twilio line, the lifetime-notes line or a "What you need" list`);
    check(await page.locator(box + ' .stg, .cohort-live, [data-cohort]').count() === 0, `${p} still has the stage box or the class head count`);
    check(/from day one|第一天就能用/.test(m.t), `${p} Monthly does not say every system from day one`);
    check([m, y].every(x => /(subscription is active|订阅有效期间可使用)/.test(x.fine)) && [c, d].every(x => /20/.test(x.fine) && /90/.test(x.fine)), `${p} footnotes miss the subscription or the class rule (${cards.map(x => x.fine)})`);
    // colour-coded groups: online cool blue, offline warm magenta/coral
    const tint = await page.$$eval(box + ' .apg-head', hs => hs.map(h => getComputedStyle(h).backgroundImage));
    check(tint.length === 2 && /3, 105, 161|29, 78, 216/.test(tint[0]) && /190, 24, 93|194, 65, 12/.test(tint[1]), `${p} the online/offline groups are not colour-coded (${tint})`);
    check(!/after 6 months.*unlock all the systems|同时解锁全部系统/.test(m.t), `${p} Monthly still says the systems unlock after 6 months`);
    check(/12 months|12 个月/.test(y.t) && y.t.includes(w.save) && y.rib && d.rib && !m.rib && !c.rib, `${p} Yearly and the two-person pass are not the two "Best value" cards (Yearly saves ${w.save})`);
    check([y, d].every(x => x.border === 'rgba(0, 0, 0, 0)' || /rgb\(2[45]\d, (1[6-9]\d|2\d\d)/.test(x.border)), `${p} the best-value cards have no gold outline (${[y.border, d.border]})`);
    check(/livestream just for Masterclass students|大师班学员专属直播/.test(c.t), `${p} Masterclass card does not include the monthly Masterclass livestream`);
    check(/3 hours|3 小时/.test(c.t) && /3 months|3 个月/.test(c.t) && /retake|免费重上/.test(c.t), `${p} Masterclass card misses the classes, the 3 months or the learning promise`);
    check(/30/.test(d.fine) && /(Two seats|两个名额)/.test(d.t), `${p} two-person pass does not say two seats and the 30 days`);
    check(!/retake|one-to-one|免费重上|一对一/.test(m.t + y.t), `${p} attaches the learning promise to a subscription plan`);
    check(await page.locator(box + ' .plan s').count() === 0, `${p} a plan card has a struck-through price`);
    check(await page.locator('.mcx, #student-refer, .refer, #refer, .sysbox').count() === 0, `${p} still has the old Masterclass offer cards or extra boxes`);
    if (box === '#plans') {
      const cta = await page.$$eval('.acx .cx-cta a', as => as.map(a => [a.href, a.getAttribute('onclick') || '', a.target]));
      check(cta.length === 3, `${p} comparison table has ${cta.length} buttons`);
      const live = await page.$$eval('.acx .cx-row', rs => rs.map(r => r.innerText).find(t => /Monthly live class|每月直播课/.test(t)) || '');
      check(/Monthly Masterclass live \+ replays|每月大师班专属直播 \+ 回放/.test(live), `${p} comparison table does not show the monthly Masterclass live (${live.replace(/\s+/g, ' ')})`);
      ['acad_m', 'acad_y', 'mc'].forEach((k, i) => cta[i] && planBtn(p + ' comparison', k, ...cta[i], w, [w.m, w.y, w.mc][i]));
      const ld = (await page.$$eval('script[type="application/ld+json"]', x => x.map(z => z.textContent))).join('');
      const prod = JSON.parse(ld)['@graph'].find(g => g['@type'] === 'Product' && /^TCM AI (Academy|学院)$/.test(g.name));
      const offers = prod ? prod.offers : [];
      check(offers.map(o => o.price + o.priceCurrency).join() === [w.m, w.y, w.mc, w.duo].map(x => x.replace(',', '') + w.iso).join(), `${p} JSON-LD offers are ${offers.map(o => o.price + o.priceCurrency)}`);
      check(offers.every(o => /^https:\/\/(buy\.stripe\.com|www\.topcreationmedia\.com)\//.test(o.url)), `${p} JSON-LD offer has no usable url`);
      check(offers[2] && /livestream|专属直播/.test(offers[2].description), `${p} JSON-LD Masterclass offer does not mention the monthly livestream`);
    }
  }
  // The "marketing with AI" section is gone (owner); the AI Academy page has 10 FAQs, closed by default, all in FAQPage JSON-LD
  for (const p of ['/ai-classes', '/zh/ai-classes', '/sg/ai-classes', '/zh/sg/ai-classes']) {
    await page.goto(BASE + p);
    check(await page.locator('#marketing, .mkt-ai').count() === 0, `${p} still has the "marketing with AI" section`);
    const fq = await page.evaluate(() => { const ds = [...document.querySelectorAll('.faq > details')]; const ld = [...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent).join(''); return { n: ds.length, open: ds.filter(d => d.open).length, ld: (ld.match(/"@type":\s*"Question"/g) || []).length }; });
    check(fq.n === 10 && fq.open === 0 && fq.ld === 10, `${p} FAQ should be 10 closed questions with 10 in JSON-LD (${JSON.stringify(fq)})`);
    check(!/(RM|S\$)\d/.test(await page.locator('.faq').innerText()) || (p.includes('/sg') ? !/RM\d/.test(await page.locator('.faq').innerText()) : !/S\$\d/.test(await page.locator('.faq').innerText())), `${p} FAQ has the other edition's prices`);
  }
  // No sign-up head count anywhere, no "Academy Plans" dropdown entry in the nav
  for (const p of ['/', '/zh/', '/ai-classes', '/zh/ai-classes', '/membership', '/sg', '/sg/ai-classes', '/zh/sg/membership', '/webinar']) {
    await page.goto(BASE + p);
    check(await page.locator('[data-cohort], .cohort-live').count() === 0, `${p} still has the class head-count UI`);
    check(await page.locator('.nav-links a[href$="/membership"]:not(.lang), .subnav a[href$="/membership"]').count() === 0, `${p} nav still links "Academy Plans"`);
    check(await page.locator('.nav-links a[href$="/ai-classes"]:not(.lang)').count() === 1 && await page.locator('.nav-links .dd > a[href$="/ai-classes"]').count() === 0, `${p} "AI Academy" is not one plain nav link`);
  }
  // thank-you for AI Academy Monthly (?plan=acad_m): no Scan Buddy lookup, the WhatsApp step stays
  let claimed = 0;
  await page.route('https://scan.topcreationmedia.com/stripe/claim**', r => { claimed++; r.fulfill({ json: { status: 'waiting' } }); });
  await page.goto(BASE + '/thank-you?plan=acad_m&session_id=cs_test_a1B2c3D4e5F6g7');
  await page.waitForTimeout(500);
  check(claimed === 0 && await page.locator('#ty-wa').isVisible() && !(await page.locator('#ty-claim').isVisible()), 'thank-you: AI Academy Monthly looks for a Scan Buddy account');
  check(!(await page.locator('#ty-get-sb').isVisible()), 'thank-you: AI Academy Monthly still lists the Scan Buddy tool');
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

  // Sharing-session funnel: the /webinar form posts to the Scan Buddy worker (mocked here), shows the Google Meet link
  // and calendar links, and falls back to the WhatsApp confirm step when the worker cannot be reached. The Masterclass
  // cards and the thank-you page show the live class numbers, and hide them when they cannot be read.
  {
    const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type' };
    const FUNNEL = { ready: true, webinar: { weekday: 3, time: '21:00', minutes: 90, show: 2, meet_ready: true }, cohorts: { my: { seq: 2, count: 7, min: 20 }, sg: { seq: 1, count: 3, min: 20 } } };
    const mock = async (pg, o) => {
      const sent = [];
      await pg.route('**/public/funnel.json', r => o.down ? r.abort() : r.fulfill({ status: 200, headers: CORS, contentType: 'application/json', body: JSON.stringify(o.funnel || FUNNEL) }));
      await pg.route('**/public/webinar/register', r => {
        if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 204, headers: CORS });
        if (o.down) return r.abort();
        sent.push(JSON.parse(r.request().postData() || '{}'));
        return r.fulfill({ status: o.status || 200, headers: CORS, contentType: 'application/json', body: JSON.stringify(o.reply || { ok: true, meet_url: 'https://meet.google.com/abc-defg-hij', calendar_url: 'https://calendar.google.com/calendar/render?action=TEMPLATE', ics_url: 'http://127.0.0.1:8787/public/webinar/ics/tok123' }) });
      });
      return sent;
    };
    const fill = async (pg, o = {}) => {
      await pg.fill('#seat [name=name]', o.name ?? '陈美玲');
      await pg.fill('#seat [name=phone]', o.phone ?? '012-345 6789');
      await pg.fill('#seat [name=email]', o.email ?? 'meiling@gmail.com');
      if (o.consent !== false) await pg.check('#seat [name=consent]');
      await pg.click('#seat .wb-submit');
    };
    const fctx = await browser.newContext({ ...devices['iPhone 13'] });
    let fp = await fctx.newPage();
    let sent = await mock(fp, {});
    await fp.goto(BASE + '/zh/webinar?src=SB-Ad');
    await fp.waitForFunction(() => document.querySelectorAll('.wb-slot').length === 2);
    const slot = await fp.textContent('.wb-slot');
    check(/星期三/.test(slot) && /21:00/.test(slot), `webinar: sessions must follow the admin schedule (Wednesday 21:00), got "${slot}"`);
    check(await fp.isHidden('#seat .wb-hp input') || await fp.evaluate(() => document.querySelector('.wb-hp').getBoundingClientRect().right < 0), 'webinar: the honeypot field must be off-screen');
    await fp.click('#seat .wb-submit');
    check(/名字/.test(await fp.textContent('.wb-err')), 'webinar: an empty form must ask for the name');
    await fill(fp, { phone: '12345', consent: false });
    check(/WhatsApp/.test(await fp.textContent('.wb-err')), 'webinar: a bad number must be refused');
    await fill(fp, { email: 'nope', consent: false });
    check(/电邮/.test(await fp.textContent('.wb-err')), 'webinar: a bad email must be refused');
    await fill(fp, { consent: false });
    check(/同意/.test(await fp.textContent('.wb-err')) && sent.length === 0, 'webinar: without the consent tick nothing may be sent');
    await fill(fp);
    await fp.waitForSelector('#wb-done:not([hidden])');
    const b = sent[0] || {};
    check(sent.length === 1 && b.name === '陈美玲' && b.phone === '+60123456789' && b.email === 'meiling@gmail.com' && b.consent === true && b.lang === 'zh' && b.website === '' && b.source === 'sb-ad' && b.session > Date.now(), `webinar: wrong sign-up body ${JSON.stringify(b)}`);
    const ok = await fp.evaluate(() => { const q = s => document.querySelector(s); return { saved: q('#wb-done').dataset.saved, meet: q('.wb-meet-a').href, meetShown: !q('.wb-meet-a').hidden, later: q('.wb-meet-later').hidden, ics: !q('.wb-ics').hidden && q('.wb-ics').href, cal: q('.wb-cal').href, fb: q('.wb-fallback').hidden, cls: !q('.wb-class').hidden && !q('.wb-class-n') && !q('[data-cohort]'), sx: document.documentElement.scrollWidth - innerWidth, form: q('#seat').hidden }; });
    check(ok.saved === 'server' && ok.meetShown && ok.meet === 'https://meet.google.com/abc-defg-hij' && ok.later && ok.fb && ok.form, `webinar: the success state must show the Google Meet link (${JSON.stringify(ok)})`);
    check(/\/public\/webinar\/ics\/tok123$/.test(ok.ics || '') && /^https:\/\/calendar\.google\.com\//.test(ok.cal), `webinar: calendar and .ics links are missing (${ok.ics}, ${ok.cal})`);
    check(ok.cls === true, 'webinar: the Masterclass link must show, without a head count');
    check(ok.sx <= 0, `webinar: the success state scrolls sideways by ${ok.sx}px on a phone`);
    await fp.close();

    // Meet link not set yet: saved by the worker, "we will WhatsApp you the link".
    fp = await fctx.newPage();
    await mock(fp, { reply: { ok: true, meet_url: '', calendar_url: 'https://calendar.google.com/calendar/render?action=TEMPLATE', ics_url: 'http://127.0.0.1:8787/public/webinar/ics/tok123' } });
    await fp.goto(BASE + '/zh/webinar');
    await fill(fp, { phone: '9123 4567' });
    check(/WhatsApp/.test(await fp.textContent('.wb-err')), 'webinar: a Singapore number needs the +65 code picked');
    await fp.selectOption('#seat [name=cc]', '65');
    await fp.click('#seat .wb-submit');
    await fp.waitForSelector('#wb-done:not([hidden])');
    check(await fp.isHidden('.wb-meet-a') && /WhatsApp/.test(await fp.textContent('.wb-meet-later')) && await fp.isVisible('.wb-meet-later'), 'webinar: without a Meet link the page must say we will WhatsApp it');
    await fp.close();

    // A field the worker refuses is shown on the form; a busy or broken worker falls back to WhatsApp.
    fp = await fctx.newPage();
    await mock(fp, { status: 400, reply: { ok: false, error: 'email' } });
    await fp.goto(BASE + '/zh/webinar');
    await fill(fp);
    await fp.waitForFunction(() => !document.querySelector('.wb-err').hidden);
    check(/电邮/.test(await fp.textContent('.wb-err')) && await fp.isVisible('#seat'), 'webinar: a server-side field error must stay on the form');
    await fp.close();
    for (const o of [{ down: true }, { status: 503, reply: { ok: false, error: 'unavailable' } }, { status: 429, reply: { ok: false, error: 'rate_limited' } }, { funnel: { ready: false } }]) {
      fp = await fctx.newPage();
      await mock(fp, o);
      await fp.goto(BASE + '/zh/webinar');
      if (o.down || o.funnel) check((await fp.locator('.wb-slot').count()) === 3, 'webinar: without the worker the built-in schedule (3 sessions) must show');
      await fill(fp);
      await fp.waitForSelector('#wb-done:not([hidden])');
      const fb = await fp.evaluate(() => { const q = s => document.querySelector(s); return { saved: q('#wb-done').dataset.saved, fb: !q('.wb-fallback').hidden, conf: q('.wb-conf').href, meet: q('.wb-meet-a').offsetHeight === 0, ics: q('.wb-ics').offsetHeight === 0, cal: q('.wb-cal').href, cls: q('.wb-class').hidden }; });
      check(fb.saved === 'whatsapp' && fb.fb && /^https:\/\/wa\.me\/60127816121\?text=/.test(fb.conf) && fb.meet && fb.ics && /calendar\.google\.com/.test(fb.cal), `webinar: fallback to WhatsApp failed for ${JSON.stringify(o)} (${JSON.stringify(fb)})`);
      check(/陈美玲/.test(decodeURIComponent(fb.conf)), 'webinar: the WhatsApp fallback message must carry the name');
      check(!fb.cls && !/\d+\/\d+/.test(await fp.locator('.wb-class').innerText()), 'webinar: the Masterclass link must show, without a head count');
      await fp.close();
    }

    // Thank-you page: a Masterclass buyer sees the class card; only WhatsApp links become a button.
    for (const [wa, shown] of [['https://chat.whatsapp.com/WAIT123', true], ['https://evil.example/x', false]]) {
      fp = await fctx.newPage();
      await fp.route('**/stripe/claim**', r => r.fulfill({ status: 200, headers: CORS, contentType: 'application/json', body: JSON.stringify({ status: 'ready', code: 'ABC123', plan: 'masterclass', register_url: 'https://scan.topcreationmedia.com/merchant/register?code=ABC123', cohort: { region: 'my', seq: 2, count: 7, min: 20, status: 'open', waiting_url: wa, class_date: '', venue: '', group_url: '', status_url: 'https://scan.topcreationmedia.com/class/tok' } }) }));
      await fp.goto(BASE + '/thank-you?session_id=cs_test_a1b2c3d4e5f6');
      await fp.waitForSelector('#ty-class:not([hidden])');
      const ty = await fp.evaluate(() => { const $ = i => document.getElementById(i); return { zh: $('ty-class-zh').textContent, wa: !$('ty-class-wa').hidden && $('ty-class-wa').href, more: $('ty-class-more').href, sx: document.documentElement.scrollWidth - innerWidth }; });
      check(ty.zh === '你的名额已预留，我们会通过 WhatsApp 和你确认上课详情' && (shown ? ty.wa === wa : ty.wa === false) && ty.more === 'https://scan.topcreationmedia.com/class/tok' && ty.sx <= 0, `thank-you: class card is wrong (${JSON.stringify(ty)})`);
      await fp.close();
    }
    await fctx.close();
  }

  // Done-for-you (代运营) pricing: /marketing-services in RM and /sg/marketing-services in S$ (tools/blocks_dfy.py).
  // Prices, minimum terms, no other edition's currency, the short nav label, hreflang, JSON-LD currency, FAQ, phone layout.
  {
    GEO = '';
    const DFY = { my: { cur: 'RM', iso: 'MYR', keys: 'lite,meta,gads,web,seo', term: [3, 3, 3, 0, 6], price: ['1,800', '2,800', '1,500', '12,000', '2,500'], place: /Malaysia|马来西亚/ },
                  sg: { cur: 'S$', iso: 'SGD', keys: 'meta,gads,web,seo', term: [3, 3, 0, 6], price: ['850', '600', '6,800', '1,500'], place: /Singapore|新加坡/ } };
    for (const [w, h] of [[390, 844], [1280, 900]]) {
      const dctx = await browser.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block' });
      for (const [p, rg] of [['/marketing-services', 'my'], ['/zh/marketing-services', 'my'], ['/sg/marketing-services', 'sg'], ['/zh/sg/marketing-services', 'sg']]) {
        const d = DFY[rg], zh = p.startsWith('/zh'), tag = `${p} [${w}px]`;
        const dp = await dctx.newPage();
        const errs = [];
        dp.on('pageerror', e => errs.push(e.message));
        const res = await dp.goto(BASE + p, { waitUntil: 'load' });
        await dp.waitForFunction(() => !document.documentElement.hasAttribute('data-geo-hold'), null, { timeout: 4000 }).catch(() => {});
        check(res.status() === 200 && new URL(dp.url()).pathname === p, `${tag} status ${res.status()} at ${dp.url()}`);
        check(errs.length === 0, `${tag} JS errors: ${errs.join(' | ')}`);
        check(await dp.evaluate(() => document.documentElement.scrollWidth - innerWidth) <= 0, `${tag} sideways scroll`);
        check(await dp.locator('h1').count() === 1, `${tag} needs exactly one h1`);
        const cards = await dp.$$eval('.dfy-row, .dk', cs => cs.map(c => ({ key: c.dataset.pkg, price: c.querySelector('.dfy-row-p, .dk-p').textContent.replace(/\s+/g, ''), term: c.querySelector('.dfy-row-n small, .dk-p small').textContent.trim(), ticks: c.querySelectorAll('.ticks li').length,
          wa: decodeURIComponent(c.querySelector('a.dfy-row-b, a.dk-b').href), w: Math.round(c.getBoundingClientRect().width), x: Math.round(c.getBoundingClientRect().left), y: Math.round(c.getBoundingClientRect().top) })));
        check(cards.map(c => c.key).join() === d.keys, `${tag} packages are "${cards.map(c => c.key).join()}"`);
        cards.forEach((c, i) => {
          check(c.price.startsWith(d.cur + d.price[i]), `${tag} ${c.key} price is "${c.price}", expected ${d.cur}${d.price[i]}`);
          check(/^https:\/\/wa\.me\/60127816121\?text=/.test(c.wa) && c.wa.includes(d.cur + d.price[i]) && d.place.test(c.wa) && !/video call|视频通话|视讯/i.test(c.wa), `${tag} ${c.key} WhatsApp text does not name the price and the edition (${c.wa})`);
          check(c.ticks >= 3, `${tag} ${c.key} lists only ${c.ticks} included lines`);
        });
        check(cards.every((c, i) => !d.term[i] || c.term.includes(d.term[i])), `${tag} minimum terms are "${cards.map(c => c.term).join(' | ')}"`);
        // one tappable row per service, closed until tapped, one under the other, each its own colour
        if (rg === 'sg' || w === 390) check(cards.every(c => c.x === cards[0].x && c.w > 300) && cards.every((c, i) => !i || c.y > cards[i - 1].y), `${tag} rows do not stack in one column`);
        check(await dp.locator('.dfy-row[open], .dk-d[open]').count() === 0, `${tag} a row is open before it is tapped`);
        const bgs = await dp.$$eval('.dfy-row, .dk', ds => ds.map(d => getComputedStyle(d).borderTopColor));
        check(new Set(bgs).size === cards.length, `${tag} two services share a colour`);
        await dp.locator('#pkg-web summary').click();
        await dp.locator('#pkg-web .ticks').waitFor({ state: 'visible', timeout: 2000 }).catch(() => {});   // the row opens with a short transition
        check(await dp.locator('#pkg-web .ticks').isVisible() && await dp.locator('#pkg-meta .ticks').isHidden(), `${tag} tapping Website does not open only its own list`);
        await dp.evaluate(() => document.querySelectorAll('.dfy-row, .dk-d').forEach(d => { d.open = true; d.removeAttribute('name'); }));
        await dp.waitForTimeout(700);
        const text = await dp.evaluate(() => document.body.innerText), html = await dp.content();
        if (rg === 'sg') check(!/RM\s?\d|MYR/.test(html), `${tag} Singapore page contains ringgit`);
        else check(!/S\$\s?\d|SGD/.test(html), `${tag} Malaysian page contains Singapore dollars`);
        check(!/HRDC|HRD Corp/i.test(html), `${tag} mentions HRDC`);
        check(/directly to Meta|直接付给 Meta/.test(text), `${tag} does not say who pays the ad spend`);
        const ld = (await dp.$$eval('script[type="application/ld+json"]', ss => ss.map(x => x.textContent))).join('');
        check(/"Service"/.test(ld) && /"FAQPage"/.test(ld) && (ld.match(new RegExp('"priceCurrency": ?"' + d.iso + '"', 'g')) || []).length === cards.length && !ld.includes(rg === 'sg' ? 'MYR' : 'SGD'), `${tag} JSON-LD is not a Service with one ${d.iso} offer per package and a FAQ`);
        const alts = (await dp.$$eval('link[rel=alternate]', ls => ls.map(l => l.hreflang + ' ' + new URL(l.href).pathname))).sort().join();
        check(alts === 'en /marketing-services,en-SG /sg/marketing-services,x-default /marketing-services,zh-Hans /zh/marketing-services,zh-SG /zh/sg/marketing-services', `${tag} hreflang is "${alts}"`);
        if (rg === 'sg') check((await dp.$$eval('a[href]', as => as.map(a => a.getAttribute('href')))).every(hf => !/^\/(zh\/)?marketing-services/.test(hf)), `${tag} links to the Malaysian price page`);
        // nav: the short label sits in the Services menu (Malaysia); nothing in the header runs off the screen
        if (rg === 'my') {
          const lab = await dp.$$eval('.nav-links .dd-menu a.dd-dfy', as => as.map(a => [a.getAttribute('href'), a.firstChild.textContent.trim()]));
          check(lab.length === 1 && lab[0][0] === (zh ? '/zh' : '') + '/marketing-services#packages' && lab[0][1] === (zh ? '代运营' : 'Done-for-you'), `${tag} the Services menu has no short done-for-you label (${JSON.stringify(lab)})`);
          if (w === 1280) {
            await dp.locator('.nav-links .dd > a').first().hover();
            const box = await dp.locator('.nav-links .dd-menu a.dd-dfy').boundingBox();
            check(box && box.x >= 0 && box.x + box.width <= w, `${tag} the done-for-you menu row is not visible in the open Services menu`);
            await dp.mouse.move(5, 700);
          }
        }
        const nav = await dp.evaluate(() => { const r = document.querySelector('.nav-in').getBoundingClientRect(); const kids = [...document.querySelectorAll('.nav-in > *, .nav-links > *')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().right); return [Math.round(r.right), Math.round(Math.max(...kids))]; });
        check(nav[0] <= w && nav[1] <= w, `${tag} the header runs off the screen (${nav})`);
        check(await dp.locator(`.subnav a[aria-current="page"], .nav-links a[aria-current="page"]`).count() >= 1, `${tag} no nav item is marked as the current page`);
        // FAQ: closed by default, opens on tap, and the page's FAQPage JSON-LD has the same number of questions
        const fq = await dp.evaluate(() => { const ds = [...document.querySelectorAll('.faq details')]; const l = [...document.querySelectorAll('script[type="application/ld+json"]')].map(x => x.textContent).join(''); return { n: ds.length, open: ds.filter(x => x.open).length, ld: (l.match(/"@type": ?"Question"/g) || []).length }; });
        check(fq.n >= 8 && fq.open === 0 && fq.ld === fq.n, `${tag} FAQ should be closed questions that match JSON-LD (${JSON.stringify(fq)})`);
        const first = dp.locator('.faq details').first();
        await first.locator('summary').click();
        await dp.waitForTimeout(400);
        check(await first.evaluate(x => x.open) && await first.locator('p').isVisible(), `${tag} FAQ does not open`);
        if (w === 390) for (const x of await dp.evaluate(overflowScan)) check(false, `${tag} text overflow (${x.kind}, ${x.px}px): ${x.el} "${x.text}"`);
        await dp.close();
      }
      await dctx.close();
    }
  }

  await browser.close();
  srv.close();
  if (fails.length) { console.log('FAIL\n- ' + fails.join('\n- ')); process.exit(1); }
  console.log(`PASS: ${PAGES.length} pages x 4 widths, ${links.size} internal links, nav (AI Tools menu, tab strip), text overflow at 360/390/430, logo strip, tabs, deep link, WhatsApp (and its pill), reseller pages (noindex, unlisted) and reseller link attribution, thank-you code, Singapore edition (no RM, hreflang, region switch, payment fallback, geo banner), Scan Buddy S$ swap for Singapore (always S$, never Malay, stale flag, reseller, MY and no-geo unchanged), AI Academy offer (colour-coded online Monthly and Yearly, offline Masterclass and two-person pass: groups, prices, buttons, one list and one footnote, JSON-LD; no referral, no student price, no earlier plan names or prices, no head count), 10 closed FAQs, AI Tools menu, no marketing section, plain AI Academy nav link and Marketing Academy redirects`);
})();
