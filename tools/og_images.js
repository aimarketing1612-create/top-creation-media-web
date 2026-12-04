// Share-preview images (Open Graph / Twitter / WhatsApp), 1200 x 630.
// Run from the repo root when a headline changes:  node tools/og_images.js   (OG_ONLY=sg redraws only the Singapore cards)
// Writes deploy/assets/og/<key>.jpg, <key>-zh.jpg and scan-buddy-ms.jpg; tools/build_site.py picks the key per page.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', 'deploy');
const out = path.join(root, 'assets', 'og');
const b64 = f => fs.readFileSync(path.join(root, f)).toString('base64');
const WORD = 'data:image/webp;base64,' + b64('assets/tcm-wordmark.webp');
const IMG = f => 'data:image/webp;base64,' + b64(f);

// key: [eyebrow, headline (| starts the gradient part), line under it, photo]
const CARDS = {
  'default':        ['Digital marketing agency · Malaysia', 'Your Marketing,|Simplified.', 'Ads, video, livestream, KOL and AI. We run it for you, or teach you to run it.', 'assets/img/production.webp'],
  'default-zh':     ['数码营销公司 · 马来西亚', '让营销，|变简单', '广告、视频、直播、KOL 和 AI。交给我们来做，或者学会自己做。', 'assets/img/production.webp'],
  'scan-buddy':     ['Scan Buddy · by Top Creation Media', 'One QR code.|More real reviews.', 'Google, Xiaohongshu and Facebook reviews, plus followers and a stamp card. From RM99/month.', 'assets/sb/sb-photo-scan.webp'],
  'scan-buddy-zh':  ['Scan Buddy · Top Creation Media', '一个二维码，|更多真实好评', 'Google、小红书、Facebook 好评，加上粉丝和集点卡。每月 RM99 起。', 'assets/sb/sb-photo-scan.webp'],
  'scan-buddy-ms':  ['Scan Buddy · Top Creation Media', 'Satu kod QR.|Lebih banyak ulasan.', 'Ulasan Google, Xiaohongshu dan Facebook, pengikut dan kad setem. Dari RM99 sebulan.', 'assets/sb/sb-photo-scan.webp'],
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
  'sg-scan-buddy':     ['Scan Buddy · Singapore', 'One QR code.|More real reviews.', 'Google, Xiaohongshu and Facebook reviews, plus followers and a stamp card. S$50/month.', 'assets/sb/sb-photo-scan.webp'],
  'sg-scan-buddy-zh':  ['Scan Buddy · 新加坡', '一个二维码，|更多真实好评', 'Google、小红书、Facebook 好评，加上粉丝和集点卡。每月 S$50。', 'assets/sb/sb-photo-scan.webp'],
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

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {});
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [key, card] of Object.entries(CARDS)) {
    if (process.env.OG_ONLY && !key.startsWith(process.env.OG_ONLY)) continue;   // OG_ONLY=sg node tools/og_images.js redraws one family
    await page.setContent(html(card, /-zh$/.test(key)), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(out, key + '.jpg'), type: 'jpeg', quality: 84 });
    console.log('wrote assets/og/' + key + '.jpg');
  }
  await browser.close();
})();
