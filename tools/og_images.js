// Share-preview images (Open Graph / Twitter / WhatsApp), 1200 x 630.
// Run from the repo root when a headline changes:  node tools/og_images.js   (OG_ONLY=sg redraws only the Singapore cards)
// OG_ONLY=scan-buddy,sg-scan-buddy redraws the Scan Buddy cards (EN, ZH, BM and Singapore).
// Writes deploy/assets/og/<key>.jpg, <key>-zh.jpg and scan-buddy-ms.jpg; tools/build_site.py picks the key per page.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', 'deploy');
const out = path.join(root, 'assets', 'og');
const b64 = f => fs.readFileSync(path.join(root, f)).toString('base64');
const WORD = 'data:image/webp;base64,' + b64('assets/tcm-wordmark.webp');
const IMG = f => 'data:image/webp;base64,' + b64(f);

// key: [eyebrow, headline (| starts the gradient part), line under it, photo]
// Scan Buddy cards add a 5th item (the member-card label) and use sbHtml(): three headline lines (the last in the gradient),
// the Scan Buddy logo beside the TCM wordmark, and a member stamp card over the photo.
const CARDS = {
  'default':        ['Digital marketing agency · Malaysia', 'Your Marketing,|Simplified.', 'Ads, video, livestream, KOL and AI. We run it for you, or teach you to run it.', 'assets/img/production.webp'],
  'default-zh':     ['数码营销公司 · 马来西亚', '让营销，|变简单', '广告、视频、直播、KOL 和 AI。交给我们来做，或者学会自己做。', 'assets/img/production.webp'],
  'scan-buddy':     ['Reviews · Followers · Membership', 'One QR code.|More reviews, followers|and repeat customers.', 'Real reviews, new followers and a stamp-card membership, with no app to download. From RM99/month.', 'assets/sb/sb-photo-scan.webp', 'Member card'],
  'scan-buddy-zh':  ['好评 · 粉丝 · 会员', '一个二维码，|带来更多好评、粉丝|和回头客', '真实好评、新粉丝，<br>加上不用下载 App 的会员集章卡。每月 RM99 起。', 'assets/sb/sb-photo-scan.webp', '会员卡'],
  'scan-buddy-ms':  ['Ulasan · Pengikut · Keahlian', 'Satu kod QR.|Lebih banyak ulasan,|pengikut & pelanggan setia.', 'Ulasan tulen, pengikut baharu dan keahlian kad cop<br>tanpa muat turun app. Dari RM99 sebulan.', 'assets/sb/sb-photo-scan.webp', 'Kad ahli'],
  'membership':     ['TCM Membership', 'Every AI tool and|every course.', 'Scan Buddy, the full course library and a monthly livestream. RM350/month or RM3,000/year.', 'assets/img/membership.webp'],
  'membership-zh':  ['TCM 会员', '所有 AI 工具，|所有课程', 'Scan Buddy、完整课程库，每月一场直播。每月 RM350，或每年 RM3,000。', 'assets/img/membership.webp'],
  'academy':        ['TCM Academy', 'Learn marketing &amp; AI,|hands-on.', 'Facebook, TikTok, Google, Xiaohongshu and 7 AI modules. No coding needed.', 'assets/img/training.webp'],
  'academy-zh':     ['TCM 学院', '动手学会|营销和 AI', 'Facebook、TikTok、Google、小红书，加上 7 个 AI 单元。不需要写程序。', 'assets/img/training.webp'],
  'insights':       ['TCM Insights', 'AI &amp; marketing guides|for business owners.', 'Plain-language guides from the Top Creation Media team in Malaysia.', 'assets/img/resources.webp'],
  'insights-zh':    ['TCM 文章', '给老板看的|AI 与营销指南', '来自马来西亚 Top Creation Media 团队的实用指南。', 'assets/img/resources.webp'],
  // Singapore edition (/sg and /zh/sg): prices in S$ only. Keep these in step with MEM_SG, SB_SG and LIVE_SG in tools/blocks_v2.py.
  'sg':                ['Singapore edition · Prices in S$', 'AI marketing for|Singapore businesses.', 'AI Live Class S$800 · Membership S$150/month · Scan Buddy S$50/month.', 'assets/img/training.webp'],
  'sg-zh':             ['新加坡版 · 新币价格', 'AI 营销，|为新加坡企业而设', '线下＋线上实战班 S$800 · 会员每月 S$150 · Scan Buddy 每月 S$50。', 'assets/img/training.webp'],
  'sg-membership':     ['TCM Membership · Singapore', 'Every AI tool and|every course.', 'Scan Buddy, the full course library and a monthly livestream. S$150/month or S$1,500/year.', 'assets/img/membership.webp'],
  'sg-membership-zh':  ['TCM 会员 · 新加坡', '所有 AI 工具，|所有课程', 'Scan Buddy、完整课程库，每月一场直播。每月 S$150，或每年 S$1,500。', 'assets/img/membership.webp'],
  'sg-academy':        ['TCM Live Class · Singapore', 'A practical AI course,|no coding needed.', 'Seven hands-on AI modules. S$800 for 6 months: 3 months in person, 3 months online.', 'assets/img/mem-class.webp'],
  'sg-academy-zh':     ['TCM 线下＋线上实战班 · 新加坡', '动手学会 AI，|不需要写程序', '7 个 AI 实战单元。6 个月 S$800：3 个月线下，3 个月线上。', 'assets/img/mem-class.webp'],
  'sg-scan-buddy':     ['Reviews · Followers · Membership', 'One QR code.|More reviews, followers|and repeat customers.', 'Real reviews, new followers and a stamp-card membership with no app to download. S$50/month.', 'assets/sb/sb-photo-scan.webp', 'Member card'],
  'sg-scan-buddy-zh':  ['好评 · 粉丝 · 会员', '一个二维码，|带来更多好评、粉丝|和回头客', '真实好评、新粉丝，<br>加上不用下载 App 的会员集章卡。每月 S$50。', 'assets/sb/sb-photo-scan.webp', '会员卡'],
};

const html = ([eyebrow, h, sub, photo], zh) => {
  const [a, b] = h.split('|');
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;700&family=Noto+Sans+SC:wght@500;700;900&display=block" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;background:#120A2C;color:#fff;font-family:"Plus Jakarta Sans","Noto Sans SC",sans-serif;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(900px 520px at 8% 0%,rgba(180,85,255,.42),transparent 62%),radial-gradient(760px 520px at 70% 110%,rgba(53,196,240,.26),transparent 60%),linear-gradient(135deg,#1B103F,#0E0824)}
.ph{position:absolute;right:56px;top:56px;width:400px;height:518px;border-radius:32px;background:url(${IMG(photo)}) center/cover;box-shadow:0 0 0 2px rgba(138,107,255,.75),0 30px 80px -20px rgba(92,141,255,.7)}
.in{position:absolute;left:64px;top:56px;width:630px;height:518px;display:flex;flex-direction:column}
.logo{height:84px;width:auto;align-self:flex-start;filter:brightness(1.3) saturate(1.2)}
.ey{margin-top:auto;font-size:21px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#C4B1FF}
h1{margin-top:16px;font-family:${zh ? '"Noto Sans SC"' : 'Outfit'},sans-serif;font-weight:${zh ? 900 : 800};font-size:${zh ? 70 : 66}px;line-height:1.08;letter-spacing:${zh ? '0' : '-.03em'}}
h1 span{display:block;background:linear-gradient(90deg,#B455FF,#8A6BFF 34%,#5C8DFF 66%,#35C4F0);-webkit-background-clip:text;color:transparent;padding-bottom:6px}
p{margin-top:18px;font-size:25px;line-height:1.4;font-weight:500;color:#ECE9FB}
.url{margin-top:22px;font-size:20px;font-weight:700;color:#8FD8F5;letter-spacing:.03em}
</style></head><body><div class="bg"></div><div class="ph"></div>
<div class="in"><img class="logo" src="${WORD}"><div class="ey">${eyebrow}</div><h1>${a}<span>${b}</span></h1><p>${sub}</p><div class="url">www.topcreationmedia.com</div></div></body></html>`;
};

const SBLOGO = 'data:image/svg+xml;base64,' + b64('assets/sb/brand/scan-buddy-logo-dark.svg');
const GIFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12v9H4v-9M2 7h20v5H2zM12 21V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z"/></svg>';
const TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const sbHtml = ([eyebrow, h, sub, photo, card], zh, sg) => {
  const [a, b, c] = h.split('|');
  const stamps = Array.from({ length: 10 }, (_, i) => i + 1).map(n => {
    const gift = n === 5 || n === 10, on = n <= 6;
    return `<i class="${on ? 'on' : ''}${gift ? ' gift' : ''}">${gift ? GIFT : on ? TICK : n}</i>`;
  }).join('');
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;700;800&family=Noto+Sans+SC:wght@500;700;900&display=block" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;background:#120A2C;color:#fff;font-family:"Plus Jakarta Sans","Noto Sans SC",sans-serif;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(900px 520px at 8% 0%,rgba(180,85,255,.42),transparent 62%),radial-gradient(760px 520px at 78% 112%,rgba(53,196,240,.28),transparent 60%),linear-gradient(135deg,#1B103F,#0E0824)}
.ph{position:absolute;right:56px;top:56px;width:352px;height:518px;border-radius:32px;background:url(${IMG(photo)}) 22% center/cover;box-shadow:0 0 0 2px rgba(138,107,255,.75),0 30px 80px -20px rgba(92,141,255,.7)}
.mc{position:absolute;right:92px;bottom:34px;width:372px;padding:20px 22px 22px;border-radius:26px;background:#fff;color:#1A1530;box-shadow:0 30px 60px -18px rgba(5,2,20,.85),0 0 0 1px rgba(255,255,255,.4)}
.mc-top{display:flex;align-items:center;gap:12px}
.mc-ic{display:grid;place-items:center;width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#B455FF,#5C8DFF);color:#fff}
.mc-ic svg{width:22px;height:22px}
.mc-top b{display:block;font-family:Outfit,"Noto Sans SC",sans-serif;font-size:22px;font-weight:700;line-height:1.15}
.mc-top small{display:block;font-size:15px;font-weight:700;color:#6B6585}
.mc-n{margin-left:auto;padding:5px 12px;border-radius:999px;background:#F1ECFF;color:#5B36C9;font-size:16px;font-weight:800}
.st{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:16px}
.st i{display:grid;place-items:center;aspect-ratio:1;border-radius:50%;border:2px dashed #C9C3DF;color:#8D88A6;font-style:normal;font-size:17px;font-weight:800}
.st svg{width:50%;height:50%}
.st .on{border:0;background:linear-gradient(135deg,#B455FF,#5C8DFF);color:#fff}
.st .gift{border-color:#E5A91F;background:#FFF6DC;color:#9A6400}
.st .gift.on{border:0;background:linear-gradient(135deg,#FFD866,#FFA928);color:#3B2500}
.in{position:absolute;left:64px;top:52px;width:700px;height:526px;display:flex;flex-direction:column}
.logos{display:flex;align-items:center;gap:22px}
.sb{height:62px;width:auto}
.by{height:52px;width:auto;padding-left:22px;border-left:2px solid rgba(255,255,255,.22);filter:brightness(1.3) saturate(1.2)}
.ey{margin-top:auto;font-size:20px;font-weight:800;letter-spacing:${zh ? '.3em' : '.17em'};text-transform:uppercase;color:#C4B1FF}
h1{margin-top:14px;font-family:${zh ? '"Noto Sans SC"' : 'Outfit'},sans-serif;font-weight:${zh ? 900 : 800};font-size:${zh ? 62 : 58}px;line-height:${zh ? 1.2 : 1.08};letter-spacing:${zh ? '0' : '-.03em'};white-space:nowrap}
h1 span{display:block}
h1 .g{background:linear-gradient(90deg,#B455FF,#8A6BFF 34%,#5C8DFF 66%,#35C4F0);-webkit-background-clip:text;color:transparent;padding-bottom:8px;width:fit-content}
p{margin-top:12px;max-width:640px;font-size:24px;line-height:1.4;font-weight:500;color:#ECE9FB;text-wrap:balance}
.url{margin-top:18px;font-size:19px;font-weight:700;color:#8FD8F5;letter-spacing:.03em}
</style></head><body><div class="bg"></div><div class="ph"></div>
<div class="mc"><div class="mc-top"><span class="mc-ic">${GIFT}</span><div><b>Luna Cafe</b><small>${card}</small></div><span class="mc-n">6 / 10</span></div><div class="st">${stamps}</div></div>
<div class="in"><div class="logos"><img class="sb" src="${SBLOGO}"><img class="by" src="${WORD}"></div><div class="ey">${eyebrow}</div><h1><span>${a}</span><span>${b}</span><span class="g">${c}</span></h1><p>${sub}</p><div class="url">www.topcreationmedia.com${sg ? '/sg' : ''}/scan-buddy</div></div></body></html>`;
};

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {});
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [key, card] of Object.entries(CARDS)) {
    if (process.env.OG_ONLY && !process.env.OG_ONLY.split(',').some(k => key.startsWith(k))) continue;   // OG_ONLY=sg node tools/og_images.js redraws one family
    await page.setContent((card[4] ? sbHtml : html)(card, /-zh$/.test(key), /^sg-/.test(key)), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    if (card[4]) await page.evaluate(() => {   // a long headline (Malay) steps down until it clears the member card
      const h = document.querySelector('h1'), wide = () => Math.max(...[...h.children].map(x => { const r = document.createRange(); r.selectNodeContents(x); return r.getBoundingClientRect().width; }));
      for (let f = parseFloat(getComputedStyle(h).fontSize); wide() > 640 && f > 40; ) h.style.fontSize = (--f) + 'px';
    });
    await page.screenshot({ path: path.join(out, key + '.jpg'), type: 'jpeg', quality: 84 });
    console.log('wrote assets/og/' + key + '.jpg');
  }
  await browser.close();
})();
